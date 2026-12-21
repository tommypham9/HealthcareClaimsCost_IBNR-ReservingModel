import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, GridSearchCV
from itertools import combinations
from sklearn.pipeline import make_pipeline
from sklearn.linear_model import Ridge
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import mean_squared_error
import joblib

df_2008 = pd.read_excel("Merged_Beneficiary_Data.xlsx", sheet_name=0)
df_2009 = pd.read_excel("Merged_Beneficiary_Data.xlsx", sheet_name=1)

# Filtering the dataframes to only include rows where the STATUS column is "ACTIVE"
filtered_df_2008 = df_2008[df_2008['STATUS'] == "ACTIVE"]
filtered_df_2009 = df_2009[df_2009['STATUS'] == "ACTIVE"]

# Convert the 1's and 2's in the BENE_SEX_IDENT_CD to 0's and 1's, respectively. 
filtered_df_2008['BENE_SEX_IDENT_CD'] = filtered_df_2008['BENE_SEX_IDENT_CD'].replace({1:0, 2:1})
filtered_df_2009['BENE_SEX_IDENT_CD'] = filtered_df_2009['BENE_SEX_IDENT_CD'].replace({1:0, 2:1})

#Convert the Y's in BENE_ESRD_IND to 1's
filtered_df_2008['BENE_ESRD_IND'] = filtered_df_2008['BENE_ESRD_IND'].replace({'Y':1})
filtered_df_2009['BENE_ESRD_IND'] = filtered_df_2009['BENE_ESRD_IND'].replace({'Y': 1})

# Split the 2008,2009 data into 80% training and 20% testing sets
features_2008 = filtered_df_2008[['BENE_SEX_IDENT_CD', 
                                  'CHRONIC_COUNTS', 
                                  'AGE', 
                                  'BENE_HI_CVRAGE_TOT_MONS', 
                                  'BENE_SMI_CVRAGE_TOT_MONS',
                                  'BENE_HMO_CVRAGE_TOT_MONS',
                                  'PLAN_CVRG_MOS_NUM',
                                  'TOTAL_REIMBURSEMENT']]
X = features_2008
y = filtered_df_2009['TOTAL_REIMBURSEMENT']


X_train, X_test, y_train, y_test = train_test_split(X, y, test_size = 0.2, random_state = 42)

# Determine the best subset of features for predicting the CLAIMS_COST column in the filtered dataframes
# using Ridge regression and cross-validation to evaluate the performance of different feature subsets.
# Record the three best models. 

candidate_models = [] # a list to store candidate models and their performance metrics

for i in range(1, len(X_train.columns) + 1):
    all_i_combinations = list(combinations(X_train.columns, i))

    for combo in all_i_combinations:
        X_train_subset = X_train[list(combo)]
        X_test_subset = X_test[list(combo)]

        pipeline = make_pipeline(StandardScaler(), Ridge())

        ridge_cv = GridSearchCV(
            pipeline,
            param_grid={'ridge__alpha': np.logspace(-4, 4, 100)},
            cv = 10, 
            scoring ='neg_mean_squared_error'
        )

        ridge_cv.fit(X_train_subset, y_train)
        y_pred = ridge_cv.predict(X_test_subset)
        mse = mean_squared_error(y_test, y_pred)
        optimal_lambda = ridge_cv.best_params_['ridge__alpha']

        candidate_models.append({
            'features': combo,
            'mse': mse,
            'model' : ridge_cv.best_estimator_
        })

# Sort the candidate models by MSE in ascending order and select the top three models
candidate_models.sort(key=lambda x: x['mse'])
top_three_models = candidate_models[:3]
joblib.dump(top_three_models, 'top_three_models.pkl')