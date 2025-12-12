import mlflow
import mlflow.sklearn
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Path dataset
data_path = "diabetes_preprocessing.csv"

# Load data
df = pd.read_csv(data_path)
X = df.drop("Outcome", axis=1)
y = df["Outcome"]

# Split data
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Connect ke MLflow lokal
mlflow.set_tracking_uri("http://127.0.0.1:5000")
mlflow.set_experiment("modelling")

# Aktifkan autologging sebelum training
mlflow.sklearn.autolog()

# Training model dengan autolog
with mlflow.start_run() as run:
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train, y_train)

    # prediksi dan evaluasi
    preds = model.predict(X_test)
    acc = accuracy_score(y_test, preds)

print("Accuracy:", acc)
print("Run ID:", run.info.run_id)
