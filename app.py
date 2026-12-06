import streamlit as st
from modules.url_detector import analyze_url
from modules.email_detector import analyze_email
from modules.ip_analyzer import analyze_ip
from modules.history import init_db, save_scan, get_scans
from modules.reports import make_report, make_pdf_report

st.set_page_config(page_title="CyberSleuth AI", page_icon="🛡️", layout="wide")
init_db()

st.markdown("""
<style>
.main {background-color: #0b1220;}
.block-container {padding-top: 1.8rem; max-width: 1200px;}
div[data-testid="stMetric"] {background: #111c30; padding: 16px; border-radius: 12px;}
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.title("🛡️ CyberSleuth AI")
    st.caption("AI-assisted cybersecurity investigation")
    page = st.radio("Navigation", ["Dashboard", "URL Scanner", "Email Analyzer", "IP Analyzer", "Scan History", "About"])
    st.divider()
    st.caption("Educational prototype • Use only on systems and data you are authorized to analyze.")

st.title("🛡️ CyberSleuth AI")
st.caption("AI-powered threat screening and investigation assistant")

if page == "Dashboard":
    scans = get_scans(limit=1000)
    total = len(scans)
    high = sum(1 for x in scans if x["risk"] == "High")
    medium = sum(1 for x in scans if x["risk"] == "Medium")
    low = sum(1 for x in scans if x["risk"] == "Low")
    a, b, c, d = st.columns(4)
    a.metric("Total scans", total)
    b.metric("High risk", high)
    c.metric("Medium risk", medium)
    d.metric("Low risk", low)
    st.subheader("Investigation workspace")
    st.write("Choose a scanner from the sidebar to inspect a URL, email message, or IP address.")
    st.info("A risk label is a screening result, not proof that an item is malicious or safe. Confirm important findings with trusted security sources.")
    if scans:
        st.subheader("Recent activity")
        st.dataframe([{"Time":x["created_at"], "Type":x["scan_type"], "Input":x["target"], "Risk":x["risk"], "Verdict":x["verdict"]} for x in scans[:8]], use_container_width=True, hide_index=True)
    else:
        st.write("No scans yet. Run your first analysis to populate the dashboard.")

elif page == "URL Scanner":
    st.subheader("Website / URL risk screening")
    st.write("Enter a URL to inspect its structure and common phishing indicators. The scanner does not visit or open the submitted website.")
    url = st.text_input("URL", placeholder="https://example.com")
    if st.button("Analyze URL", type="primary"):
        if not url.strip():
            st.warning("Please enter a URL.")
        else:
            result = analyze_url(url.strip())
            save_scan("URL", url.strip(), result)
            col1, col2, col3 = st.columns(3)
            col1.metric("Risk level", result["risk"])
            col2.metric("Risk score", f'{result["score"]}/100')
            col3.metric("ML prediction", result.get("model_prediction", "unavailable"))
            if result.get("model_confidence") is not None:
                st.caption(f"Model confidence for its selected class: {result['model_confidence']}% (not a calibrated probability).")
            st.progress(result["score"] / 100)
            st.subheader("Indicators")
            if result["indicators"]:
                for item in result["indicators"]:
                    st.write("• " + item)
            else:
                st.write("No obvious structural warning signs were found by these basic checks.")
            st.warning("This is an educational ML screening tool. A low score does not guarantee that a website is safe; verify important findings independently.")
            st.download_button("Download PDF report", make_pdf_report("URL", url, result), file_name="cybersleuth_url_report.pdf", mime="application/pdf")
            with st.expander("View text report"):
                st.download_button("Download text report", make_report("URL", url, result), file_name="cybersleuth_url_report.txt")

elif page == "Email Analyzer":
    st.subheader("Email / message phishing screening")
    st.write("Paste the message body or email text. Avoid including passwords, private keys, or sensitive personal information.")
    message = st.text_area("Email content", height=220, placeholder="Dear customer, your account will be suspended...")
    if st.button("Analyze Email", type="primary"):
        if not message.strip():
            st.warning("Please paste an email or message.")
        else:
            result = analyze_email(message)
            save_scan("Email", message[:160].replace("\n", " "), result)
            a, b, c = st.columns(3)
            a.metric("Risk level", result["risk"])
            b.metric("Risk score", f'{result["score"]}/100')
            c.metric("Screening result", result["verdict"])
            st.progress(result["score"] / 100)
            st.subheader("Why was it flagged?")
            for item in result["indicators"] or ["No common phishing phrases were detected."]:
                st.write("• " + item)
            st.warning("Text-only analysis can miss sophisticated phishing and can flag legitimate urgent messages.")
            st.download_button("Download PDF report", make_pdf_report("Email", "Email text (not stored in report)", result), file_name="cybersleuth_email_report.pdf", mime="application/pdf")
            with st.expander("View text report"):
                st.download_button("Download text report", make_report("Email", "Email text (not stored in report)", result), file_name="cybersleuth_email_report.txt")

elif page == "IP Analyzer":
    st.subheader("IP address format and risk screening")
    st.write("Checks whether an address is valid and whether it belongs to a private, loopback, or reserved range. No external reputation lookup is performed.")
    ip = st.text_input("IP address", placeholder="8.8.8.8")
    if st.button("Analyze IP", type="primary"):
        if not ip.strip():
            st.warning("Please enter an IP address.")
        else:
            result = analyze_ip(ip.strip())
            save_scan("IP", ip.strip(), result)
            a, b, c = st.columns(3)
            a.metric("Risk level", result["risk"])
            b.metric("Risk score", f'{result["score"]}/100')
            c.metric("Screening result", result["verdict"])
            for item in result["indicators"]:
                st.write("• " + item)
            st.info("IP classification alone cannot establish malicious activity. For reputation, consult an authorized threat-intelligence provider.")
            st.download_button("Download PDF report", make_pdf_report("IP", ip, result), file_name="cybersleuth_ip_report.pdf", mime="application/pdf")

elif page == "Scan History":
    st.subheader("Saved scan history")
    scans = get_scans(limit=500)
    if scans:
        st.dataframe([{"Time":x["created_at"], "Type":x["scan_type"], "Target":x["target"], "Risk":x["risk"], "Verdict":x["verdict"], "Score":x["score"]} for x in scans], use_container_width=True, hide_index=True)
        if st.button("Clear scan history"):
            from modules.history import clear_history
            clear_history()
            st.success("History cleared. Refresh the page to update the table.")
    else:
        st.info("No scan records available.")

elif page == "About":
    st.subheader("Project overview")
    st.markdown("""
**CyberSleuth AI** is a student cybersecurity awareness and investigation prototype.

**Modules**
- URL scanner: uses a trained TF-IDF + Logistic Regression text classifier and displays additional URL indicators.
- Email analyzer: flags common social-engineering language and suspicious links.
- IP analyzer: validates IP addresses and identifies private, loopback, and reserved ranges.
- Dashboard and SQLite history: summarizes and stores local scan results.

**Technology stack:** Python, Streamlit, Pandas, scikit-learn, TF-IDF, Logistic Regression, joblib and SQLite.

**Machine Learning note:** The URL scanner uses a supervised TF-IDF + Logistic Regression model trained on the included synthetic teaching dataset. The dataset is small and illustrative, so model scores are not calibrated probabilities and performance on real-world URLs may be poor. Retrain it with a properly sourced, current, labeled dataset before making real security decisions. Email and IP modules remain rule-based. No live threat-intelligence feeds are connected. The app does not crawl websites or execute files.
""")
    st.caption("Built as an educational college project. Always verify findings independently.")
