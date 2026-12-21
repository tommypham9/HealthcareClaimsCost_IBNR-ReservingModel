import pandas as pd
import matplotlib.pyplot as plt 

df = pd.read_excel("Merged_Beneficiary_Data.xlsx", sheet_name = 2)

df_filtered = df[df['STATUS'] == 'ACTIVE']

predicted_cost_m1 = df_filtered['PREDICTED_REIMBURSEMENT_2010_MODEL_1'].tolist()
predicted_cost_m2 = df_filtered['PREDICTED_REIMBURSEMENT_2010_MODEL_2'].tolist()
predicted_cost_m3 = df_filtered['PREDICTED_REIMBURSEMENT_2010_MODEL_3'].tolist()

observed_cost = df_filtered['OBSERVED_TOTAL_REIMBURSEMENT'].tolist()

residual_m1 = [observed_cost[i] - predicted_cost_m1[i] for i in range
               (len(observed_cost))]
residual_m2 = [observed_cost[i] - predicted_cost_m2[i] for i in range
               (len(observed_cost))]
residual_m3 = [observed_cost[i] - predicted_cost_m3[i] for i in range
               (len(observed_cost))]

plt.scatter(observed_cost, residual_m1, alpha = 0.6)
plt.axhline(y = 0, color ="black", linestyle = "--")
plt.xlabel("Predicted Reimbursement Model 1")
plt.ylabel("Residuals")
plt.title("Residual vs. Predicted Reimbursement of Model 1")
plt.tight_layout()
plt.savefig("Residual_vs_Predicted_Reimbursement_Model_1.png",
            dpi = 300, 
            bbox_inches = "tight",
            pad_inches  = 0.2)

plt.scatter(observed_cost, residual_m2, alpha = 0.6)
plt.axhline(y = 0, color ="black", linestyle = "--")
plt.xlabel("Predicted Reimbursement Model 2")
plt.ylabel("Residuals")
plt.title("Residual vs. Predicted Reimbursement of Model 2")
plt.tight_layout()
plt.savefig("Residual_vs_Predicted_Reimbursement_Model_2.png",
            dpi = 300, 
            bbox_inches = "tight",
            pad_inches  = 0.2)

plt.scatter(observed_cost, residual_m3, alpha = 0.6)
plt.axhline(y = 0, color ="black", linestyle = "--")
plt.xlabel("Predicted Reimbursement Model 3")
plt.ylabel("Residuals")
plt.title("Residual vs. Predicted Reimbursement of Model 3")
plt.tight_layout()
plt.savefig("Residual_vs_Predicted_Reimbursement_Model_3.png",
            dpi = 300, 
            bbox_inches = "tight",
            pad_inches  = 0.2)