# Health Risk Classification — synthetic ML demo

Academic prototype by Ayush Das comparing seven supervised classifiers, visualizing feature relationships, and demonstrating predictions with a notebook interface.

**Educational use only.** All records are generated fiction; labels are arbitrary synthetic classes, not medical outcomes. No real patient dataset or trained model is included. Do not use this notebook to make health decisions or enter personal medical data.

## Run

```sh
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
jupyter notebook project.ipynb
```

Run all cells. `synthetic_data.py` generates reproducible demo data; no external CSV is necessary. Optional text and widget inputs should use fictional values.

## Method

- Exploratory plots, categorical encoding, stratified split and training-only scaling
- Seven classifiers, comparison, confusion matrix and feature importance
- Explicit label ordering; potentially leaking Risk_Score excluded from predictors
- Fictional sample predictions; model artifact saved locally and excluded from version control

## Limitations

The original coursework dataset is intentionally excluded. Synthetic results only demonstrate the workflow, not clinical performance. Model selection and evaluation use the same held-out split; a rigorous study would use validation/cross-validation and a separate test set. No model is clinically validated.
