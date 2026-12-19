import { createClient } from 'npm:@supabase/supabase-js@2';
import webpush from 'npm:web-push@3.6.7';

const cors = { 'Access-Control-Allow-Origin': '*', 'Access-Control-Allow-Headers': 'authorization, x-client-info, apikey, content-type, x-tresor-webhook-secret' };
Deno.serve(async (req) => {
  if (req.method === 'OPTIONS') return new Response('ok', { headers: cors });
  const secret = Deno.env.get('PUSH_WEBHOOK_SECRET') || '';
  if (!secret || req.headers.get('x-tresor-webhook-secret') !== secret) return new Response('Unauthorized', { status: 401, headers: cors });
  try {
    const payload = await req.json();
    const message = payload.record || payload.new || payload;
    const receiverId = message?.receiver_id || message?.user_id;
    if (!receiverId) return new Response('No receiver', { status: 400, headers: cors });
    const supabase = createClient(Deno.env.get('SUPABASE_URL')!, Deno.env.get('SUPABASE_SERVICE_ROLE_KEY')!);
    webpush.setVapidDetails('mailto:admin@tresorspace.app', Deno.env.get('VAPID_PUBLIC_KEY')!, Deno.env.get('VAPID_PRIVATE_KEY')!);
    const { data: subscriptions, error } = await supabase.from('push_subscriptions').select('id,subscription').eq('user_id', receiverId);
    if (error) throw error;
    const notification = JSON.stringify({ title: message.sender_type === 'official' ? 'Trésor Space' : 'Nouveau message sur Trésor Space', body: message.body || 'Tu as reçu un message.', url: './chat.html' });
    await Promise.all((subscriptions || []).map(async (row) => {
      try { await webpush.sendNotification(row.subscription, notification); }
      catch (e) {
        const status = (e as { statusCode?: number }).statusCode;
        if (status === 404 || status === 410) await supabase.from('push_subscriptions').delete().eq('id', row.id);
      }
    }));
    return new Response(JSON.stringify({ sent: subscriptions?.length || 0 }), { headers: { ...cors, 'Content-Type': 'application/json' } });
  } catch (error) {
    return new Response(JSON.stringify({ error: String(error) }), { status: 500, headers: { ...cors, 'Content-Type': 'application/json' } });
  }
});
