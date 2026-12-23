# 🛡️ ScamText AI
### AI-Powered Scam Message Detection System

ScamText AI is a machine learning-based web application designed to identify scam messages and help users stay protected from digital fraud.

## 🚀 Features

- **AI Scam Detection** – Identifies scam and safe messages using a trained ML model.
- **Risk Score** – Displays the prediction confidence percentage.
- **Keyword Detection** – Highlights suspicious words in messages.
- **Link Detection** – Detects URLs present in messages.
- **Detection History** – Stores previously analyzed messages.
- **Total Messages Analyzed** – Displays the number of analyzed messages.
- **CSV Report Download** – Downloads detection history as a CSV file.

## 🛠️ Technologies Used

- Python
- Flask
- Machine Learning
- Scikit-learn
- Pandas
- SQLite
- HTML
- CSS

## 📂 Project Structure

```text
ScamText AI/
├── app.py
├── train_model.py
├── scam_model.pkl
├── dataset/
│   └── messages.csv
├── templates/
│   ├── index.html
│   └── result.html
├── .gitignore
└── README.md
```

## ⚙️ Installation and Setup

1. Clone the repository:

```bash
git clone https://github.com/dharunyaa19/ScamText-AI.git
```

2. Open the project folder:

```bash
cd ScamText-AI
```

3. Install dependencies:

```bash
pip install flask pandas scikit-learn joblib
```

4. Run the application:

```bash
python app.py
```

5. Open your browser:

```text
http://127.0.0.1:5000
```

## 🎯 Project Objective

To develop an AI-powered system that helps users identify suspicious messages and improve awareness of online scams.

## 🔮 Future Enhancements

- Advanced machine learning models
- Improved scam URL analysis
- Multi-language scam detection
- Real-time scam alerts
## 📸 Project Screenshots

### 🏠 Home Page
![Home Page](Screenshots/home.png)

### 🚨 Scam Detection Result
![Scam Detection](Screenshots/scam-result.png)

### ✅ Safe Message Result
![Safe Result](Screenshots/safe-result.png)

### 📊 Detection History
![Detection History](Screenshots/history.png)

---

## 👩‍💻 Developed By

**Dharunya**  
AI & Data Science Student
**Dharunya**

AI & Data Science Student