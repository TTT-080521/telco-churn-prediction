import numpy as np
import pandas as pd

ADDON_COLS = ["OnlineSecurity", "OnlineBackup", "DeviceProtection",
              "TechSupport", "StreamingTV", "StreamingMovies"]

ENGINEERED_NUM_COLS = ["tenure", "MonthlyCharges", "num_addons", "charge_change"]


def engineer_features(df: pd.DataFrame) -> pd.DataFrame:

    d = df.copy()

    for col in ADDON_COLS + ["MultipleLines"]:
        d[col] = d[col].replace({"No internet service": "No", "No phone service": "No"})

    d["num_addons"] = (d[ADDON_COLS] == "Yes").sum(axis=1)

    d["tenure_group"] = pd.cut(d["tenure"], bins=[-1, 12, 24, 48, 72],
                               labels=["0-12", "13-24", "25-48", "49-72"]).astype(str)

    avg_monthly = np.where(d["tenure"] > 0,
                           d["TotalCharges"] / d["tenure"].replace(0, 1),
                           d["MonthlyCharges"])
    d["charge_change"] = d["MonthlyCharges"] - avg_monthly

    d["auto_payment"] = np.where(d["PaymentMethod"].str.contains("automatic"), "Yes", "No")


    d = d.drop(columns=["TotalCharges"])
    return d