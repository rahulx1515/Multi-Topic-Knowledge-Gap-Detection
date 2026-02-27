# 📚 Multi-Topic Knowledge Gap Detection using Machine Learning

## 🚀 Project Overview
This project implements a multi-label classification system to detect individual topic-level knowledge gaps in students.

Instead of predicting overall academic risk, this system identifies specific weak subjects (Algebra, Calculus, Probability, Statistics) to enable personalized learning.

---

## 🎯 Problem Statement
Traditional learning systems provide general feedback.
This project detects topic-wise weaknesses automatically using Machine Learning.

---

## 🧠 ML Approach

- Multi-label classification
- MultiOutputClassifier
- DecisionTreeClassifier (max_depth tuned)
- StandardScaler for normalization

---

## 📊 Features Used

- Attendance
- Study Hours
- Algebra Score
- Calculus Score
- Probability Score
- Statistics Score

---

## 🎯 Target Labels

- weak_algebra
- weak_calculus
- weak_probability
- weak_statistics

---

## 📂 Project Structure

```
Multi-Topic-Knowledge-Gap-Detection
│
├── data/
│   └── students_topics.csv
│
├── generate_data.py
├── train_model.py
├── predict.py
├── multi_topic_model.pkl
├── scaler.pkl
├── requirements.txt
└── README.md
```

## ▶️ How to Run

1. Install dependencies:
   pip install -r requirements.txt

2. Generate dataset:
   python generate_data.py

3. Train model:
   python train_model.py

4. Run prediction:
   python predict.py

---

## 💡 Future Improvements

- Flask backend integration
- Real student dataset
- Auto recommendation system
- Dashboard visualization

---

## 👨‍💻 Author
Rahul  

B.Tech CSE
