from pathlib import Path
p=Path('/mnt/data/tsv36/chat.html'); s=p.read_text()
# Add official thread visual details
s=s.replace('.thread-presence{font-size:10px;color:var(--muted);margin-top:2px}', '.thread-presence{font-size:10px;color:var(--muted);margin-top:2px}.official-avatar{object-fit:cover;border:2px solid #bde5d1}.official-thread{background:linear-gradient(90deg,#f0fbf5,#fff)!important}.official-tag{font-size:9px;color:#07824f;font-weight:800;margin-left:5px}')
# remove unsolicited notification permission request
s=s.replace("async function start(){if('Notification'in window&&Notification.permission==='default'){try{await Notification.requestPermission()}catch(e){}}await heartbeat();", "async function start(){await heartbeat();")
# add official channel helper before loadThreads
needle='const threadPeerCache=new Map();\nasync function loadThreads(){'
insert=r'''const threadPeerCache=new Map();
let officialThreadCache=[];
async function renderOfficialThread(){
 if(!user)return;
 const {data,error}=await sb.from('ts_official_messages').select('id,user_id,sender_type,body,created_at,read_at').eq('user_id',user.id).order('created_at',{ascending:false}).limit(100);
 if(error){console.debug('Canal officiel indisponible',error.message);return}
 officialThreadCache=data||[];
 let node=$('threadList').querySelector('[data-official-thread="1"]');
 if(!node){node=document.createElement('button');node.type='button';node.className='thread official-thread';node.dataset.officialThread='1';node.addEventListener('click',openOfficialChat)}
 node.replaceChildren();
 const av=document.createElement('img');av.className='avatar official-avatar';av.src='./icons/icon-192.png';av.alt='Trésor Space';
 const tx=document.createElement('span');tx.className='threadtext';
 const nm=document.createElement('div');nm.className='threadname';nm.textContent='Trésor Space';const tag=document.createElement('span');tag.className='official-tag';tag.textContent='OFFICIEL';nm.append(tag);
 const pv=document.createElement('div');pv.className='preview';pv.textContent=officialThreadCache[0]?.body||'Bienvenue ! Écris-nous ici 💙';
 const when=document.createElement('span');when.className='when';when.textContent=fmt(officialThreadCache[0]?.created_at);
 tx.append(nm,pv);node.append(av,tx);
 const unread=officialThreadCache.filter(m=>m.sender_type==='official'&&!m.read_at).length;
 if(unread){const badge=document.createElement('span');badge.className='unread-badge';badge.textContent=unread>99?'99+':String(unread);node.append(badge)}
 node.append(when);
 $('threadList').insertBefore(node,$('threadList').firstChild);
}
async function loadThreads(){'''
if needle not in s: raise SystemExit('needle1 missing')
s=s.replace(needle,insert)
# call renderOfficialThread after box assignment
s=s.replace("  const box=$('threadList');\n  try{", "  const box=$('threadList');\n  try{\n    await renderOfficialThread();")
# replace empty branch to preserve official thread
old="""    if(!ids.length){
      if(!box.querySelector('.thread-empty')){
        box.replaceChildren();const e=document.createElement('div');e.className='empty thread-empty';e.textContent='Aucune discussion pour le moment. Recherche un membre pour envoyer ton premier message.';box.append(e);
      }
      threadPeerCache.clear();
      return;
    }"""
new="""    if(!ids.length){
      let e=box.querySelector('.thread-empty');if(!e){e=document.createElement('div');e.className='empty thread-empty';e.textContent='Aucune autre discussion. Recherche un membre pour lui écrire.';box.append(e)}
      threadPeerCache.clear();
      return;
    }"""
