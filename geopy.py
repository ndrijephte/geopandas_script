#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Fri Feb  6 12:12:36 2026

@author: sonofgod
"""

import geopandas as gpd
import matplotlib.pyplot as plt

# importation et affichage de données
commune_togo = gpd.read_file("/home/sonofgod/Documents/FORMATION/PYTHON/DONNES_SHAPES/commune_togo.shp")
commune_togo.plot(cmap = "viridis", column = "NAME_3")



roi = gpd.read_file("/home/sonofgod/Documents/FORMATION/PYTHON/DONNES_SHAPES/limite_region_reprojected.shp")
roi.plot()

# Affichage des deux shapefiles
fig, ax = plt.subplots(1)
commune_togo.plot(ax=ax, cmap = "viridis", column = "NAME_3")
roi.plot(ax=ax, facecolor = "red")

# Intersection
roi_in_commune_togo = gpd.overlay(commune_togo, roi, how='intersection')
roi_in_commune_togo.plot(figsize = (10,10), cmap = "viridis", column = "NAME_3")

# CREATION D'UNE NOUVELLE COLONNE
roi_in_commune_togo['sup(km2)'] = roi_in_commune_togo.area/100000

# sauvegarde des données:
roi_in_commune_togo.to_file("/home/sonofgod/Documents/FORMATION/PYTHON/DONNES_SHAPES/region_savane_togo.shp")
