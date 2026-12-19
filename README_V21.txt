TRESOR SPACE — VERSION V21 (BASE V18 + ADMIN V20 RECONSTRUIT)

CONTENU
- Marketplace et pages existantes conservées depuis la base V18.
- Trésor Chat : les messages existants ne sont plus effacés/recréés à chaque actualisation. Seuls les nouveaux messages sont ajoutés, ce qui évite le clignotement.
- Prix produit : champ texte libre (ex. 20$, 20.000fc, 15 500 francs). La version source utilisait déjà un champ texte ; le script SQL ci-joint force aussi le type text côté Supabase.
- Administration : bouton visible sur le profil du compte administrateur @cleo2006 et page /admin avec visites, visiteurs uniques, comptes, boutiques, produits et graphique sur 7 jours.
- Suivi des visites pseudonymisé : un identifiant aléatoire local par navigateur, compté au maximum une fois par jour. Aucun numéro de téléphone n'est envoyé dans les statistiques.

INSTALLATION
1. Ouvrir Supabase SQL Editor : https://supabase.com/dashboard/project/bihqdjczjbbcrzhnypkp/sql/new
2. Copier-coller le contenu de TRESOR_SPACE_V21_ADMIN_SQL.sql puis cliquer Run.
3. Quand Supabase affiche Success, ouvrir https://app.netlify.com/ et sélectionner le site calm-starlight-bfeda9.
4. Dans Deploys > Manual deploy, déposer le contenu du ZIP (décompresser le ZIP avant le dépôt si Netlify demande un dossier).
5. Tester le profil administrateur puis ouvrir https://calm-starlight-bfeda9.netlify.app/admin

IMPORTANT
Cette V21 est reconstruite à partir de l'archive V18 retrouvée et des spécifications V20 Admin récupérées dans l'historique, car l'archive ZIP V20 elle-même n'était plus présente dans les fichiers accessibles. Les fonctions Supabase doivent être activées avec le script SQL avant de tester /admin.
