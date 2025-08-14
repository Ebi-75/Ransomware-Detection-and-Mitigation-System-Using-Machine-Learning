# 🛡️ Ransomware Detection and Mitigation System Using Machine Learning

## 📌 Overview
This project implements a **machine learning-based cybersecurity system** to detect and mitigate ransomware attacks.  
Ransomware encrypts user files and demands payment for decryption, often bypassing traditional antivirus solutions.  
Our approach combines **static and dynamic analysis**, file hashing, and ensemble ML models to accurately detect malicious behavior — including **zero-day ransomware** — and block it before damage occurs.

---

## 🚀 Features
- Detects ransomware in **real time**.
- **SHA-256 hashing** for file integrity verification.
- **Static & Dynamic Analysis** for comprehensive threat detection.
- Ensemble models (**Random Forest + XGBoost**) for high accuracy.
- Automatic process isolation to stop file encryption.
- Low false-positive rate (<2%).

---

## 🛠 Tech Stack
- **Programming:** Python  
- **Libraries:** Scikit-learn, Pandas, NumPy, Matplotlib, XGBoost  
- **Security Tools:** SHA-256 Hashing, API Call Analysis  
- **Environment:** Jupyter Notebook  

---

## 📊 Results
- **Accuracy:** 97%+ in detecting ransomware samples.
- **False Positives:** <2% with optimized models.
- Successfully detected **unknown ransomware variants**
