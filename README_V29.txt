TRÉSOR SPACE V29

Modifications :
- Dans les discussions, le statut ne reste plus simplement « Hors ligne ».
  Il indique « En ligne » lorsque le membre est actif, sinon sa dernière
  activité : « En ligne il y a 3 minutes », « En ligne il y a 1 jour », etc.
- Les J’aime des produits sont clairement affichés avec le cœur et le nombre.
- Les boutons J’aime et commentaires sont présents dans la liste des produits
  et dans le catalogue de chaque boutique.
- Si les tables d'interactions ne sont pas encore créées dans Supabase,
  l'application affiche un message qui indique la migration à exécuter.
- Les barres fixes du profil destinataire et de saisie de V28 sont conservées.

IMPORTANT — ACTIVATION DES J’AIME
Si les tables produit_likes et produit_commentaires n'ont pas encore été
créées dans Supabase, ouvrir SQL Editor et exécuter une fois le fichier
TRESOR_SPACE_V29_SQL.sql inclus dans cette archive.
Si elles existent déjà, ne rien exécuter de plus.

Déploiement : déployer le contenu de cette archive sur Netlify en remplaçant
les fichiers de la version précédente.
