# TP 1 — Croissance bactérienne et température

**Auteur :** Hasni Abd El Madjid Anis — USTO-MB

## Objectif

Étudier l'effet de la température (30 °C / 37 °C) sur la croissance de trois souches bactériennes : *E. coli*, *S. aureus* et *P. aeruginosa*.

## Données

Le fichier `data/raw/croissance.csv` contient les données expérimentales suivantes :

- `souche` : souche bactérienne.
- `temperature` : température d'incubation (°C).
- `replicat` : numéro du réplicat.
- `temps_h` : temps de mesure (heures).
- `DO600` : densité optique mesurée à 600 nm.

## Structure du projet

- `data/raw/` : données brutes.
- `data/processed/` : données nettoyées.
- `notebooks/` : notebooks Jupyter.
- `scripts/` : scripts Python.
- `results/` : graphiques et résultats.

## Reproduire l'analyse

Créer l'environnement Conda :

```bash
conda env create -f environment.yml
```

Activer l'environnement :

```bash
conda activate tp1
```

Lancer JupyterLab :

```bash
jupyter lab
```

Ouvrir ensuite le notebook :

`notebooks/analyse_croissance.ipynb`

Exécuter les cellules dans l'ordre pour reproduire l'analyse.

## Licence

Code : MIT.

Données : CC-BY 4.0.
![Courbes de croissance](results/courbes_croissance.png)