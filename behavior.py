import pandas as pd

def get_user_avg(df):
    return df.groupby("user_id")["amount"].mean().to_dict()