TRESOR SPACE V24 — CHAT PROFESSIONNEL + RECHERCHE + PROFILS + PHOTOS

BASE
- V24 est construite à partir du ZIP V23 fourni dans cette conversation.
- Les pages, l'administration, les boutiques, les produits, les prix libres en texte et les fonctions déjà présentes sont conservés.

NOUVEAUTÉS V24
1. Trésor Chat
- Présence en ligne avec point vert lumineux et statut hors ligne.
- Accusé d'envoi : une coche blanche.
- Accusé de lecture : deux coches vertes.
- Indicateur « Écrit… » lorsque le correspondant saisit un message.
- Bulles de messages bleu intense et vert intense.
- Les photos de profil sont utilisées dans les discussions lorsqu'elles existent.
- Le pseudo n'est plus obligatoire pour ouvrir Trésor Chat.

2. Recherche des membres
- Recherche sur le nom complet, le nom affiché et le pseudo s'il existe.
- Recherche tolérante aux accents, aux morceaux de noms et aux correspondances proches.
- Résultats triés par ressemblance.

3. Profils
- Pseudo facultatif dans la fiche profil.
- Profil public consultable par les autres utilisateurs.
- Photo de profil publique si le bucket Supabase « profils » est configuré par le SQL V24.

4. Produits
- Le bouton Supprimer demande une confirmation.
- L'erreur Supabase est affichée si les droits empêchent la suppression.
- Cliquer sur la photo d'un produit l'ouvre en grand dans la marketplace, le catalogue, les profils publics et l'accueil.

5. Mise à jour
- Service Worker versionné V24.
- La bannière « Nouvelle version disponible » propose Mettre à jour maintenant / Plus tard.
- La mise à jour se propose lorsqu'un utilisateur revient dans l'application avec Internet.

ÉTAPE SUPABASE OBLIGATOIRE
- Exécuter une seule fois le fichier TRESOR_SPACE_V24_SQL.sql dans Supabase > SQL Editor.
- Ce script ajoute les colonnes nécessaires, rend username facultatif, règle les policies de lecture/écriture des messages, les accusés de lecture, les photos de profil et la suppression des produits.
- Ne pas relancer les anciens scripts V21/V23 en plus de celui-ci.

DÉPLOIEMENT
1. Extraire le ZIP.
2. Dans Netlify > ton site > Deploys > Manual deploy, déposer le contenu du dossier extrait.
3. Garder le même site et la même configuration Supabase.
4. Après le SQL et le déploiement, tester avec deux comptes différents : présence, saisie, envoi/lecture, recherche par nom, photo publique, suppression confirmée et zoom photo.

IMPORTANT
- La présence et « Écrit… » nécessitent que les deux utilisateurs aient ouvert Trésor Space avec Internet.
- Les accusés de lecture se déclenchent quand le destinataire ouvre la conversation.
- Le bandeau de mise à jour ne peut s'afficher que lorsque l'utilisateur ouvre ou revient dans l'application avec Internet.
