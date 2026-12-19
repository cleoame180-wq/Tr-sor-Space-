TRESOR SPACE — VERSION V27 (base V26)
====================================

CONSERVATION
- V27 reprend le contenu de V26 et conserve les pages existantes.
- Aucun déploiement automatique ni aucune modification de données n'est effectué depuis ce ZIP.

AMELIORATIONS PRESENTES DANS LES FICHIERS
1) TRÉSOR CHAT
- Barre du profil destinataire et barre de saisie maintenues pendant le défilement.
- En-tête cliquable pour ouvrir le profil public du correspondant.
- Point vert en ligne / gris hors ligne dans les discussions.
- Compteur rouge des messages non lus par discussion.
- Envoi et affichage de photos dans les messages (bucket privé et URL signée).
- Petit son à la détection de « Écrit… » lorsque la discussion est ouverte.
- Notification locale si un nouveau message arrive pendant que la page est ouverte.
- Préparation Web Push en arrière-plan : le code client est prêt, mais nécessite les clés VAPID et la fonction serveur ci-dessous.

2) MARKETPLACE / PROFIL
- Boutiquier peut modifier le nom de sa boutique.
- Champ adresse de boutique, affiché publiquement.
- Adresse publique dans le profil membre.
- Ancienneté affichée sur le profil public à partir de la date réelle du compte.
- Likes ❤️ et compteurs, commentaires et compteurs sur les cartes de produits.
- Partage d'une boutique via la feuille de partage du téléphone ou Facebook.
- Visiteur non connecté peut consulter les boutiques et articles. Au clic sur Acheter, le formulaire de compte apparaît; après création/connexion, la navigation reprend directement vers Trésor Chat et le vendeur.
- Bouton d'accès à Meta Ads Manager : le propriétaire doit configurer et payer sa campagne lui-même dans Meta. L'application ne crée pas/ ne paie pas automatiquement une publicité.

ETAPE 1 — SQL OBLIGATOIRE
- Dans Supabase > SQL Editor > New query, exécuter TRESOR_SPACE_V27_SQL.sql.
- La migration ajoute les colonnes, tables, policies et bucket nécessaires.
- Faire une sauvegarde avant migration.

ETAPE 2 — NOTIFICATIONS PUSH EN ARRIERE-PLAN (CONFIGURATION SERVEUR OBLIGATOIRE)
Le navigateur ne peut pas envoyer seul une notification lorsque l'application est fermée. Il faut configurer Web Push côté serveur.
1. Générer une paire de clés VAPID (publique et privée) avec web-push.
2. Déployer supabase/functions/send-message-push/index.ts comme fonction Edge Supabase.
3. Définir les secrets Edge : SUPABASE_URL, SUPABASE_SERVICE_ROLE_KEY, VAPID_PUBLIC_KEY, VAPID_PRIVATE_KEY et PUSH_WEBHOOK_SECRET.
4. Dans chat.html, renseigner la clé publique VAPID dans PUSH_PUBLIC_KEY.
5. Créer un Database Webhook sur public.messages, événement INSERT, qui appelle la fonction send-message-push et transmet l'en-tête x-tresor-webhook-secret avec la valeur PUSH_WEBHOOK_SECRET.
6. Redéployer le site. Chaque utilisateur doit ouvrir Trésor Space, se connecter et autoriser les notifications pour enregistrer son abonnement.
Sans ces étapes, seules les notifications locales lorsque l'application est ouverte sont possibles.

ETAPE 3 — META ADS
- Le bouton ouvre Meta Ads Manager et affiche l'URL de la boutique à utiliser comme destination.
- Le boutiquier doit disposer d'un compte Meta Business, configurer son audience, son budget et valider lui-même le paiement.
- Le partage Facebook fonctionne avec un lien de boutique Trésor Space; les aperçus riches de produits dépendent des métadonnées Open Graph côté serveur.

DEPLOIEMENT NETLIFY
1. Décompresser le ZIP.
2. Exécuter le SQL avant de tester les nouvelles fonctions.
3. Déposer le contenu du dossier à la racine du déploiement Netlify (index.html doit être à la racine).
4. Tester avec deux comptes : présence, saisie, photos, non-lus, likes, commentaires et achat invité.
5. Vérifier les règles RLS et les politiques de stockage dans Supabase.

NOTES IMPORTANTES
- Les notifications Push ne sont pas opérationnelles tant que la configuration VAPID + Edge Function + Database Webhook n'est pas terminée.
- Le son de saisie est joué seulement quand la discussion est active et que le navigateur autorise l'audio.
- Les compteurs d'interactions affichent les totaux; les commentaires sont publiés via une boîte de saisie.
- Le bouton Meta Ads n'automatise pas la création d'une campagne ni son paiement.
