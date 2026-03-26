# Radar-soil-moisture-MLs-pipeline

# Soil Moisture Prediction Pipeline from Radar Backscatter and Machine Learning

This repository contains a parcel-based machine learning pipeline for predicting volumetric soil moisture (VSM) from radar-derived variables, primarily `VH`, `VV`, and `Angle`. The workflow is designed to load parcel-wise datasets from Excel files, preprocess the data, train multiple regression models, evaluate their performance, aggregate results across parcels, and generate diagnostic and publication-style plots.

The current codebase includes modules for data loading, preprocessing, model definition, training/evaluation, result aggregation, and visualization.

---

## Repository Structure

```text
.
├── aggregation.py
├── evaluation.py
├── loader.py
├── mainWorkflow.py
├── models.py
├── Plots.py
├── preprocess.py
└── Requirements.txt
