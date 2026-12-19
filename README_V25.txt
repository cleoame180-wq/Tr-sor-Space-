TRESOR SPACE — VERSION V25
==========================

Base : V24 (fonctionnalités conservées).

CORRECTION PRINCIPALE — TRÉSOR CHAT
- La liste des discussions n'est plus vidée puis reconstruite à chaque actualisation.
- Les éléments de discussion existants sont mis à jour sur place, ce qui évite le clignotement/sursaut.
- La synchronisation périodique de secours passe de 2,5 secondes à 10 secondes.
- Les mises à jour instantanées continuent de passer par Supabase Realtime.

MISE À JOUR PWA
- Cache/service worker renommé en tresor-space-v25 pour déclencher le renouvellement du cache.
- Le mécanisme update.js de V24 est conservé.

IMPORTANT POUR LES ANCIENNES VERSIONS
Une ancienne installation ne peut afficher une notification de mise à jour que si elle avait déjà un service worker / mécanisme de vérification actif et que celui-ci vérifie le même chemin ./sw.js.
Si une très ancienne version n'avait aucun mécanisme de mise à jour, elle ne peut pas recevoir rétroactivement un bandeau injecté par V25. Les utilisateurs devront ouvrir la version actuelle via Chrome et réinstaller/actualiser l'application une première fois. Les versions ultérieures pourront ensuite proposer les mises à jour.

Aucune modification du schéma Supabase ni aucun SQL à exécuter pour cette correction.
