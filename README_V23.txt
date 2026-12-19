TRESOR SPACE V23 — RESTAURATION V21 + MISE A JOUR AUTOMATIQUE

BASE UTILISEE
- Base frontend : archive V21_PROFIL_ADMIN conservée dans le dossier de travail.
- Le ZIP V20 original n'a pas été retrouvé dans les fichiers accessibles. Cette V23 est une reconstruction à partir de la V21 et des spécifications V19/V20 récupérées dans l'historique ; elle n'est pas présentée comme le ZIP original V20.

FONCTIONS CONSERVEES DE LA V21
- Accueil, marketplace, création/gestion de boutique, formulaire Ajouter un produit avec photo.
- Prix libre en texte : 20$, 20.000fc, 15 500 francs, etc.
- Profil membre, photo de profil publique, fiche publique, articles et boutique.
- Bouton Administration visible pour le compte @cleo2006, page /admin et statistiques protégées : visites, visiteurs uniques, comptes, boutiques, produits et graphique 7 jours.
- Correction du clignotement de Trésor Chat par mise à jour différentielle des bulles (pas de vidage complet à chaque actualisation).
- Comptage pseudonymisé des visites sur la page d'accueil.

AMELIORATIONS V23
- Notification « Nouvelle version disponible » avec « Mettre à jour maintenant » / « Plus tard ».
- Le script de mise à jour est chargé sur accueil, marketplace, profil, chat et administration.
- Service Worker versionné V23 pour détecter et installer une nouvelle version après accord de l'utilisateur.
- Recherche de membres par pseudo OU nom affiché.
- Présence en ligne/hors ligne fondée sur profils.last_seen_at.
- Accusés de lecture : « Envoyé » / « Lu » fondés sur messages.read_at.
- Conservation de l'affichage sans clignotement dans le chat.
- SQL de compatibilité fourni pour last_seen_at, read_at et suppression des produits par leur propriétaire.

DEPLOIEMENT
1. Garder le même site Netlify calm-starlight-bfeda9.
2. Deploys > Manual deploy : extraire le ZIP puis déposer le dossier/fichiers du site.
3. Ne pas modifier ni remplacer la configuration Supabase.
4. Le SQL V21 déjà exécuté ne doit pas être relancé. Le fichier V23_COMPAT_SQL est seulement à utiliser si les colonnes/policies de présence, lecture ou suppression sont absentes.
5. Après publication, tester d'abord connexion, profil, boutique, ajout/suppression d'un produit, chat et administration.

IMPORTANT
La mise à jour automatique ne peut apparaître qu'après qu'un utilisateur ouvre ou revient dans l'application avec une connexion internet. Le système ne peut pas mettre à jour silencieusement tous les téléphones en même temps.
