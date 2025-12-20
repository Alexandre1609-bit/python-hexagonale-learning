# Projet secondaire : Veille sur l'architecture hexagonale

## Objectifs
* Apprendre à mettre en place une **Architecture Hexagonale**.
* Comprendre les concepts d'isolation du domaine, de ports et d'adaptateurs.
* Apprendre la **POO en Python** (transition depuis Java).

## Stack technique 
* Python 3.13

## Organisation du projet 
Le projet respecte la séparation des responsabilités (Hexagonale) :

```text
C:.
│   .gitignore
│   main.py          
│   README.md
│
├───application
│   └───use_cases    
│
├───domain           
│   ├───models       
│   └───ports       
│
├───infrastructure  
│   ├───repositories 
│   └───web
│
└───tests
```

## Comment lancer le projet 
```bash
python main.py
```

