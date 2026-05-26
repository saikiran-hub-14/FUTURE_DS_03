import pandas as pd
import matplotlib.pyplot as pl
import seaborn as sns



# LOAD DATASETS

home_df = pd.read_csv("data/home_page_table.csv")

search_df = pd.read_csv("data/search_page_table.csv")

payment_df = pd.read_csv("data/payment_page_table.csv")

confirmation_df = pd.read_csv("data/payment_confirmation_table.csv")

user_df = pd.read_csv("data/user_table.csv")



# SHOW DATASET INFORMATION

print("\nHOME PAGE DATA\n")
print(home_df.head())

print("\nSEARCH PAGE DATA\n")
print(search_df.head())

print("\nPAYMENT PAGE DATA\n")
print(payment_df.head())

print("\nCONFIRMATION PAGE DATA\n")
print(confirmation_df.head())

print("\nUSER DATA\n")
print(user_df.head())



# UNIQUE USER COUNTS FOR EACH STAGE

home_users = home_df["user_id"].nunique()

search_users = search_df["user_id"].nunique()

payment_users = payment_df["user_id"].nunique()

confirmed_users = confirmation_df["user_id"].nunique()



# PRINT KPI METRICS

print("\nFUNNEL KPI METRICS\n")

print("Total Home Page Users:", home_users)

print("Total Search Page Users:", search_users)

print("Total Payment Page Users:", payment_users)

print("Total Confirmed Purchases:", confirmed_users)



# CONVERSION RATE

conversion_rate = (confirmed_users / home_users) * 100

dropoff_rate = 100 - conversion_rate



print("\nCONVERSION ANALYSIS\n")

print("Conversion Rate: ", round(conversion_rate, 2), "%")

print("Drop-off Rate: ", round(dropoff_rate, 2), "%")



# FUNNEL STAGE DATAFRAME

funnel_df = pd.DataFrame({

    "Stage": [
        "Home Page",
        "Search Page",
        "Payment Page",
        "Purchase Confirmation"
    ],

    "Users": [
        home_users,
        search_users,
        payment_users,
        confirmed_users
    ]

})



print("\nFUNNEL DATA\n")

print(funnel_df)



# FUNNEL BAR CHART

pl.figure(figsize=(10, 6))

sns.barplot(
    data=funnel_df,
    x="Stage",
    y="Users",
    palette="Blues_r"
)

pl.title("Marketing Funnel Analysis")

pl.xlabel("Funnel Stage")

pl.ylabel("Number of Users")

pl.tight_layout()

pl.savefig("images/funnel_analysis.png")

pl.show()



# DROPOFF ANALYSIS

drop_home_search = home_users - search_users

drop_search_payment = search_users - payment_users

drop_payment_purchase = payment_users - confirmed_users



dropoff_df = pd.DataFrame({

    "Stage": [
        "Home → Search",
        "Search → Payment",
        "Payment → Purchase"
    ],

    "Dropped Users": [
        drop_home_search,
        drop_search_payment,
        drop_payment_purchase
    ]

})



print("\nDROPOFF ANALYSIS\n")

print(dropoff_df)



# DROPOFF CHART

pl.figure(figsize=(10, 5))

sns.barplot(
    data=dropoff_df,
    x="Stage",
    y="Dropped Users",
    palette="Reds_r"
)

pl.title("Funnel Drop-off Analysis")

pl.xlabel("Drop-off Stage")

pl.ylabel("Users Dropped")

pl.tight_layout()

pl.savefig("images/dropoff_analysis.png")

pl.show()



# DEVICE ANALYSIS

device_analysis = user_df["device"].value_counts()



print("\nDEVICE ANALYSIS\n")

print(device_analysis)



# DEVICE PIE CHART

pl.figure(figsize=(7, 7))

device_analysis.plot(
    kind="pie",
    autopct="%1.1f%%"
)

pl.title("Device-wise User Distribution")

pl.ylabel("")

pl.tight_layout()

pl.savefig("images/device_distribution.png")

pl.show()



# GENDER ANALYSIS

gender_analysis = user_df["sex"].value_counts()



print("\nGENDER ANALYSIS\n")

print(gender_analysis)



# GENDER PIE CHART

pl.figure(figsize=(7, 7))

gender_analysis.plot(
    kind="pie",
    autopct="%1.1f%%"
)

pl.title("Gender-wise User Distribution")

pl.ylabel("")

pl.tight_layout()

pl.savefig("images/gender_distribution.png")

pl.show()



# DAILY USER ACTIVITY

daily_users = user_df.groupby("date")["user_id"].nunique()



print("\nDAILY USER ACTIVITY\n")

print(daily_users)



# DAILY TREND GRAPH

pl.figure(figsize=(12, 5))

daily_users.plot(
    kind="line",
    marker="o"
)

pl.title("Daily User Activity Trend")

pl.xlabel("Date")

pl.ylabel("Unique Users")

pl.grid(True)

pl.tight_layout()

pl.savefig("images/daily_user_trend.png")

pl.show()



# FINAL BUSINESS INSIGHTS

print("\nFINAL BUSINESS INSIGHTS\n")

print("1. Highest number of users entered through Home Page.")

print("2. Major drop-off occurs between Search and Payment stage.")

print("3. Conversion rate is low and can be improved.")

print("4. Device distribution helps identify dominant platform.")

print("5. User activity trend helps understand traffic behavior.")