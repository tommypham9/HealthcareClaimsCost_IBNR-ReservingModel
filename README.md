# HealthcareClaimsCost_IBNR-ReservingModel

This repository contains Tommy Pham’s personal actuarial project. It uses ridge regression to predict Medicare reimbursements and the chain-ladder method to estimate unpaid medical claims.


### Healthcare claims cost prediction

- [`DE 1.0 Codebook.pdf`](./DE%201.0%20Codebook.pdf) — Defines the variables and coding conventions in the CMS synthetic Medicare data, including the beneficiary summary files.
- [`Predicted_Claims_Cost.py`](./Predicted_Claims_Cost.py) — Uses 2008 beneficiary data to predict 2009 reimbursements. It fits ridge regression models for all 255 nonempty predictor subsets and saves the three with the lowest validation mean squared error (MSE).
- [`top_three_models.pkl`](./top_three_models.pkl) — Stores the three selected models, including each model’s fitted scaler, regression coefficients, predictor names, and validation MSE.
- [`Predictions_2010_model_1.xlsx`](./Predictions_2010_model_1.xlsx) — Contains Model 1’s predicted 2010 reimbursement for each beneficiary.
- [`Predition_2010_model_2.xlsx`](./Predition_2010_model_2.xlsx) — Contains Model 2’s predicted 2010 reimbursement for each beneficiary.
- [`Prediction_2010_model_3.xlsx`](./Prediction_2010_model_3.xlsx) — Contains Model 3’s predicted 2010 reimbursement for each beneficiary.
- [`Models_Performance.py`](./Models_Performance.py) — Compares each model’s 2010 predictions with observed reimbursements for active beneficiaries and saves plots of the residuals.
- [Merged_Beneficiary_Data.xlsx](https://github.com/tommypham9/HealthcareClaimsCost_IBNR-ReservingModel/releases/download/v1.0/Merged_Beneficiary_Data.xlsx)
  — Contains the merged beneficiary data from 2008 through
  2010, along with the additional variables constructed for
  modeling and evaluating healthcare claims costs.
- ['Claims_Cost_INBR_Report.pdf'](./Claims_Cost_INBR_Report.pdf) — A report that captures my own journey making progress on this project. This report includes all the details and my understanding of the materials I used and produced. 

### IBNR reserving

- [`research-stats-hlth-act-ibnr.pdf`](./research-stats-hlth-act-ibnr.pdf) — The Society of Actuaries (SOA) guide explains the medical claims data, payment lags, and methods for estimating incurred but not reported (IBNR) claims.
- [`research-stats-workbook.xls`](./research-stats-workbook.xls) — The SOA companion workbook provides monthly membership and medical claim payments by incurred month and payment lag for 2001–2003.
- [`IBNR_Model.xlsm`](./IBNR_Model.xlsm) — Uses paid claims triangles to calculate development factors, backtest averaging methods, and estimate ultimate and unpaid claims as of December 31, 2003.
