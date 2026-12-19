TRÉSOR SPACE — VERSION V26
==========================

BASE
- V26 est construite directement à partir de l'archive V25 fournie.
- Les pages, les fonctions marketplace, profils, administration, produits, photos et réglages Supabase sont conservés.

AMÉLIORATION TRÉSOR CHAT
1. Liste des discussions
- Actualisation de secours toutes les 10 secondes.
- Les lignes déjà affichées sont mises à jour sur place, sans vider/reconstruire toute la liste.
- Les nouveaux messages restent synchronisés par Supabase Realtime lorsqu'il est disponible.

2. Présence et « Écrit… »
- Vérification indépendante toutes les 2 secondes, sans accélérer le rechargement de la liste.
- Le heartbeat de présence conserve sa limite interne d'écriture (45 secondes) pour éviter des écritures inutiles dans Supabase.
- L'indicateur « Écrit… » est affiché si l'activité de saisie du correspondant date de moins de 5 secondes.
- Les vérifications rapides sont suspendues lorsque l'onglet est en arrière-plan.

MISE À JOUR PWA
- Service Worker renommé tresor-space-v26 afin que les installations V25 détectent le nouveau cache.
- Le script update.js et la bannière de mise à jour sont conservés.

SQL
- Aucun SQL à exécuter pour cette modification.
- Aucun changement de table, de colonne ou de policy Supabase.

DÉPLOIEMENT
1. Décompresser le ZIP.
2. Dans le même site Netlify : Deploys > Manual deploy.
3. Déposer le contenu du dossier extrait, avec index.html à la racine.
4. Tester avec deux comptes ouverts simultanément : présence, « Écrit… », réception des messages et stabilité de la liste.

À SAVOIR
- « Écrit… » dépend de la connexion Internet et des droits de mise à jour/lecture déjà configurés sur la table profils.
- Pour observer la présence et la saisie, les deux personnes doivent avoir Trésor Space ouvert.
- Une très ancienne version sans mécanisme de mise à jour ne peut pas recevoir rétroactivement la bannière : elle doit d'abord être actualisée une fois via Chrome.
