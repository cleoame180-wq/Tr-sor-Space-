TRÉSOR SPACE V32 — CORRECTIONS AUTHENTIFICATION ET NOTIFICATIONS

Corrections :
- Déclaration de la fonction DOM avant son premier usage dans marketplace.html : le script ne s’arrête plus au chargement.
- L’état connecté / visiteur met à jour le bandeau et les boutons.
- SQL corrigé : la fonction de déclenchement est créée avant les permissions REVOKE.
- Ajout de notifications à supabase_realtime lorsque la publication existe.
- Les fonctions J’aime, commentaires et cloche de V31 sont conservées.

Installation : exécuter TRESOR_SPACE_V32_NOTIFICATIONS_SQL.sql dans Supabase, puis déployer tout le ZIP sur Netlify.
