<<<<<<< HEAD

# PhishGuard 🛡️

### Pause Before You Click.

PhishGuard is a beginner-friendly cybersecurity project designed to analyse website URLs and identify potentially suspicious characteristics using Python-based detection rules.

## About the Project

Phishing is a common cybersecurity threat in which attackers use deceptive links to trick users into sharing sensitive information.

PhishGuard aims to improve phishing awareness by analysing URL structures and presenting understandable risk indicators.

## Features

- URL input and validation
- HTTP and HTTPS checking
- IP address detection
- Suspicious keyword detection
- Punycode domain detection
- URL shortener detection
- Multiple subdomain detection
- Unusual port detection
- Long hostname detection
- Risk score calculation
- Risk level classification
- Detection explanations

## Technologies Used

| Technology | Purpose |
|---|---|
| HTML | Website structure |
| CSS | Website styling |
| JavaScript | Frontend interaction |
| Python | Detection engine |
| Flask | Backend framework |
| unittest | Automated testing |

## Project Structure

PhishGuard/
│
├── app.py
├── detector.py
├── requirements.txt
├── README.md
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

## Installation

1. Clone the repository:

   git clone YOUR_GITHUB_REPOSITORY_URL

2. Open the project folder:

   cd PhishGuard

3. Create a virtual environment:

   python -m venv .venv

4. Activate the environment on Windows:

   .venv\Scripts\Activate.ps1

5. Install dependencies:

   python -m pip install -r requirements.txt

6. Run the application:

   python app.py

7. Open your browser:

   http://127.0.0.1:5000

## Run Automated Tests

Execute:

python -m unittest discover -s tests -v

## Risk Classification

| Score | Risk Level |
|---|---|
| 0–24 | Low |
| 25–49 | Medium |
| 50–100 | High |

The score is based on predefined heuristic rules.

## Important Disclaimer

PhishGuard is an educational cybersecurity project.

It does not guarantee that a website is safe or malicious.

It does not currently use machine learning, external threat intelligence databases, or live website inspection.

A low risk score does not guarantee website safety.

## Future Improvements

- Integration with threat intelligence APIs
- Improved phishing URL detection
- Machine learning-based classification
- Domain reputation analysis
- Advanced reporting
- Cloud deployment
- Enhanced cybersecurity monitoring

## Author

Developed as a first-year cybersecurity learning project.

## Project Status

Version 1.0 – Initial working implementation.
=======
# PhishGuard
Python-based Phishing URL Detection System
>>>>>>> d93e7d93ddeeb02651f2e918718066b864bd557d
