import pandas as pd
import os

def load_data():
    try:
        BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
        data_path = os.path.join(BASE_DIR, "data.csv")

        print("Loading data from:", data_path)

        df = pd.read_csv(data_path)

        # Convert date
        df["Price Date"] = pd.to_datetime(
    df["Price Date"],
    format="mixed",   # handles mixed formats
    dayfirst=True,
    errors="coerce"   # skips invalid rows
)

        # Sort by date
        df = df.sort_values("Price Date")

        return df

    except Exception as e:
        print("DATA LOADING ERROR:", e)
        return None


def filter_commodity(df, commodity):
    if df is None:
        return None

    data = df[df["Commodity"].str.lower() == commodity.lower()]

    if data.empty:
        return None

    return data.tail(15)