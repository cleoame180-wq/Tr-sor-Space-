TRÉSOR SPACE V31 — NOTIFICATIONS DES PRODUITS

Nouveautés :
- Icône 🔔 en haut de l'accueil et de la Marketplace.
- Pastille rouge avec le nombre de notifications non lues.
- Notification au propriétaire lorsqu'un membre aime ou commente un produit.
- Le nom du membre et le nom du produit sont affichés.
- Un clic marque la notification comme lue et ouvre le produit.
- Pour un commentaire, la fenêtre des commentaires s'ouvre et défile jusqu'au commentaire concerné.
- Les J’aime et commentaires V29/V30 sont conservés.

INSTALLATION :
1. Exécuter le SQL V31 fourni séparément dans Supabase après V29 et V30.
2. Déployer tout le contenu du ZIP V31 sur Netlify.
3. Se connecter avec un compte vendeur et tester depuis un autre compte membre.

La notification est créée automatiquement par PostgreSQL via des déclencheurs après insertion d'un J’aime ou d'un commentaire. Les actions du vendeur sur ses propres produits ne génèrent pas de notification à lui-même.
