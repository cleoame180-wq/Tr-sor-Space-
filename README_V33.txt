TRÉSOR SPACE V33 — AMÉLIORATIONS ACCUEIL, BOUTIQUES, FACEBOOK ET MISE À JOUR

Cette version part du ZIP V32 fourni.

Modifications :
- L'accueil affiche maintenant, pour chaque produit, le profil du propriétaire, le J'aime et son compteur, les commentaires et leur compteur.
- Le bouton Commenter ouvre le produit et sa discussion de commentaires dans Marketplace.
- Le bouton Meta Ads n'apparaît que pour le propriétaire connecté de la boutique affichée.
- Le partage d'une boutique utilise une page d'aperçu serveur Netlify qui fournit les balises Open Graph et les images des produits à Facebook avant de rediriger les visiteurs vers la boutique.
- Le Chat n'affiche plus le bloc Déconnexion ni le conseil sous la barre de saisie ; les barres du Chat sont conservées.
- Le système de mise à jour PWA est renforcé : cache versionné V33, vérification à l'ouverture/au retour dans l'application, contrôle périodique, bannière de mise à jour et installation plus tolérante si un fichier secondaire manque.
- Ajout de règles Netlify pour éviter la mise en cache des scripts de mise à jour.

Installation :
1. Décompresser le ZIP et déployer TOUS les fichiers à la racine du site Netlify.
2. Ne pas remplacer uniquement index.html : le dossier netlify/functions et les fichiers sw.js, update.js et _headers doivent aussi être déployés.
3. Aucun nouveau SQL n'est nécessaire pour ces changements. Les tables J’aime/commentaires/notifications existantes de V29-V32 sont réutilisées.

Facebook :
- La page de partage renvoie les balises Open Graph et plusieurs images de produits. Facebook choisit lui-même l'image ou l'aperçu à afficher et peut mettre son aperçu en cache.
- Un partage de lien Facebook classique affiche généralement une seule image d'aperçu ; un carrousel multi-produits nécessite une campagne/catalogue Meta adapté.
- Après déploiement, tester le lien avec le Sharing Debugger de Meta pour forcer l'actualisation de l'aperçu.
