# Data Analytics in Supply Chain Management (DASCM 2026)

[![Notebook CI](https://github.com/Subiswas36218/MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project/actions/workflows/notebooks.yml/badge.svg?branch=main)](https://github.com/Subiswas36218/MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project/actions/workflows/notebooks.yml)
[![GitHub Pages](https://github.com/Subiswas36218/MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project/actions/workflows/pages.yml/badge.svg?branch=main)](https://github.com/Subiswas36218/MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project/actions/workflows/pages.yml)
[![License](https://img.shields.io/github/license/Subiswas36218/MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project?color=blue)](LICENSE)
[![Last commit](https://img.shields.io/github/last-commit/Subiswas36218/MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project)](https://github.com/Subiswas36218/MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project/commits/main)
[![Stars](https://img.shields.io/github/stars/Subiswas36218/MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project?style=social)](https://github.com/Subiswas36218/MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project/stargazers)

[![Python](https://img.shields.io/badge/Python-3.12%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![Jupyter](https://img.shields.io/badge/Jupyter-Notebooks-F37626?logo=jupyter&logoColor=white)](https://jupyter.org/)
[![NumPy](https://img.shields.io/badge/NumPy-2.x-013243?logo=numpy&logoColor=white)](https://numpy.org/)
[![Pandas](https://img.shields.io/badge/Pandas-2.x-150458?logo=pandas&logoColor=white)](https://pandas.pydata.org/)
[![scikit--learn](https://img.shields.io/badge/scikit--learn-ML-F7931E?logo=scikitlearn&logoColor=white)](https://scikit-learn.org/)
[![XGBoost](https://img.shields.io/badge/XGBoost-Boosting-EC6B23)](https://xgboost.readthedocs.io/)
[![Matplotlib](https://img.shields.io/badge/Matplotlib-Visualization-11557C)](https://matplotlib.org/)
[![Seaborn](https://img.shields.io/badge/Seaborn-Statistical%20plots-4C72B0)](https://seaborn.pydata.org/)
[![GitHub Actions](https://img.shields.io/badge/Automation-GitHub%20Actions-2088FF?logo=githubactions&logoColor=white)](https://github.com/features/actions)

> **End-to-end academic analytics project:** exploratory data analysis, data-quality investigation, leakage-aware preprocessing, supervised machine learning, cross-validation, model diagnostics, visual reporting, and supply-chain decision interpretation across four datasets.

**Repository:** [Subiswas36218/MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project](https://github.com/Subiswas36218/MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project)  
**Course:** MSCM-CO-07 — Data Analytics in Supply Chain Management  
**Academic year:** 2026  
**Primary environment:** Python 3.12, Jupyter Notebook, VS Code

---

## Contents

- [Project at a glance](#project-at-a-glance)
- [Four analytical workstreams](#four-analytical-workstreams)
- [Part 1 — Exploratory data analysis](#part-1--exploratory-data-analysis)
- [Part 2 — Data preprocessing](#part-2--data-preprocessing)
- [Part 3 — Predictive modelling & Model Evaluation](#part-3--predictive-modelling-and-model-evaluation)
- [Interactive system architecture](#interactive-system-architecture)
- [Repository structure and synchronization](#repository-structure-and-synchronization)
- [Technology stack](#technology-stack)
- [Installation and execution](#installation-and-execution)
- [GitHub Actions and continuous integration](#github-actions-and-continuous-integration)
- [Outputs and reproducibility](#outputs-and-reproducibility)
- [Data governance and methodological safeguards](#data-governance-and-methodological-safeguards)
- [Team and license](#team-and-license)

## Project at a glance

The work is organized as a reproducible, three-part analytical lifecycle. Each dataset moves through the same sequence while retaining task-specific data treatment and evaluation:

| Stage | Main question | Principal deliverables |
|---|---|---|
| **Part 1 — EDA** | What is in the data, what is unreliable, and what relationships merit investigation? | Data profile, quality audit, statistical summaries, target analysis, outlier and relationship visualizations, documented hypotheses. |
| **Part 2 — Preprocessing** | How can the data be made model-ready without leakage or unjustified information loss? | Train/test split, missing-data treatment, selective outlier handling, encoding, scaling, feature engineering/selection, processed data and audit plots. |
| **Part 3 — Modelling** | Which supervised model generalizes best, and what does its error mean operationally? | Model comparison, training-only cross-validation/tuning, held-out test evaluation, diagnostics, feature interpretation and business implications. |

The guiding principle is **audit first, transform second, evaluate last**. Raw source data and the reasons for each transformation should remain traceable through all three parts.

## Four analytical workstreams

| # | Dataset | Task / target | Supply-chain question | Part 3 model families |
|---|---|---|---|---|
| 1 | **Manufacturing Energy Consumption** | Regression — `Energy_Consumption_kWh` | How do production, machine, operator, maintenance and environmental conditions relate to energy use? | Linear Regression, Random Forest, Gradient Boosting, AdaBoost, XGBoost. |
| 2 | **Port Logistics Dispatching** | Multiclass classification — `Recommended_Dispatch_Action` | Which operational dispatch action should be recommended under changing congestion, vehicle, route and terminal conditions? | Logistic Regression, Decision Tree, Random Forest, Gradient Boosting, AdaBoost. |
| 3 | **E-Commerce Sales & Customer Insights** | Regression — `Shipping Fee` | Which order, customer, product and regional characteristics explain shipping-fee variation? | Linear Regression, Decision Tree, Random Forest, Gradient Boosting, AdaBoost. |

**Data files expected under `data/`:**

- `regression_manufacturing.csv`
- `classification_logistics.csv`
- `realistic_e_commerce_sales_data.csv`

> **Repository snapshot note (30 November 2026):** the currently published `main` branch contains the manufacturing, port-logistics and e-commerce CSVs. The Smart Logistics CSV is not yet present in the checked-in `data/` directory. The same snapshot contains three Part 1 notebooks and two Part 2 notebooks; the complete four-dataset Part 2 and Part 3 notebook set still needs to be synced from the local project before the repository can be considered a complete four-by-three submission. The workflows in this package validate notebooks that are present; they do not invent or generate missing project files.

## Part 1 — Exploratory data analysis

Part 1 establishes the analytical baseline and records the data-quality decisions that downstream notebooks must respect.

### Core analysis

- Dataset dimensions, schema, data types, ranges, category cardinality and descriptive statistics.
- Missing-value counts and percentages, missingness patterns and candidate MCAR/MAR/MNAR explanations.
- Duplicate rows, repeated identifiers and conflicting duplicate records.
- Target distribution and class balance, including class-specific summaries for classification tasks.
- Univariate and bivariate distributions, box/violin plots, correlation analysis and selected multivariate visualizations.
- IQR/Z-score-based outlier screening, followed by domain review rather than automatic deletion.
- Relationship screening, nonlinear trend inspection and explicit notes about possible target leakage.

### Dataset-specific audit decisions carried forward

**Manufacturing Energy Consumption**

- The source contains an appended record block with repeated observations and repeated identifiers. Exact duplicates and non-identical identifier twins are distinguished in the audit rather than silently treated as equivalent.
- Five `Machine_Type` values labelled `Tree` were corrected using the corresponding machine identity evidence.
- Five `Shift` values labelled `Dream` were set to missing because the intended shift could not be inferred reliably.
- Four extreme-value rules are documented as provisional data-quality exclusions. The raw source remains the audit reference; target extremes are not automatically winsorized merely because they are statistically unusual.

**Port Logistics Dispatching**

- The canonical analytical block is 10,000 observations; duplicate-count definitions and conflicting repeated-ID records are documented separately.
- `Alternative_Route_Extra_km` blanks are structural when no alternative route is available. The original blanks are retained for the missingness audit and later represented in the model input with an availability indicator and a zero distance only after the split.
- Missing `Day_of_Week` values are reconstructed from valid `Event_Timestamp` values and standardized to `Mon`–`Sun` abbreviations.
- `Distance_to_Terminal_km` and `Queue_Length_vehicles` are retained as meaningful operational measurements and are excluded from automatic IQR winsorization in the latest aligned Part 2/Part 3 treatment.

**Smart Logistics and E-Commerce**

- Target definitions and potential post-outcome fields are reviewed before feature selection.
- In the Smart Logistics workstream, status/reason fields such as `Shipment_Status` and `Logistics_Delay_Reason` are excluded from predictors when they reveal or directly encode the target outcome.
- In E-Commerce, `Total Price` is checked against `Unit Price × Quantity`; any discrepancy is documented and investigated rather than silently recalculated. Customer identifiers and post-shipment status fields are not treated as ordinary predictive features.

## Part 2 — Data preprocessing

Part 2 continues from the Part 1 audit and creates model-ready data while preserving the distinction between genuine missingness, structural missingness and invalid values.

### Shared preprocessing sequence

1. **Define the modelling population and target.** Apply documented quality rules, remove rows only when the target is unusable, and preserve raw data for audit.
2. **Split before fitting transformations.** The standard design is an 80/20 train/test split; classification tasks use stratification to preserve class proportions.
3. **Investigate missingness.** Use pandas summaries and missingness plots, then explain plausible MCAR/MAR/MNAR mechanisms. Choose an appropriate imputation or structural representation per field.
4. **Handle outliers selectively.** Compare IQR and Z-score diagnostics; winsorize only defensible continuous predictors. Do not cap targets, discrete operational counts, bounded indices or domain-valid measurements without evidence.
5. **Encode categorical predictors.** Separate nominal and ordinal variables and choose one-hot or ordinal encoding according to variable meaning.
6. **Scale numeric predictors.** Use a scaler such as RobustScaler when appropriate; fit it only on training data and compare distributions before and after transformation.
7. **Engineer/select features.** Create defensible temporal, cyclic, interaction or domain-derived predictors; remove identifiers and leakage-prone fields; use diagnostics such as correlation/VIF where relevant.
8. **Validate the output.** Confirm target integrity, feature counts, missing-value treatment, train/test separation and the absence of preprocessing leakage.

### Leakage-safe implementation rule

Imputation, encoding, scaling, feature selection and other learned preprocessing must be fitted on the training fold only. During cross-validation, preprocessing belongs inside the estimator pipeline so each validation fold is transformed using parameters learned only from its corresponding training fold. The final test set is held aside for one final, unbiased evaluation after model selection.

### Port-specific structural treatment

For `Alternative_Route_Extra_km`, preserve and plot the original 2,172 missing entries during the audit. After the train/test split, represent an unavailable route with zero additional distance and retain `Alternative_Route_Available` as a separate predictor. This representation does not claim that the original value was observed as zero; it encodes the operational meaning of route unavailability.

## Part 3 — Predictive modelling

Part 3 compares five model families for each prediction task. The exact set of three algorithms taught in the course should be checked against the lecture materials; the notebooks document provisional in-class/additional model distinctions where that information is not available in the repository.

### Training, tuning and selection

- Keep the held-out test set outside hyperparameter tuning and model selection.
- Use cross-validation on the training partition for model comparison and parameter selection.
- For the corrected Manufacturing workstream, the requested grid searches use five-fold CV; the final model comparison uses the prescribed 10-fold training-CV design.
- For Port Logistics, the primary model is selected using training-only 10-fold cross-validation weighted F1, not the hold-out test score. Weighted one-vs-rest ROC-AUC is included as an additional CV measure.
- Fit the selected pipeline on the training data and evaluate it once on the untouched test set.

### Regression evaluation

Report the metrics that are appropriate to the target scale and explain their operational meaning:

- Mean Absolute Error (MAE)
- Mean Squared Error (MSE)
- Root Mean Squared Error (RMSE)
- Mean Absolute Percentage Error (MAPE), with explicit handling of zero/near-zero actual values
- Coefficient of determination (R²)

Recommended diagnostics include actual-versus-predicted plots, residual-versus-fitted plots, residual distributions and Q-Q plots, prediction error by target/prediction segment, learning curves, feature/permutation importance and partial-dependence plots where valid.

### Classification evaluation

Report a confusion matrix and class-aware test metrics:

- Accuracy
- Precision, recall and F1-score (weighted and, where useful, macro/per-class)
- ROC-AUC (one-vs-rest for multiclass problems when probability estimates are available)
- Precision-recall analysis where useful for imbalanced classes

Recommended diagnostics include normalized and raw confusion matrices, class-wise F1 heatmaps, ROC and precision-recall curves, learning curves, calibration/confidence plots and permutation/feature importance.

### Interpretation and operational value

The strongest model is not selected on a single score alone. Discuss the cost of false positives/false negatives, under- and over-estimation, class-specific weaknesses, interpretability, data availability, deployment effort, monitoring needs and limitations. Translate model errors into decisions that operations, planning, logistics, manufacturing or e-commerce stakeholders could act upon. Clearly label what-if scenarios as illustrative assumptions, not measured causal effects.

## Interactive system architecture

The diagram below shows the common pipeline. For a dataset-specific view, select a dataset and click each stage in the **[interactive architecture explorer](docs/index.html)**. The explorer is self-contained HTML and works locally; it can also be published through the Pages workflow below.

```mermaid
flowchart LR
    A[Four source CSV datasets] --> B[Part 1: EDA and data-quality audit]
    B --> C[Part 2: Split and preprocessing]
    C --> D[Part 3: Train and cross-validate models]
    D --> E[Held-out test evaluation]
    E --> F[Diagnostics and feature interpretation]
    F --> G[Business recommendations and report]

    C -. leakage-safe pipelines .-> D
    C --> H[Processed train/test data and audit plots]
    D --> I[Model comparison and CV results]
    E --> J[Metrics, predictions and diagnostic plots]
```

### Architecture layers

| Layer | Inputs | Main operations | Outputs |
|---|---|---|---|
| Data | Supplied CSVs and documented data definitions | Load, schema checks, immutable raw copy | Auditable source dataset |
| EDA | Raw data | Profile, missingness/duplicates, target, outlier and relationship analysis | EDA notebook, plot set, data-quality log |
| Preprocessing | EDA-approved analytical population | Split, impute, encode, scale, selective outlier treatment, engineer/select | Leakage-safe feature matrix and split artifacts |
| Modelling | Training data and pipeline | CV, tuning, model comparison, final fit | Selected model and CV summary |
| Evaluation | Untouched test partition | Metrics, residual/class diagnostics, interpretation | Test report, plots, predictions and business analysis |
| Automation | Source control and documentation | GitHub Actions validation and Pages deployment | CI status and interactive architecture page |

## Repository structure and synchronization

The following is the recommended complete layout as the remaining local Part 1–3 assets are committed. Existing paths in the current GitHub snapshot are retained; `Part3_Predictive Modelling & Model Evaluation/` is a suggested home for the four standalone Part 3 notebooks.

```text
MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project/
├── README.md
├── LICENSE
├── requirements.txt
├── requirements-part3.txt
├── data/
│   ├── regression_manufacturing.csv
│   ├── classification_logistics.csv
│   └── realistic_e_commerce_sales_data.csv
├── DASCM_2026_Part1_Manufacturing_Energy_Consumption_EDA_FINAL_REVISED.ipynb
├── DASCM_2026_Part1_Port_Logistics_Dispatching_EDA_FINAL_REVISED.ipynb
├── DASCM_2026_Part1_ECommerce_Sales_Customer_Insights_EDA.ipynb
├── Part2_preprocessing_only/
│   ├── DASCM_2026_Part2_Manufacturing_Energy_Consumption_Preprocessing_FIXED.ipynb
│   ├── DASCM_2026_Part2_Port_Logistics_Dispatching_Preprocessing_FIXED_DISTANCE_REVIEW.ipynb
│   ├── DASCM_2026_Part2_ECommerce_Preprocessing.ipynb
│   ├── part2_plots/
│   └── part2_outputs/
├── Part3_Predictive Modeling & Model Evaluation/
│   ├── DASCM_2026_Part3_Manufacturing_Energy_Consumption_ROUND2_FIXED.ipynb
│   ├── DASCM_2026_Part3_Port_Logistics_Dispatching_FIXED_DISTANCE_REVIEW_ALIGNED.ipynb
│   ├── DASCM_2026_Part3_ECommerce_Sales_Customer_Insights.ipynb                      # add the three standalone Part 3 notebooks
│   ├── part3_outputs/
│   ├── part3_plots/
│   └── ecommerce/
├── plots-1-updated/                          # Part 1 plots currently tracked
├── plots-2-updated/
├── plots-4/
├── docs/
│   └── index.html                            # interactive architecture explorer
└── .github/
    ├── scripts/
    │   └── validate_notebooks.py
    └── workflows/
        ├── notebooks.yml
        └── pages.yml
```

### Notebook links available in the current GitHub snapshot

| Part | Dataset | Current tracked notebook |
|---|---|---|
| Part 1 | Manufacturing | [Open EDA notebook](DASCM_2026_Part1_Manufacturing_Energy_Consumption_EDA_FINAL_REVISED.ipynb) |
| Part 1 | Port Logistics | [Open EDA notebook](DASCM_2026_Part1_Port_Logistics_Dispatching_EDA_FINAL_REVISED.ipynb) |
| Part 1 | E-Commerce | [Open EDA notebook](DASCM_2026_Part1_ECommerce_Sales_Customer_Insights_EDA.ipynb) |
| Part 2 | Manufacturing | [Open preprocessing notebook](Part2_preprocessing_only/DASCM_2026_Part2_Manufacturing_Energy_Consumption_Preprocessing_FIXED.ipynb) |
| Part 2 | Port Logistics | [Open preprocessing notebook](Part2_preprocessing_only/DASCM_2026_Part2_Port_Logistics_Dispatching_Preprocessing_FIXED_DISTANCE_REVIEW.ipynb) |
| Part 3 | Manufacturing | [Open Predictive Modelling notebook](Part3_Predictive Modeling & Model Evaluation/DASCM_2026_Part3_Manufacturing_Energy_Consumption_ROUND2_FIXED.ipynb) |
| Part 3 | Port Logistics | [Open Predictive Modelling notebook](Part3_Predictive Modeling & Model Evaluation/DASCM_2026_Part3_Port_Logistics_Dispatching_FIXED_DISTANCE_REVIEW_ALIGNED.ipynb) |
| Part 3 | Port Logistics | [Open Predictive Modelling notebook](Part3_Predictive Modeling & Model Evaluation/DASCM_2026_Part3_ECommerce_Sales_Customer_Insights.ipynb) |

The Smart Logistics Part 1 notebook, E-Commerce and Smart Logistics Part 2 notebooks, and the four Part 3 notebooks should be added from the latest locally corrected versions. Do not leave older versions with the same name in the repository when replacing them; use one clearly identified canonical notebook per dataset and part.

### Four-dataset / three-part completion matrix

| Dataset | Part 1 · EDA | Part 2 · Preprocessing | Part 3 · Modelling |
|---|---|---|---|
| Manufacturing Energy | [Tracked notebook](DASCM_2026_Part1_Manufacturing_Energy_Consumption_EDA_FINAL_REVISED.ipynb) | [Tracked notebook](Part2_preprocessing_only/DASCM_2026_Part2_Manufacturing_Energy_Consumption_Preprocessing.ipynb) | Latest corrected local notebook — **sync to `Part3_Predictive Modelling & Model Evaluation/`** |
| Port Logistics | [Tracked notebook](DASCM_2026_Part1_Port_Logistics_Dispatching_EDA_FINAL_REVISED.ipynb) | [Tracked notebook](Part2_preprocessing_only/DASCM_2026_Part2_Port_Logistics_Dispatching_Preprocessing.ipynb) | Latest corrected local notebook — **sync to `Part3_Predictive Modelling & Model Evaluation/`** |
| Smart Logistics | **To sync** | **To sync** | **To sync** |
| E-Commerce | [Tracked notebook](DASCM_2026_Part1_ECommerce_Sales_Customer_Insights_EDA.ipynb) | **To sync** | **To sync** |

The sync notes are intentional: a README should not contain links that look complete but currently point to files that are absent from the default branch. Update this matrix as each corrected notebook is committed.

## Technology stack

| Layer | Technologies | Use in this project |
|---|---|---|
| Language/runtime | Python 3.12 | Analysis and modelling |
| Notebook environment | Jupyter Notebook/Lab, IPython, VS Code | Reproducible analytical workflows |
| Data handling | NumPy, pandas | Array operations, tabular cleaning and feature preparation |
| Visualization | Matplotlib, Seaborn, Missingno | EDA, missingness and model diagnostics |
| Statistics | SciPy, Statsmodels | Statistical tests, distributions and diagnostics |
| Machine learning | scikit-learn, XGBoost | Pipelines, preprocessing, cross-validation, tuning and predictive models |
| Version control | Git, GitHub | Team collaboration and reproducible project history |
| Automation | GitHub Actions | Notebook validation and architecture-page deployment |
| Documentation | Markdown, Mermaid, HTML/CSS/JavaScript | Project documentation and interactive architecture |

The repository's `requirements.txt` remains the base environment definition. `requirements-part3.txt` adds XGBoost for the corrected Manufacturing Part 3 model comparison.

## Installation and execution

### 1. Clone the repository

```bash
git clone https://github.com/Subiswas36218/MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project.git
cd MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project
```

### 2. Create and activate a Python 3.12 virtual environment

**macOS / Linux**

```bash
python3.12 -m venv venv
source venv/bin/activate
```

**Windows PowerShell**

```powershell
py -3.12 -m venv venv
.\venv\Scripts\Activate.ps1
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
python -m pip install -r requirements.txt -r requirements-part3.txt
python -m ipykernel install --user --name dascm-2026 --display-name "Python (DASCM 2026)"
```

### 4. Launch Jupyter

```bash
jupyter lab
```

Open a notebook, select the **Python (DASCM 2026)** kernel, and execute cells in order. If a notebook is inside a subdirectory, follow its documented data path or run it from the repository root as expected by that notebook.

### 5. Execute a notebook and preserve the original

```bash
mkdir -p executed_notebooks
jupyter nbconvert --to notebook --execute \
  --ExecutePreprocessor.timeout=1200 \
  --output-dir executed_notebooks \
  path/to/notebook.ipynb
```

Full Part 3 grid searches and 10-fold evaluation can be computationally expensive. Run them locally when producing final academic results; the default CI workflow performs structural validation and does not claim to reproduce the full modelling run.

## GitHub Actions and continuous integration

Two repository workflows are included in this README kit.

### 1. Notebook validation — `.github/workflows/notebooks.yml`

Runs on pushes and pull requests to `main` when notebooks, workflow scripts or dependency files change, and can also be started manually. It:

- installs the lightweight validation dependencies;
- validates every tracked `.ipynb` file with `nbformat`;
- checks that notebook cells and source fields are structurally valid;
- validates the YAML syntax of workflow files;
- reports the notebook count and any invalid files.

It intentionally **does not execute all notebooks**. Model training, grid search, and cross-validation are resource-intensive and may depend on datasets not yet committed to this repository snapshot.

### 2. Interactive architecture deployment — `.github/workflows/pages.yml`

Publishes `docs/` to GitHub Pages whenever the architecture page or its workflow changes on `main`. To enable it:

1. Open the repository's **Settings → Pages**.
2. Under **Build and deployment**, choose **GitHub Actions** as the source.
3. Commit `docs/index.html` and `.github/workflows/pages.yml` to `main`.
4. Check the Pages workflow in the **Actions** tab.

After the first successful deployment, the project architecture will be available at:

`https://Subiswas36218.github.io/MSCM-CO-07_Data-Analytics-in-Supply-Chain-Management_Team_Project/`

The workflow status badges at the top are tied to the real workflow filenames in this package. They show a meaningful status after the corresponding workflow files have been committed and run on GitHub; before the first run GitHub may show no status.

## Outputs and reproducibility

Expected outputs are organized by analytical part and dataset:

- **Part 1:** EDA notebooks, cleaned audit summaries and visualizations under `plots-1-updated/`, `plots-2-updated/` and `plots-4/`.
- **Part 2:** processed train/test datasets, preprocessing summaries and before/after plots under `Part2_preprocessing_only/part2_outputs/` and `Part2_preprocessing_only/part2_plots/`.
- **Part 3:** model-comparison tables, CV summaries, test predictions, classification/regression diagnostics, feature-importance tables and plots under `Part3_modeling/` (create this folder when the standalone notebooks are committed).

For reproducibility:

- record the Python and package versions used for the final run;
- use fixed random seeds where appropriate and report them in the notebooks;
- do not calculate preprocessing statistics from the held-out test set;
- preserve original source files and keep derived outputs separate;
- regenerate all model metrics and plots after a preprocessing or model-selection change;
- document unresolved assumptions and instructor-confirmation items rather than inventing values.

## Data governance and methodological safeguards

- The CSV files are academic project inputs; check their source and redistribution conditions before moving them outside the course repository.
- Keep personally identifying or sensitive source data out of public commits. Use an appropriate private repository or remove the sensitive fields when distribution is not authorized.
- Do not commit virtual environments, secrets, tokens, temporary files or machine-specific paths.
- Keep the target out of feature preprocessing and avoid post-outcome fields that create leakage.
- Treat statistical outliers as investigation flags, not automatic evidence of bad data.
- Keep train/test separation intact; tune and select models using training-only cross-validation.
- Separate descriptive association and predictive performance from causal claims.

## Team and license

**Team members listed in the repository license:**

- Subhankar Biswas
- Motshidisi Simon
- Meriem Nour Ghozzi
- Lerato Fortunate Tooane

This project is distributed under the [MIT License](LICENSE). See the license file for the full terms.

---

*This README documents the intended four-dataset, three-part project lifecycle. The repository synchronization note above distinguishes the intended scope from files that were actually present in the public `main` branch when this documentation package was prepared.*
