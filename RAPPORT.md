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
1,12 GB pour la version normale contre 131MB pour la version slim
## Jour 3 – Sécurité dans le pipeline (secrets, SAST, SCA)

## Jour 4 – DAST, non-régression, performance du pipeline
