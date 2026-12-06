# CyberSleuth AI

CyberSleuth AI is an educational cybersecurity screening dashboard built with Python and Streamlit.

## Features
- URL structure screening for common phishing indicators
- Email/message screening for common social-engineering language
- IP address format and address-range classification
- Dashboard metrics and local SQLite scan history
- Downloadable text reports

## Requirements
- Python 3.10 or newer recommended
- VS Code (optional)
- Internet connection only for installing dependencies

## Run on Windows
1. Extract the ZIP file.
2. Open the `CyberSleuth-AI` folder in VS Code.
3. Open Terminal.
4. Create a virtual environment:
   `python -m venv .venv`
5. Activate it:
   `.\.venv\Scripts\Activate.ps1`
6. Install dependencies:
   `pip install -r requirements.txt`
7. Train the URL ML model (first time, and whenever you change the dataset):
   `python scripts/train_url_model.py`
8. Start the app:
   `python -m streamlit run app.py`

If PowerShell blocks activation, run:
`Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass`
Then activate again.

## Project modules
- `app.py`: Streamlit user interface and navigation
- `modules/url_detector.py`: trained URL ML prediction plus explainable indicators
- `scripts/train_url_model.py`: trains and evaluates the URL classifier
- `dataset/url_samples.csv`: small synthetic labeled teaching dataset
- `models/url_phishing_model.joblib`: trained model artifact
- `modules/email_detector.py`: email text screening
- `modules/ip_analyzer.py`: IP validation and classification
- `modules/history.py`: SQLite persistence
- `modules/reports.py`: report generation

## Important technical note
The URL scanner now uses a supervised TF-IDF + Logistic Regression model trained on the included synthetic teaching dataset. The dataset is small and illustrative, not a representative real-world phishing corpus; reported test metrics can be optimistic and do not establish production accuracy. Its score is a model output, not a calibrated probability. Email and IP analysis remain rule-based. The app does not perform live VirusTotal/reputation lookups or visit submitted websites. Do not claim that it guarantees a website is safe or malicious.

## Safe use
Only analyze information you are authorized to inspect. Do not paste passwords, OTPs, private keys, or confidential email contents. Treat results as preliminary indicators and verify important findings with trusted security tools.


## PDF reports
Each URL, email, and IP scan now includes a downloadable PDF report. The PDF contains the scan summary, detected indicators, and an educational-use disclaimer.

## Online deployment
See [DEPLOYMENT.md](DEPLOYMENT.md) for the step-by-step GitHub and Streamlit Community Cloud deployment guide.
