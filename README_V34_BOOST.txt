TRÉSOR SPACE V34 — SYSTÈME BOOST PROVISOIRE

Cette version ajoute la première structure du système de promotion payante.

CE QUI EST PRÉVU
- Formulaire de demande de boost : 1, 2 ou 3 jours.
- Budget libre en CDF ou USD.
- Choix M-Pesa, Orange Money ou Airtel Money et numéro du payeur.
- Enregistrement d'une demande avec statut « awaiting_provider_setup ».
- Configuration des trois numéros de réception réservée au compte Manager (table admins).
- Colonnes boost_started_at / boost_until pour classer les produits boostés.
- Fonction SQL ts_activate_verified_boost réservée au rôle serveur service_role. Elle ne peut pas être appelée par un boutiquier.

IMPORTANT
- Cette version ne déclenche PAS encore de demande USSD/mobile money.
- Elle ne confirme PAS un paiement et n'active PAS un produit à partir d'une déclaration du client.
- Les numéros de réception sont des coordonnées de réception/configuration, pas un remplacement d'un compte marchand.
- Les secrets API CinetPay ne doivent jamais être stockés dans le navigateur ou dans une table lisible par les utilisateurs.
- Après ouverture/validation du compte marchand, créer la fonction Netlify de paiement, configurer les secrets dans les variables d'environnement Netlify, vérifier les signatures webhook côté serveur, puis faire appeler ts_activate_verified_boost uniquement après vérification réelle du paiement.

INSTALLATION
1. Faire une sauvegarde du projet et de la base Supabase.
2. Dans Supabase > SQL Editor, exécuter TRESOR_SPACE_V34_BOOST_SQL.sql.
3. Déployer tous les fichiers du ZIP à la racine Netlify.
4. Vérifier que le compte Manager est bien inscrit dans public.admins.
5. Les demandes de boost restent provisoires jusqu'à l'intégration du prestataire.

Cette migration est additive et ne supprime aucune donnée existante.

Interface ajoutée dans marketplace.html et admin.html. L'accueil index.html place les produits dont boost_until est encore actif en premier.


PRÉCISION SUR CINETPAY
- Pour le guichet CinetPay standard en RD Congo, les clients peuvent payer via les opérateurs pris en charge (notamment Orange Money, Airtel Money et M-Pesa).
- Les paiements encaissés sont crédités au solde marchand CinetPay selon les délais/conditions du contrat. Le marchand demande ensuite le reversement par les canaux disponibles et activés.
- Les trois numéros dans le panneau Manager ne sont PAS les identifiants CinetPay et ne sont pas requis pour encaisser via le guichet standard. Ils sont désormais explicitement facultatifs.
- L'intégration réelle utilisera les identifiants API et le webhook CinetPay côté serveur. Le webhook déclenche une vérification serveur auprès de CinetPay avant toute activation.

RÉPARATION DES COMMENTAIRES
- Si la base a seulement reçu V29, la colonne parent_id manque alors que le site actuel la demande : le chargement des commentaires échoue.
- Exécuter TRESOR_SPACE_V35_REPARATION_COMMENTAIRES_SQL.sql dans Supabase > SQL Editor. Cette migration ajoute la colonne et les règles de lecture/publication/réponse, sans supprimer les anciens commentaires.
