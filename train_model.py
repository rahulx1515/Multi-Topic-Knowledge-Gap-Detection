import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.tree import DecisionTreeClassifier
from sklearn.multioutput import MultiOutputClassifier
from sklearn.metrics import classification_report
import pickle

# Load data
data = pd.read_csv("data/students_topics.csv")

# Features
X = data[[
    "attendance",
    "study_hours",
    "algebra_score",
    "calculus_score",
    "probability_score",
    "statistics_score"
]]

# Multi-label targets
y = data[[
    "weak_algebra",
    "weak_calculus",
    "weak_probability",
    "weak_statistics"
]]

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Scaling
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Base model
dt = DecisionTreeClassifier(max_depth=4, random_state=42)

# Multi-output model
model = MultiOutputClassifier(dt)
model.fit(X_train, y_train)

# Prediction
y_pred = model.predict(X_test)

print("Multi-Topic Classification Report:\n")
print(classification_report(y_test, y_pred))

# Save model
with open("multi_topic_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("scaler.pkl", "wb") as f:
    pickle.dump(scaler, f)

print("\nModel saved successfully!")