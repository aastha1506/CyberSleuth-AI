# Deploy CyberSleuth AI on Streamlit Community Cloud

## Before uploading

Keep these project items in the GitHub repository root: `app.py`, `requirements.txt`, `modules/`, `models/`, `dataset/`, and `scripts/`. Do **not** upload `.venv/`, `__pycache__/`, or private secrets. The included `.gitignore` excludes common local-only files. Keep `models/url_phishing_model.joblib` in the repository because the app loads this trained model at startup.

## GitHub steps

1. Sign in to https://github.com/ and create a new **public** repository named `CyberSleuth-AI` (public is simplest for a free Streamlit Community Cloud deployment).
2. In VS Code, open the **inner** `CyberSleuth-AI` folder - the one containing `app.py` and `requirements.txt`.
3. Upload the project files and folders to the repository root. You can use GitHub's **Add file → Upload files** in the browser, or Git from VS Code. Do not upload `.venv`.
4. Commit the files to the repository. Confirm `app.py` and `requirements.txt` are visible at the top level of the repository, not inside another nested `CyberSleuth-AI` folder.

## Streamlit Community Cloud steps

1. Open https://share.streamlit.io/ and sign in with the GitHub account that owns the repository.
2. Choose **Create app** / **Deploy an app**.
3. Select repository `CyberSleuth-AI`, branch `main` (or the branch you uploaded), and main file path `app.py`.
4. In advanced settings, keep the default Python 3.12 unless you have a reason to change it, then deploy. The included model uses scikit-learn 1.8.0; `requirements.txt` pins that version so the deployed environment uses the matching library version.
5. Wait for the build to finish. Streamlit will provide a public URL ending in `streamlit.app`. Share that URL with your teacher and friends.

## Important deployment notes

- The app's SQLite scan history is stored on the app's local filesystem. On Community Cloud, local files can be reset when the app is rebuilt or its environment is recreated. This prototype does not yet use a hosted database for permanent multi-user history.
- Anyone with the public app link can use the scanners. Do not enter private emails, passwords, OTPs, confidential data, or internal IP information.
- The included URL model uses a small synthetic teaching dataset. It is suitable for demonstrating an ML workflow, not for real-world security decisions.
- No VirusTotal or other live threat-intelligence API is connected.

## Local run

```powershell
python -m pip install -r requirements.txt
python -m streamlit run app.py
```
