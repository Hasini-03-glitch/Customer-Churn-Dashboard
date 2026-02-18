# ================== IMPORTS ==================
import pandas as pd
import matplotlib
matplotlib.use('TkAgg')   # Fix for blank chart window
import matplotlib.pyplot as plt

# ================== LOAD DATA ==================
data = pd.read_csv("customer_churn_sample.csv")

print("========== DATA PREVIEW ==========")
print(data.head())

# ================== BASIC INFO ==================
print("\n========== DATA INFO ==========")
print(data.info())

# ================== CHURN RATE ==================
churn_rate = (data["Churn"] == "Yes").mean() * 100
print("\nChurn Rate: %.2f%%" % churn_rate)

print("\nTotal Customers:", len(data))
print("Churned Customers:", (data["Churn"] == "Yes").sum())
print("Active Customers:", (data["Churn"] == "No").sum())
print("Average Tenure:", round(data["Tenure"].mean(), 2))

# =====================================================
# 📊 CHART 1 — Churn by Contract
# =====================================================
plt.show()
data.groupby("Contract")["Churn"].value_counts().unstack().plot(kind="bar")
plt.title("Churn by Contract Type")
plt.xlabel("Contract")
plt.ylabel("Number of Customers")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# =====================================================
# 📊 CHART 2 — Churn by Subscription Plan
# =====================================================
plt.show()
data.groupby("SubscriptionType")["Churn"].value_counts().unstack().plot(kind="bar")
plt.title("Churn by Subscription Type")
plt.xlabel("Subscription Plan")
plt.ylabel("Customers")
plt.xticks(rotation=0)
plt.tight_layout()
plt.show()

# =====================================================
# 📊 CHART 3 — Tenure vs Monthly Charges
# =====================================================
plt.figure()
plt.scatter(data["Tenure"], data["MonthlyCharges"])
plt.title("Tenure vs Monthly Charges")
plt.xlabel("Tenure (Months)")
plt.ylabel("Monthly Charges")
plt.tight_layout()
plt.show()

# =====================================================
# 📊 CHART 4 — Monthly Charges Distribution
# =====================================================
plt.figure()
data["MonthlyCharges"].plot(kind="hist", bins=10)
plt.title("Monthly Charges Distribution")
plt.xlabel("Monthly Charges")
plt.ylabel("Frequency")
plt.tight_layout()
plt.show()

# =====================================================
# 📊 CHART 5 — Retention Rate by Tenure
# =====================================================
plt.figure()
retention = data.groupby("Tenure")["Churn"].apply(lambda x: (x == "No").mean())
retention.plot(kind="line", marker="o")
plt.title("Retention Rate by Tenure")
plt.xlabel("Tenure (Months)")
plt.ylabel("Retention Rate")
plt.tight_layout()
plt.show()

# ================== BUSINESS INSIGHTS ==================
print("\n========== BUSINESS INSIGHTS ==========")

highest_churn_contract = data.groupby("Contract")["Churn"].apply(lambda x: (x=="Yes").mean()).idxmax()
lowest_churn_contract = data.groupby("Contract")["Churn"].apply(lambda x: (x=="Yes").mean()).idxmin()

print("Highest Churn Contract Type:", highest_churn_contract)
print("Lowest Churn Contract Type:", lowest_churn_contract)

print("\nKey Observations:")
print("- Customers with Month-to-Month contracts churn more.")
print("- Retention increases as tenure increases.")
print("- High monthly charges increase churn risk.")
print("- Long-term contract customers are more loyal.")

print("\n========== TASK-2 COMPLETED SUCCESSFULLY ==========")

# Keep window open (optional)
input("\nPress ENTER to close charts...")
