import pandas as pd
import os
import json
from behavior import get_user_avg
from rules import calculate_risk
from ml_model import train_model, load_model, predict

print("Rule-based detection active")

df = pd.read_csv("transactions.csv")

user_avg = get_user_avg(df)

if os.path.exists("model.pkl"):
    model = load_model()
else:
    model = train_model(df, user_avg)

locations = {
    "Bangalore": [12.9716, 77.5946],
    "Delhi": [28.7041, 77.1025],
    "Mumbai": [19.0760, 72.8777],
    "Dubai": [25.2048, 55.2708]
}

output = []

for _, row in df.iterrows():
    risk, reasons = calculate_risk(row, user_avg)

    avg = user_avg[row["user_id"]]
    ml_prob = predict(model, row, avg)

    final_score = (risk + ml_prob) / 2

    if final_score > 70:
        status = "HIGH"
    elif final_score > 40:
        status = "MEDIUM"
    else:
        status = "LOW"

    data = {
        "user": row["user_id"],
        "amount": row["amount"],
        "location": row["location"],
        "coords": locations.get(row["location"], [0,0]),
        "risk": status,
        "score": round(final_score, 2),
        "reasons": reasons
    }

    output.append(data)

with open("data.json", "w") as f:
    json.dump(output, f, indent=4)

print("JSON file generated: data.json")