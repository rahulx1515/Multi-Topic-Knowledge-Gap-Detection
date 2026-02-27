import pandas as pd
import numpy as np

np.random.seed(42)
rows = 300

attendance = np.random.randint(40, 100, rows)
study_hours = np.random.randint(1, 5, rows)

algebra_score = np.random.randint(20, 100, rows)
calculus_score = np.random.randint(20, 100, rows)
probability_score = np.random.randint(20, 100, rows)
statistics_score = np.random.randint(20, 100, rows)

# Weak logic (realistic rule)
weak_algebra = ((algebra_score < 50) | 
                ((algebra_score < 60) & (study_hours < 2))).astype(int)

weak_calculus = ((calculus_score < 50) | 
                 ((calculus_score < 60) & (attendance < 60))).astype(int)

weak_probability = ((probability_score < 50) | 
                    ((probability_score < 60) & (study_hours < 2))).astype(int)

weak_statistics = ((statistics_score < 50) | 
                   ((statistics_score < 60) & (attendance < 60))).astype(int)

data = pd.DataFrame({
    "attendance": attendance,
    "study_hours": study_hours,
    "algebra_score": algebra_score,
    "calculus_score": calculus_score,
    "probability_score": probability_score,
    "statistics_score": statistics_score,
    "weak_algebra": weak_algebra,
    "weak_calculus": weak_calculus,
    "weak_probability": weak_probability,
    "weak_statistics": weak_statistics
})

data.to_csv("data/students_topics.csv", index=False)

print("Multi-topic dataset created successfully!")