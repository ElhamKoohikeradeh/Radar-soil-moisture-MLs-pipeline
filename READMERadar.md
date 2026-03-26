
This structure reflects the actual separation of responsibilities in the uploaded files: `mainWorkflow.py` initializes the run, `loader.py` reads Excel sheets, `preprocess.py` cleans and splits the data, `models.py` defines the estimators, `evaluation.py` handles fitting and scoring, `aggregation.py` collects outputs across parcels, and `Plots.py` produces the visual outputs. :contentReference[oaicite:6]{index=6} :contentReference[oaicite:7]{index=7} :contentReference[oaicite:8]{index=8} :contentReference[oaicite:9]{index=9} :contentReference[oaicite:10]{index=10} :contentReference[oaicite:11]{index=11}

```markdown
---

## Workflow Overview

The pipeline follows this general sequence:

1. **Load the Excel workbook**
   - Read all sheets as parcel-level datasets.

2. **Define the models**
   - Build the algorithm dictionary.

3. **Loop through parcels**
   - Preprocess each parcel dataset.
   - Remove invalid rows / outliers where applicable.
   - Split the dataset into training and testing subsets.

4. **Train and evaluate models**
   - Fit each model on the training data.
   - Predict VSM for the testing data.
   - Compute evaluation metrics.

5. **Aggregate results**
   - Reorganize outputs from parcel-wise structure into algorithm-wise structure.

6. **Generate plots**
   - Create scatter plots, regression summaries, Taylor diagrams, residual plots, radar plots, and time-series visualizations.

---

## End-to-End Pipeline

```text
Input Excel file
      ↓
load_data(file_path)
      ↓
{parcel_name: DataFrame}
      ↓
define_models()
      ↓
for each parcel:
    preprocess_data(df)
      ↓
    split_data(df, 'VSM')
      ↓
    train_evaluate_models(...)
      ↓
    parcel-level predictions + metrics
      ↓
aggregate into all_results
      ↓
plotting and diagnostics






