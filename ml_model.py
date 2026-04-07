from sklearn.linear_model import LogisticRegression
import joblib

def train_model(df, user_avg):
    features = []
    labels = []

    for _, row in df.iterrows():
        avg = user_avg[row["user_id"]]

        amount_norm = row["amount"] / avg
        new_device = 1 if row["device"] == "Unknown" else 0
        night = 1 if row["time"] < 6 else 0
        high_amount = 1 if row["amount"] > 50000 else 0

        features.append([amount_norm, new_device, night, high_amount])

        fraud = 1 if (high_amount or new_device or night) else 0
        labels.append(fraud)

    model = LogisticRegression()
    model.fit(features, labels)

    joblib.dump(model, "model.pkl")

    return model


def load_model():
    return joblib.load("model.pkl")


def predict(model, row, avg):
    features = [[
        row["amount"] / avg,
        1 if row["device"] == "Unknown" else 0,
        1 if row["time"] < 6 else 0,
        1 if row["amount"] > 50000 else 0
    ]]

    return model.predict_proba(features)[0][1] * 100