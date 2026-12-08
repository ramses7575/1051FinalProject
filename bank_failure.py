asset_liability_ratio = []
loan_deposit_ratio = []
cashmoney_asset_ratio = []

file = open("failed_banks.csv", "r")
file.readline() 

for line in file:
    num = line.strip().split(",")

    assets = float(num[1])
    liabilities = float(num[2])
    loans = float(num[3])
    deposits = float(num[4])
    cashmoney = float(num[5])

    asset_liability_ratio.append(assets / liabilities)
    loan_deposit_ratio.append(loans / deposits)
    cashmoney_asset_ratio.append(cashmoney / assets )


file.close()

print("Welcome to the ACC's (Average Consumer Calculator's) Bank Solvency Calculator. " \
"This instrument utilizes a simple algorithm to help you determine whether your bank seems to be safe or at risk (on a gradient) of bank failure. " \
"We, here at ACC, wish for the average everyday citizen of the world to be well-informed about where to park their hard-earned money, " \
"and have thus created this tool for your benefit.")

average_asset_to_liability = sum(asset_liability_ratio) / len(asset_liability_ratio)
average_loan_to_deposit = sum(loan_deposit_ratio) / len(loan_deposit_ratio)
average_cashmoney_asset_ratio = sum(cashmoney_asset_ratio) / len(cashmoney_asset_ratio)

print(average_asset_to_liability,"Is the average Assets to Liabilities ratio of these failed banks.")
print(average_loan_to_deposit, "Is the average Loans to Deposits ratio of these failed banks.")
print(average_cashmoney_asset_ratio, "Is the average Cash to Assets ratio of these failed banks.")
banks_name = input("Please enter your bank's name here:   ")

inpt_assets = float(input("Total Bank Assets: "))
inpt_cashmoney = float(input("Total Bank Cash: "))
inpt_liabilities = float(input("Total Bank Liabilities: "))
inpt_loans = float(input("Total Bank Loans: "))
inpt_deposits = float(input("Total Bank Deposits: "))

inpt_assets_to_liabilites_ratio = inpt_assets / inpt_liabilities
inpt_loans_to_deposits_ratio = inpt_loans / inpt_deposits
inpt_cashmoney_to_assets_ratio = inpt_cashmoney / inpt_assets

import matplotlib.pyplot as plt
import numpy as np

labels = [
    "Assets / Liabilities",
    "Loans / Deposits",
    "Cash / Assets",
]

avg_ratios = [
    average_asset_to_liability,
    average_loan_to_deposit,
    average_cashmoney_asset_ratio,
]

user_ratios = [
    inpt_assets_to_liabilites_ratio,
    inpt_loans_to_deposits_ratio,
    inpt_cashmoney_to_assets_ratio,
]

x = np.arange(len(labels))  
width = 0.35  

fig, ax = plt.subplots(figsize=(8, 5))

bars_avg = ax.bar(
    x - width / 2,
    avg_ratios,
    width,
    label="Failed Banks Avg",
    color="#d9534f",
)
bars_user = ax.bar(
    x + width / 2,
    user_ratios,
    width,
    label=banks_name if banks_name else "Inputted Bank",
    color="#2bb03a",
)

ax.set_ylabel("Ratio")
ax.set_title(
    f"Bank Solvency Comparison: {banks_name} vs. Failed Banks Average"
)
ax.set_xticks(x)
ax.set_xticklabels(labels)
ax.legend()
ax.grid(axis="y", linestyle="--", alpha=0.4)

ax.bar_label(bars_avg, fmt="%.2f", padding=3)
ax.bar_label(bars_user, fmt="%.2f", padding=3)

plt.tight_layout()
plt.show()

redflag = 0

print("Here is your bank stability report:")

print("Loans to Deposits Ratio:", round(inpt_loans_to_deposits_ratio, 2))
if inpt_loans_to_deposits_ratio <= average_loan_to_deposit:
    redflag +=1
    print("Loans are significant, may not be able to support sudden withdrawals.")
else:
    print("Loan-to-Deposit balance is stable.")
print("Cash to Assets Ratio:", round(inpt_cashmoney_to_assets_ratio, 2))
if inpt_cashmoney_to_assets_ratio <= average_cashmoney_asset_ratio:
    redflag += 1
    print("Liquid reserves are low.")
else:
    print("Liquidity is stable.")
print("Assets to Liabilities Ratio:", round(inpt_assets_to_liabilites_ratio))
if inpt_assets_to_liabilites_ratio <= average_asset_to_liability:
    redflag += 1
    print("Equity Cusion is 5 percent or less.")
else:
    print("Equity is sufficient and stable.")

print("Warning Status: ", redflag)

if redflag >= 2:
    print("Indicative of High Bank Distress")
elif redflag == 1:
    print("Bank Distress risk is present")
else:
    print("Bank seems to be safe. Proceed at your own risk. Good Luck in your future investments and endeavours.")





