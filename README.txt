TRÉSOR SPACE — VERSION 16 (BOUTIQUE + CONNEXION CLARIFIÉES)

CHANGEMENTS
- Dans « Ma boutique », le bouton vert « + Ajouter un produit » ouvre maintenant le formulaire. Le formulaire est masqué tant que le bouton n'est pas utilisé.
- Le formulaire contient le nom, le prix, le lien photo facultatif et la description du produit.
- Après connexion : les boutons « Me connecter » et « Créer mon compte » sont masqués ; les actions « Créer ma boutique », « Ma boutique », « Mon profil » et « Me déconnecter » deviennent visibles.
- Après déconnexion : les actions réservées au compte connecté sont masquées et « Me connecter » / « Créer mon compte » réapparaissent.
- La déconnexion concerne uniquement la session de cet appareil/navigateur.
- Correction d'un identifiant HTML dupliqué pour le numéro de contact de la boutique.

DÉPLOIEMENT
1. Décompresser ce ZIP.
2. Envoyer tous les fichiers et dossiers sur Netlify Drop, avec index.html à la racine.
3. Se connecter avec le compte propriétaire de la boutique.
4. Ouvrir « Ma boutique », sélectionner la boutique si nécessaire, puis appuyer sur le bouton vert « + Ajouter un produit ».

IMPORTANT
Cette version conserve les tables et les données Supabase existantes. Elle n'exécute aucune migration SQL et ne supprime aucune donnée.
Le champ photo attend un lien d'image (URL), comme dans la version précédente.
