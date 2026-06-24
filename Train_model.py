import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score
import joblib

# Load dataset
df = pd.read_csv("student_performance_data.csv")

# Features
X = df[
    [
        "study_hours_per_day",
        "attendance_percentage",
        "assignment_score",
        "midterm_score",
        "participation_score"
    ]
]

# Target
y = df["overall_score"]

# Train-Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X, y,
    test_size=0.2,
    random_state=42
)

# Random Forest Model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42
)

# Train Model
model.fit(X_train, y_train)

# Prediction
predictions = model.predict(X_test)

# Accuracy
score = r2_score(y_test, predictions)

print("R2 Score:", score)

# Save Model
joblib.dump(model, "model.pkl")

print("Model Saved Successfully!")