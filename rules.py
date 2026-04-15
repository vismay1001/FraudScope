area_type = {
    "Bangalore": "Normal",
    "Delhi": "Normal",
    "Mumbai": "Normal",
    "Dubai": "Luxury"
}

def calculate_risk(row, user_avg):
    risk = 0
    reasons = []

    location = row["location"]
    area = area_type.get(location, "Normal")

    if row["amount"] > 50000:
        risk += 40
        reasons.append("High transaction amount")

    if row["device"] == "Unknown":
        risk += 20
        reasons.append("Unknown device")

    if row["time"] < 6:
        risk += 15
        reasons.append("Unusual transaction time")

    avg = user_avg[row["user_id"]]
    if row["amount"] > 3 * avg:
        risk += 25
        reasons.append("Exceeds usual spending")

    if area == "Luxury" and row["amount"] > 30000:
        risk += 20
        reasons.append("High spending in luxury area")

    return risk, reasons