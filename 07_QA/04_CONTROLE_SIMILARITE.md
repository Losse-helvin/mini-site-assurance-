# Contrôle de similarité du contenu principal

Généré par `python3 tools/check_similarity.py` (lecture seule). Indice : Jaccard sur les
4-grammes de mots du contenu `<main>` (accueil : corps hors pied de page).
Seuil d'alerte : 0,20 — seuil bloquant : 0,50 (plan de tests § 2, S4).

- Pages analysées : 127
- Paires ≥ 0.20 : 228
- Paires > 0,50 (bloquantes) : 0

| Indice | Page A | Page B |
|---|---|---|
| 0.30 | electricien.html | plombier.html |
| 0.27 | electricien.html | peintre.html |
| 0.26 | macon.html | plombier.html |
| 0.26 | immobilier.html | syndics-gestionnaires.html |
| 0.26 | electricien.html | macon.html |
| 0.25 | nettoyage.html | securite.html |
| 0.25 | peintre.html | plombier.html |
| 0.24 | hotel.html | restaurant.html |
| 0.24 | macon.html | peintre.html |
| 0.24 | formation.html | nettoyage.html |
| 0.24 | boulangerie.html | commerce-alimentaire.html |
| 0.23 | dommages-ouvrage.html | tous-risques-chantier.html |
| 0.23 | assurance-acteurs-sport.html | assurance-associations.html |
| 0.23 | agence-communication.html | freelance-informatique.html |
| 0.23 | auto-utilitaire.html | marchandises-transportees.html |
| 0.23 | auto-utilitaire.html | flotte-automobile.html |
| 0.23 | boulangerie.html | restaurant.html |
| 0.22 | commerce-alimentaire.html | restaurant.html |
| 0.22 | flotte-automobile.html | marchandises-transportees.html |
| 0.22 | coiffure-esthetique.html | nettoyage.html |
| 0.22 | coiffure-esthetique.html | formation.html |
| 0.22 | garages-automobile.html | securite.html |
| 0.22 | formation.html | securite.html |
| 0.22 | electricien.html | securite.html |
| 0.22 | agence-communication.html | securite.html |
| 0.22 | electricien.html | immobilier.html |
| 0.22 | agence-communication.html | nettoyage.html |
| 0.22 | boulangerie.html | coiffure-esthetique.html |
| 0.22 | electricien.html | restaurant.html |
| 0.22 | rc-exploitation.html | rc-medicale.html |
| 0.22 | commerce-de-gros.html | restaurant.html |
| 0.22 | electricien.html | garages-automobile.html |
| 0.22 | coiffure-esthetique.html | garages-automobile.html |
| 0.22 | nettoyage.html | plombier.html |
| 0.22 | plombier.html | securite.html |
| 0.22 | plombier.html | syndics-gestionnaires.html |
| 0.22 | formation.html | restaurant.html |
| 0.22 | electricien.html | taxi-vtc.html |
| 0.22 | dommages-ouvrage.html | electricien.html |
| 0.22 | immobilier.html | plombier.html |
| 0.22 | electricien.html | nettoyage.html |
| 0.21 | boulangerie.html | electricien.html |
| 0.21 | electricien.html | syndics-gestionnaires.html |
| 0.21 | coiffure-esthetique.html | securite.html |
| 0.21 | coiffure-esthetique.html | restaurant.html |
| 0.21 | electricien.html | hotel.html |
| 0.21 | peintre.html | securite.html |
| 0.21 | agence-communication.html | electricien.html |
| 0.21 | plombier.html | restaurant.html |
| 0.21 | agence-communication.html | formation.html |

Note : les pages d'un même métier partagent un socle de mentions transverses
(disclaimer, note de hero) ; l'indice mesure l'ensemble du texte principal, pas la
structure. Une paire proche du seuil mérite une relecture éditoriale, pas forcément une réécriture.
