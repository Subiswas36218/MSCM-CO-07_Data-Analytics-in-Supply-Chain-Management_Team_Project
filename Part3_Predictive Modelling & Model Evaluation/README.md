# DASCM 2026 — Project Part 3 (Standalone Notebooks)

This bundle contains four **separate Part 3 notebooks**. Each notebook can run independently and includes only the minimum data-preparation handoff required to reproduce its Part 3 model inputs. The full Part 1 and Part 2 analyses remain in their original notebooks and are not duplicated here.

## Files

| Notebook | Source data | Target | Task |
|---|---|---|---|
| `DASCM_2026_Part3_Manufacturing_Energy_Consumption.ipynb` | `regression_manufacturing.csv` | `Energy_Consumption_kWh` | Regression |
| `DASCM_2026_Part3_Port_Logistics_Dispatching.ipynb` | `classification_logistics.csv` | `Recommended_Dispatch_Action` | Multiclass classification |
| `DASCM_2026_Part3_Smart_Logistics_Supply_Chain.ipynb` | `smart_logistics_dataset.csv` | `Logistics_Delay` | Binary classification |
| `DASCM_2026_Part3_ECommerce_Sales_Customer_Insights.ipynb` | `realistic_e_commerce_sales_data.csv` | `Shipping Fee` | Regression |

## Run

1. Extract the ZIP so the four notebooks and four CSV files are in the same folder.
2. Create and activate a Python virtual environment.
3. Install dependencies: `pip install -r requirements_part3.txt`.
4. Open one notebook and select **Run All**. Repeat for the other datasets.
5. Each notebook saves its figures under `part3_plots/<dataset>/` and result tables under `part3_outputs/<dataset>/`.

## Modelling and evaluation

Each dataset has five models: Linear/Logistic Regression, Decision Tree, Random Forest, Gradient Boosting and AdaBoost. The first three are provisional representatives of the three models taught in class; the assignment brief does not list the exact in-class algorithms. Verify this provisional mapping against lecture materials before final submission. The latter two are additional model families shown in the Part 3 examples.

- Regression: test-set MAE, MSE, RMSE and MAPE; 10-fold CV for the same metrics. MAPE excludes zero actual targets and the notebook reports the handling explicitly.
- Classification: test-set confusion matrices, Accuracy, weighted Precision/Recall/F1 and ROC-AUC; 10-fold CV Accuracy, Precision, Recall and F1, with weighted and macro results.
- All learned preprocessing in the Part 3 modelling pipeline is fitted within the training data for each CV fold.
- Visualisations include model-comparison plots, ROC and precision-recall curves, confusion matrices, residual diagnostics, learning curves, feature importance and other class-wise/regression diagnostics where applicable.

## Saved visualisations and tables

The ZIP includes 62 generated PNG visualisations under `part3_plots/` (13 for each regression notebook and 18 for each classification notebook) and result CSV files under `part3_outputs/`. See `VISUALISATIONS_INDEX.md` for a filename-by-filename guide. The notebooks regenerate these plots on execution; review the generated metrics and figures before using them in the report.

## Before submission

- Confirm the three course-core model choices against what was taught in class.
- Review the complete dataset run metrics and select the most suitable model using both test and CV results, not a single metric alone.
- Review and edit the business interpretation, assumptions and what-if scenario.
- Include actual group member contributions in the report appendix and the required AI-use declaration.
