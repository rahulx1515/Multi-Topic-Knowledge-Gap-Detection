import pickle
import numpy as np

# Load model
with open("multi_topic_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("scaler.pkl", "rb") as f:
    scaler = pickle.load(f)

print("Enter Student Details:\n")

attendance = float(input("Attendance (%): "))
study_hours = float(input("Study Hours: "))
algebra = float(input("Algebra Score: "))
calculus = float(input("Calculus Score: "))
probability = float(input("Probability Score: "))
statistics = float(input("Statistics Score: "))

student = np.array([[attendance, study_hours,
                     algebra, calculus,
                     probability, statistics]])

student_scaled = scaler.transform(student)

prediction = model.predict(student_scaled)[0]

topics = ["Algebra", "Calculus", "Probability", "Statistics"]

print("\n--- Topic Analysis ---")

weak_topics = []
strong_topics = []

for i in range(len(topics)):
    if prediction[i] == 1:
        weak_topics.append(topics[i])
    else:
        strong_topics.append(topics[i])

if weak_topics:
    print("⚠ Weak in:", ", ".join(weak_topics))
else:
    print("✅ No weak topics detected")

print("Strong in:", ", ".join(strong_topics))