if old not in s: raise SystemExit('empty branch missing')
s=s.replace(old,new)
# reconciliation preserve official thread and empty placeholder
s=s.replace("[...box.children].forEach(node=>{if(!wantedSet.has(node))node.remove()});", "[...box.children].forEach(node=>{if(!wantedSet.has(node)&&node.dataset?.officialThread!=='1'&& !node.classList.contains('thread-empty'))node.remove()});")
s=s.replace("wanted.forEach((node,index)=>{\n      const current=box.children[index];\n      if(current!==node)box.insertBefore(node,current||null);\n    });", "wanted.forEach((node,index)=>{\n      const official=box.querySelector('[data-official-thread=\"1\"]');\n      const current=box.children[index+(official?1:0)];\n      if(current!==node)box.insertBefore(node,current||null);\n    });")
# insert openOfficialChat before openChat function
needle='async function openChat(peer){'
insert=r'''async function openOfficialChat(){
 activePeer={id:'official',full_name:'Trésor Space',display_name:'Trésor Space',avatar_url:'./icons/icon-192.png'};
 $('sidebar').classList.add('mobile-hide');$('chatbox').classList.add('mobile-open');$('chatbox').innerHTML='';
 const head=document.createElement('div');head.className='chathead';
 const back=document.createElement('button');back.className='btn light mobileback';back.textContent='←';back.onclick=()=>{$('sidebar').classList.remove('mobile-hide');$('chatbox').classList.remove('mobile-open')};
 const av=document.createElement('img');av.className='avatar official-avatar';av.src='./icons/icon-192.png';av.alt='Trésor Space';
 const names=document.createElement('div');const title=document.createElement('h2');title.textContent='Trésor Space';const sub=document.createElement('div');sub.className='muted';sub.textContent='Canal officiel · Conversation privée avec l’équipe';names.append(title,sub);head.append(back,av,names);
 const body=document.createElement('div');body.className='chatbody';body.id='chatMessages';
 const form=document.createElement('form');form.className='composer';form.id='sendForm';const input=document.createElement('input');input.id='messageText';input.maxLength=2000;input.autocomplete='off';input.placeholder='Écrire à Trésor Space…';const send=document.createElement('button');send.className='btn green';send.textContent='Envoyer';send.type='submit';form.append(input,send);form.onsubmit=sendMessage;
 $('chatbox').append(head,body,form);await loadOfficialMessages();input.focus();await loadThreads();
}
async function loadOfficialMessages(){
 const box=$('chatMessages');if(!box||!user)return;
 const {data,error}=await sb.from('ts_official_messages').select('id,user_id,sender_type,body,created_at,read_at').eq('user_id',user.id).order('created_at',{ascending:true}).limit(300);
 if(error){say('Canal officiel indisponible : '+error.message);return}
 const rows=data||[],unread=rows.filter(m=>m.sender_type==='official'&&!m.read_at).map(m=>m.id);
 if(unread.length){const {error:re}=await sb.from('ts_official_messages').update({read_at:new Date().toISOString()}).in('id',unread).eq('user_id',user.id);if(!re)rows.forEach(m=>{if(unread.includes(m.id))m.read_at=new Date().toISOString()})}
 box.replaceChildren();if(!rows.length){const e=document.createElement('div');e.className='empty';e.textContent='Bienvenue ! Tu peux écrire directement à l’équipe Trésor Space 🥰';box.append(e);return}
 rows.forEach(m=>{const d=document.createElement('div');d.className='bubble '+(m.sender_type==='user'?'mine':'');const body=document.createElement('span');body.className='message-body';body.textContent=m.body;const stamp=document.createElement('div');stamp.className='stamp';stamp.textContent=new Date(m.created_at).toLocaleString('fr-FR',{day:'2-digit',month:'2-digit',hour:'2-digit',minute:'2-digit'});d.append(body,stamp);box.append(d)});box.scrollTop=box.scrollHeight;
}
async function openChat(peer){'''
if needle not in s: raise SystemExit('openChat missing')
s=s.replace(needle,insert)
# special case loadMessages
s=s.replace("async function loadMessages(){if(!activePeer||loadingMessages)return;", "async function loadMessages(){if(activePeer?.id==='official'){await loadOfficialMessages();return}if(!activePeer||loadingMessages)return;")
# sendMessage branch immediately after validating body
old="const body=input.value.trim(),photo=photoInput?.files?.[0];if((!body&&!photo)||!activePeer)return;const send=e.submitter||$('sendForm').querySelector('button[type=\"submit\"]');send.disabled=true;try{"
new="const body=input.value.trim(),photo=photoInput?.files?.[0];if((!body&&!photo)||!activePeer)return;const send=e.submitter||$('sendForm').querySelector('button[type=\"submit\"]');send.disabled=true;try{if(activePeer.id==='official'){if(photo)throw new Error('Les photos dans le canal officiel seront bientôt disponibles.');const {error}=await sb.from('ts_official_messages').insert({user_id:user.id,sender_type:'user',body});if(error)throw error;input.value='';await loadOfficialMessages();await loadThreads();say('Message envoyé à Trésor Space 💙');return;}"
if old not in s: raise SystemExit('send pattern missing')
s=s.replace(old,new)
# realtime subscribe add official messages listener and poll will call loadMessages which branches
old="""  // Actualisation lente de la liste : elle ne vide jamais les éléments affichés.
  if(pollTimer)clearInterval(pollTimer);"""
new="""  realtime.on('postgres_changes',{event:'INSERT',schema:'public',table:'ts_official_messages',filter:'user_id=eq.'+user.id},payload=>{renderOfficialThread();if(activePeer?.id==='official')loadOfficialMessages();else if(document.visibilityState==='visible'&&payload.new.sender_type==='official'){try{if('Notification'in window&&Notification.permission==='granted')new Notification('Trésor Space',{body:payload.new.body,icon:'./icons/icon-192.png'})}catch(e){}}}).subscribe();
  // Actualisation lente de la liste : elle ne vide jamais les éléments affichés.
  if(pollTimer)clearInterval(pollTimer);"""
if old not in s: raise SystemExit('realtime pattern missing')
s=s.replace(old,new)
p.write_text(s)
