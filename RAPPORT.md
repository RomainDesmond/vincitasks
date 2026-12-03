# Rapport de TP – CI/CD M1

Nom(s) :
Dépôt :

## Jour 1 – Contrôle des changements et premier pipeline
- Règles de protection choisies et justification : 
  - Restrict deletions empêche les suprressions sur la branch, permet de protéger de mauvaises manipulations.
  - Block force pushes empêche le force push, permet de ne pas écraser d'autre commit.
  - Require a pull request before merging, oblige de passer par une pull request avant de merge, réduit les erreurs de déveoppements / création de bug
  - Dismiss stale pull request approvals when new commits are pushed
  - Require review from Code Owners, oblige la review du détenteur du répertoire git, permet de ne pas avoir des push non souhaité par le principal développeur. Il est au courant de tous ce qui se passe sur son projet.
  - Require conversation resolution before merging, oblige un message sur une merge request, permet de valider le fait que les modifications soient approuvés et pourquoi (réduit les erreurs de développement / création de bugs)
  
- Preuve du refus de push direct (capture) : </br>![alt text](<Capture d'écran 2026-11-30 122736.png>)
- Durée du pipeline avant / après cache : 
  - Durée total avant (1job): 9 secondes
  - Durée pip install (1job) : 4s
  - Durée total avant (2jobs) : 39 secondes
  - Durée total avant (2jobs) : 4 à 8 secondes (selon les jobs, lint:8s; testPython3.11:7s; testPython3.12: 4s)
  - Durée total après (2jobs) : 29 secondes
  - Durée total après (2jobs) : 3 à 4 secondes (selon les jobs, lint:4s; testPython3.11:3s; testPython3.12: 2s)

- Durée entre push et détection des tests : 10 secondes
PR cassé, on ne peut pas merge ![alt text](image.png)
- Difficultés rencontrées :
Ligne qui permet de détecter l'erreur : 
</br>![alt text](image.png)
(FAILED tests/test_tasks.py::test_health - AssertionError: assert 'ok' == 'ko') Ligne

## Jour 2 – Build, versionnement et déploiement continu
Comparaison slim et non slim :
![alt text](image-slimvsnonslim.png)

packages  sha-6df3819 (il est nommé 1.0.1 car j'ai eu un problème, j'ai donc fait résolu le problème)
le digest sha est sha256:ffcc263009522405f70b7d1f83164b99e9a44b2177bbfda0f4f81564d1ae3971
Un tag est choisi, modifiable et peut être lié à plusieurs images.
Alors d'un digest est calculé automatiquement, par conséquent non modifiable (immuable) et est lié qu'à une seule image
(il vaut mieux importer des digest du à l'immuabilité qui permet d'avoir le même comportement à chaque fois contrairement à un tag)

1,12 GB pour la version normale contre 131MB pour la version slim

Déploiement : 
![alt text](image-1.png)

Pour le changement de priorité, on est sur un changement mineur car l'ancienne version est rétrocompatible, cependant on est pas sur un simple fixe, on a de nouvelles fonctonnalités/possibilités donc on incrément le deuxième nombre 
X.+.X (on incrémente sur le plus "+")


Demande de review pour un rollback : 
![alt text](image-RB.png)

Le temps pris est 1minutes 12, dont 19 secondes de pipelines. Le plus long est d'attendre que la proposition soit validé. Il faut trouver un moyen d'accélérer celle-ci comme des notifications.
Ensuite réduire la taille de l'image ou la garder en cache est un possibilité. Peut-être supprimer certaines vérifications qui ont déjà étaient faites car on reprendre une vieille version fonctionnel.

Mes tags ne sont pas ceux du TP. On aurait du finir avec une 1.1.0 or j'ai une version 1.2.4 à la fin, ceci est du à des erreurs et ma volonté de ne pas supprimer les tags.
Sur le changement de priorité, on est sur un changement mineur car l'ancienne version est rétrocompatible, cependant on est pas sur un simple fixe, on a de nouvelles fonctonnalités/possibilités

## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)

| Fichier et ligne | Règle gitleaks | Vrai secret ou faux positif | Justification |
| :--- | :---: | ---: | - |
| app/config.py; ligne 10 | generic-api-key | Vrai | C'est un clef permettant d'accéder au storage |
| **Gras** | *Italique* | `Code` | - |
Ils trouvent une clef d'accès au storage dans les deux cas. Mais il dit que c'est possible harcodé et que c'est peu sévère comme problème. Cependant bandit trouve plus qque les leaks et trouve un leak en plus, car ce n'est pas qu'un outil qui détecte des leaks et il ne se recherche pas de la même manière que gitleaks.

Si ces secrets étaient réels, il faudrait modifier et révoquer les anciens secrets, en utilisant les bonnes pratiques pour les tuiliser. C'est à dire pas hardcodé, mais stocké dans un vault et récupéré via ce vault.
1- Créer un nouveau secret
2- mettre en place la nouvelle solution pour récupérer le nouveau secret
3- vérifier le fonctionnement
4- Révoquer les droits de l'ancien secret

On pourrait vouloir révoquer les droits de l'ancien secret mais ça implique que l'application ne peut fonctionner pendant ce temps. C'est un choix à faire. Cependant il faut le révoquer dès que possible dans tous les cas.

Les tests et déploiements passent toujours après la modificaiton 
![alt text](image-PreuveTP3A.png)
Gitleaks détecte les anciens leaks mais uniquement lorsque l'on lance à la main le workflow :
La raison est qu'ils sont encore dans l'historique. Si le workflow n'est pas lancé à la main il n'est pas lancé sur tous l'historique mais uniquement sur le dernier commit.
![alt text](image-2.png)
Avec les détails : 
![alt text](image-3.png)

Capture du leak détecté en pre-commit:
![alt text](image-4.png)    


Règles sur le main : 
![alt text](image-5.png)

Les tests qui passent ou non :
![alt text](image-6.png)

Bandit détecte plusieurs issues, dont une en high
L'image a une CVE de sévérité élevé.
sca détecte des dépendences qui ne sont pas à jour.

Liste dans code scanning (non exaustif): 
![alt text](image-7.png)

Les tests qui ne passent pas : 
![alt text](image-8.png)


| Règle | Contrôle automatisé | Où dans le pipeline | Preuve produite | Limite ou risque résiduel |
|---|---|---|---|---|
| R1 | gitleaks | workflow security dans le job secret | secret dans gitleaksignore déclenchant un échec (sauf depuis leur ajout dans ce fichier) | certains secrets ne sont pas couvers du au pattern utilisé par gitleaks |
| R2 | Règle de protection de branche (ruleset) sur main, reviewers requis sur l'environnement production | Settings › Rules, Settings › Environments › production / recette | PR avec approbation tracée, checks requis verts, validation du déploiement prod dans l'historique | L'approbation peut prendre du temps |
| R3 | trivy | jobs sca + image dans le workflow security | échec du jobs avant correction des vulnérabilités | - |
| R4 | bandit | job bandit dans le workflow security | échec du jobs lorsqu'il y avait des vulnérabilités | - |
| R5 | trivy | job image de security.yml | Log Trivy de l'image. Dockerfile avec base python:3.12-slim | - |
| R6 | - | - | - | - |
| R7 | Gitleaks | workflow security dans le job secret, rien pour les comptes techniques | plus aucun secret détecté par Gitleaks | certains secrets ne sont pas couvers du au pattern utilisé par gitleaks |
| R8 | trivyignore | dans trivyignore | - | erreur lors de l'écriture impliquant un mauvais ignore (trop long ou mauvaise CVE ignoré) |
| R9 | non couvert | Ajouter un scan qui fait un rapport | - | - |
| R10 | non couvert | il faudrait activer la rétentions dans les settings | - | - |



## Jour 4 – DAST, non-régression, performance du pipeline

TP4 fait sur le repo : https://github.com/adam-benyekkou/VinciTasks