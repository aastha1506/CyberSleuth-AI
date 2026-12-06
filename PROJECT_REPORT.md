# CyberSleuth AI – Project Report

## 1. Abstract
CyberSleuth AI is an educational cybersecurity screening application designed to help users identify common warning signs in URLs, email messages, and IP addresses. It provides a single dashboard, preliminary risk levels, explanations of detected indicators, scan history, and downloadable reports. The prototype is implemented in Python using Streamlit and SQLite.

## 2. Problem Statement
Users regularly encounter suspicious links and messages. Many users may not recognize common warning signs such as unusual URL structure, urgency-based language, requests for sensitive information, or misleading links. A simple interface can help users perform an initial screening and understand why an item may deserve closer inspection.

## 3. Objectives
- Build a simple cybersecurity analysis dashboard.
- Screen URLs for common phishing-related structural indicators.
- Screen email text for common social-engineering indicators.
- Validate IP addresses and classify special address ranges.
- Store scan history locally and generate downloadable reports.
- Explain findings in understandable language.

## 4. Technology Stack
Python, Streamlit, SQLite, Python standard library, Pandas, NumPy, Scikit-learn and Matplotlib (dependencies included for future ML extension).

## 5. System Modules
1. URL Scanner – applies a supervised TF-IDF character n-gram + Logistic Regression classifier to URL text and also lists explainable structural indicators such as non-HTTPS scheme, long URLs, suspicious terms, URL shorteners, and IP-based hosts.
2. Email Analyzer – checks for urgency language, sensitive-information requests, links, and generic greetings.
3. IP Analyzer – validates IPv4/IPv6 and identifies private, loopback, reserved, multicast, and unspecified ranges.
4. Dashboard – summarizes scan totals and risk labels.
5. History – saves results in a local SQLite database.
6. Reports – exports a formatted PDF summary of an individual URL, email, or IP scan; a text report is also available for URL and email scans.

## 6. Methodology
The application accepts user input through Streamlit. For URL classification, a labeled CSV is split into training and test sets; a TF-IDF character n-gram vectorizer converts URL text into numeric features, and Logistic Regression learns to classify the samples as phishing or legitimate. The model is evaluated on a held-out split and saved with joblib. At scan time, the model predicts a class and produces a phishing score used for preliminary Low, Medium, or High screening categories. Additional URL indicators are displayed for context. Email analysis uses keyword/pattern rules, while IP analysis uses Python IP address utilities. Results are saved in SQLite.

## 7. Limitations
- The URL model is trained on a small synthetic teaching dataset, not a large, representative real-world corpus.
- The URL model score is not a calibrated probability; test performance on synthetic data does not imply real-world detection accuracy.
- Email analysis remains rule-based; IP analysis classifies address ranges but does not check reputation.
- No live threat-intelligence API or domain reputation service is connected.
- No website crawling, malware execution, or attachment analysis is performed.
- False positives and false negatives are possible.
- IP format/range classification does not determine reputation.

## 8. PDF Report Generation
The application uses ReportLab to generate downloadable PDF reports containing scan type, target, risk level, score, verdict, detected indicators, and an educational-use disclaimer. Reports are generated in memory and downloaded directly from the Streamlit interface.

## 9. Future Scope
- Replace the synthetic sample data with a current, legally obtained, carefully deduplicated labeled dataset; evaluate with time-based and domain-separated splits, precision, recall, F1-score, and false-positive analysis.
- Add authorized threat-intelligence API integration.
- Improve email analysis using NLP.
- Add user authentication and role-based access.
- Export PDF reports and add richer visual analytics.
- Add unit tests and deployment.

## 10. Conclusion
CyberSleuth AI demonstrates how a Python web interface can combine multiple basic cybersecurity screening utilities into one application. It helps users understand common indicators while clearly communicating the limitations of automated screening.
