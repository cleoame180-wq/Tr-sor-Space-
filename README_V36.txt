TRÉSOR SPACE V36 — MESSAGERIE OFFICIELLE & NOTIFICATIONS

NOUVEAUTÉS
- Compteur rouge des messages non lus sur le bouton « Messages » de l’accueil. Il additionne les messages privés et les messages du canal officiel.
- Canal « Trésor Space » dans Trésor Chat, avec le logo de la plateforme.
- Fil officiel isolé par utilisateur : chaque compte ne lit que ses propres messages et réponses. Les annonces du Manager Numérique sont distribuées séparément à chaque compte.
- Message de bienvenue automatique à la création d’un compte. La migration ajoute aussi un message de bienvenue aux comptes déjà existants qui n’ont pas encore de fil officiel.
- Fonction d’envoi quotidien et planification à 08:00, heure de Kinshasa, si l’extension pg_cron est disponible.
- Dans l’administration : bouton « Management Boosts » qui mène à la gestion Boost existante, plus un panneau de diffusion et de réponses privées du canal officiel.
- À la première ouverture en mode application installée, une invitation propose d’activer les notifications. « Non » ferme et mémorise le choix.

INSTALLATION SQL
1. Ouvrir Supabase > SQL Editor.
2. Exécuter TRESOR_SPACE_V36_MESSAGERIE_OFFICIELLE_SQL.sql.
3. Vérifier que le résultat indique « Canal officiel Trésor Space installé ».
4. Si pg_cron ne peut pas être activé, créer dans Supabase Cron une tâche qui exécute : select public.ts_send_daily_official_message(); chaque jour à 07:00 UTC (08:00 à Kinshasa).

DÉPLOIEMENT
- Remplacer les fichiers du site par le contenu de cette archive et publier le dossier sur Netlify.
- Le service worker utilise maintenant le cache V36 ; l’application proposera la mise à jour.
- Le bouton « Management Boosts » et le panneau officiel ne s’affichent qu’après validation du compte administrateur V21.

NOTIFICATIONS TÉLÉPHONE — POINT IMPORTANT
- Le bouton « Activer » demande l’autorisation de notification via le navigateur/Android. Un site web ne peut pas forcer l’ouverture des réglages système du téléphone. Si l’autorisation est refusée, l’utilisateur doit l’activer manuellement dans les paramètres Android ou du navigateur.
- Les notifications push même lorsque l’application est fermée nécessitent encore la clé publique VAPID dans chat.html (PUSH_PUBLIC_KEY), les secrets VAPID_PUBLIC_KEY et VAPID_PRIVATE_KEY ainsi que PUSH_WEBHOOK_SECRET dans les secrets de la fonction Supabase, le déploiement de send-message-push et la configuration des webhooks Supabase pour messages et ts_official_messages. La clé publique reste vide dans cette version tant que ces secrets ne sont pas configurés.
- Sans cette configuration serveur, les compteurs et le canal fonctionnent, mais les notifications push en arrière-plan ne sont pas garanties.

SÉCURITÉ
- Les membres ne peuvent lire que les lignes dont user_id correspond à leur propre compte.
- Seuls les administrateurs inscrits dans public.admins peuvent lire tous les fils, envoyer les annonces officielles et répondre aux membres.
- Une annonce générale n'est pas stockée comme une conversation publique : une copie individuelle est créée pour chaque utilisateur.
- Cette version modifie la messagerie, l’accueil, l’administration et la fonction push ; elle ne modifie pas les données Boost existantes.
