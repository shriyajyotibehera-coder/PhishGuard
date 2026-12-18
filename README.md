# 🛡️ PhishGuard – Phishing URL Detection System

PhishGuard is a beginner-friendly cybersecurity project developed using Python and Flask. It analyzes URLs using rule-based detection techniques to identify suspicious characteristics that may indicate a phishing attempt.

The goal of this project is to help users recognize potentially unsafe URLs and understand common phishing indicators.

## 🚀 Features

- URL analysis using rule-based detection.
- Risk score to indicate the level of URL suspicion.
- Identification of suspicious URL characteristics.
- Warning indicators to help users understand potential risks.
- Simple and user-friendly web interface.
- Unit testing using Python's `unittest` framework.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend logic and URL analysis |
| Flask | Web application framework |
| HTML | Webpage structure |
| CSS | Website styling |
| JavaScript | Frontend interactions |
| Git & GitHub | Version control and project hosting |
| unittest | Testing the detection logic |

## 📁 Project Structure

```text
PhishGuard/
│
├── app.py
├── detector.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── templates/
│   └── index.html
│
├── static/
│   ├── css/
│   │   └── style.css
│   └── js/
│       └── script.js
│
└── tests/
    └── test_detector.py
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/shriyajyotibehera-coder/PhishGuard.git
```

### 2. Navigate to the project folder

```bash
cd PhishGuard
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

### 4. Activate the virtual environment

For Windows PowerShell:

```powershell
.venv\Scripts\Activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python app.py
```

Open the local address displayed in your terminal in a web browser.

## 🧪 Testing

Run the unit tests using:

```bash
python -m unittest discover -s tests -v
```

The project currently includes 15 unit tests for the URL detection logic.

## 🔍 How It Works

1. The user enters a URL into the web application.
2. The Flask backend receives the URL.
3. The detection module examines suspicious URL characteristics using predefined rules.
4. A risk score and warning indicators are generated.
5. The results are displayed on the website.

## 🔮 Future Improvements

- Improve phishing detection accuracy.
- Integrate threat intelligence sources.
- Explore machine learning-based detection.
- Add a database for storing analysis history.
- Improve URL analysis and reporting.

## ⚠️ Disclaimer

PhishGuard is an educational cybersecurity project. Its rule-based analysis is not guaranteed to detect every phishing URL or determine whether a website is safe. Do not use its results as the sole basis for security decisions.

## 👩‍💻 Developer

**Shriya Jyoti Behera**

B.Tech CSE – Cybersecurity  
ITER, SOA University

**Project:** PhishGuard – Phishing URL Detection System

---

⭐ If you find this project interesting, consider giving the repository a star!

## 📸 Screenshots

### Homepage
![PhishGuard Homepage](Screenshots/Homepage.png)

### Detection Result
![PhishGuard Detection Result](Screenshots/Detection-result.png)