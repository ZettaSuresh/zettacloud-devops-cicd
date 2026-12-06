
import json
from datetime import datetime, timezone
from urllib.request import Request, urlopen
from urllib.error import URLError, HTTPError

import streamlit as st

REPO = "ZettaSuresh/zettacloud-devops-cicd"
GITHUB_URL = f"https://github.com/{REPO}"
API_URL = f"https://api.github.com/repos/{REPO}/actions/runs?per_page=1"

st.set_page_config(
    page_title="ZettaCloud | DevOps Dashboard",
    page_icon="🚀",
    layout="wide"
)

@st.cache_data(ttl=30)
def get_latest_workflow():
    request = Request(
        API_URL,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "ZettaCloud-Dashboard"
        }
    )
    with urlopen(request, timeout=10) as response:
        data = json.loads(response.read().decode("utf-8"))

    runs = data.get("workflow_runs", [])
    return runs[0] if runs else None


def display_time(value):
    if not value:
        return "Not available"
    try:
        date = datetime.fromisoformat(value.replace("Z", "+00:00"))
        return date.strftime("%d %b %Y, %I:%M %p UTC")
    except ValueError:
        return value


st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #071426, #10243b);
    color: #eaf4ff;
}
.block-container {
    padding-top: 2rem;
    max-width: 1200px;
}
h1, h2, h3, p, label {
    color: #eaf4ff;
}
.hero {
    background: linear-gradient(120deg, #102b46, #123c50);
    border: 1px solid #1c6471;
    border-radius: 18px;
    padding: 28px;
    margin-bottom: 24px;
}
.hero h1 {
    color: #36e0d0;
    font-size: 38px;
    margin-bottom: 5px;
}
.hero p {
    color: #c4d9e8;
}
.metric-card {
    background: #10243b;
    border: 1px solid #21465d;
    border-radius: 14px;
    padding: 20px;
    min-height: 115px;
}
.metric-label {
    color: #9bb6c9;
    font-size: 14px;
}
.metric-value {
    color: #36e0d0;
    font-size: 23px;
    font-weight: bold;
    margin-top: 8px;
}
.panel {
    background: #10243b;
    border: 1px solid #21465d;
    border-radius: 14px;
    padding: 22px;
    margin-top: 18px;
}
.status-success {
    color: #36e0a0;
    font-weight: bold;
}
.status-failed {
    color: #ff7777;
    font-weight: bold;
}
.status-running {
    color: #ffd166;
    font-weight: bold;
}
a {
    color: #36e0d0 !important;
}
div.stButton > button {
    background: #18b9ad;
    color: #071426;
    border: 0;
    border-radius: 9px;
    font-weight: bold;
}
footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <h1>🚀 ZettaCloud</h1>
    <h3>DevOps CI/CD Monitoring Dashboard</h3>
    <p>Automated testing, continuous integration and application monitoring.</p>
</div>
""", unsafe_allow_html=True)

if st.button("🔄 Refresh Latest Pipeline Status"):
    get_latest_workflow.clear()

    with st.spinner("Fetching latest GitHub Actions status..."):
        try:
            refreshed_run = get_latest_workflow()

            if refreshed_run:
                status = refreshed_run.get("status", "unknown")
                result = refreshed_run.get("conclusion") or "In progress"

                st.success(
                    f"Dashboard refreshed! Status: {status} | Result: {result}"
                )
            else:
                st.warning("No workflow runs found.")

        except Exception as error:
            st.error(f"Refresh failed: {error}")

st.subheader("Application Overview")

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">APPLICATION</div>
        <div class="metric-value">Streamlit</div>
        <p>Hosted demo application</p>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">AUTOMATED TESTING</div>
        <div class="metric-value">Pytest</div>
        <p>Automated test execution</p>
    </div>
    """, unsafe_allow_html=True)

with c3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">CI AUTOMATION</div>
        <div class="metric-value">GitHub Actions</div>
        <p>Continuous integration</p>
    </div>
    """, unsafe_allow_html=True)

st.subheader("CI/CD Pipeline Status")

try:
    run = get_latest_workflow()

    if run:
        status = run.get("status", "unknown")
        conclusion = run.get("conclusion")
        run_number = run.get("run_number", "N/A")
        branch = run.get("head_branch", "N/A")
        commit = run.get("head_sha", "")[:7]
        workflow_name = run.get("name", "GitHub Actions")
        run_url = run.get("html_url", GITHUB_URL)
        updated = display_time(run.get("updated_at") or run.get("created_at"))

        if status == "completed" and conclusion == "success":
            message = "SUCCESS — All workflow checks passed"
            css_class = "status-success"
        elif status == "completed":
            message = f"COMPLETED — {conclusion or 'Result unavailable'}"
            css_class = "status-failed"
        else:
            message = f"IN PROGRESS — {status}"
            css_class = "status-running"

        st.markdown(f"""
        <div class="panel">
            <p class="{css_class}">● {message}</p>
            <h3>{workflow_name}</h3>
            <p>Workflow run: #{run_number}</p>
            <p>Branch: {branch}</p>
            <p>Commit: {commit}</p>
            <p>Last updated: {updated}</p>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"[View this GitHub Actions run ↗]({run_url})")

    else:
        st.warning("No GitHub Actions workflow runs were found yet.")

except (HTTPError, URLError, TimeoutError, ValueError) as error:
    st.error("Unable to retrieve the latest GitHub Actions status.")
    st.caption(f"Details: {error}")

st.subheader("Pipeline Process")

p1, p2, p3 = st.columns(3)

with p1:
    st.markdown("""
    <div class="panel">
        <h3>01 · Source Code</h3>
        <p>Code is stored in the GitHub repository.</p>
    </div>
    """, unsafe_allow_html=True)

with p2:
    st.markdown("""
    <div class="panel">
        <h3>02 · Automated Tests</h3>
        <p>GitHub Actions runs the Pytest test suite.</p>
    </div>
    """, unsafe_allow_html=True)

with p3:
    st.markdown("""
    <div class="panel">
        <h3>03 · Workflow Result</h3>
        <p>The latest test workflow result is displayed above.</p>
    </div>
    """, unsafe_allow_html=True)

st.subheader("Deployment Information")

d1, d2 = st.columns(2)

with d1:
    st.markdown("""
    <div class="panel">
        <h3>Hosting Platform</h3>
        <p>Streamlit Community Cloud</p>
        <h3>Application Framework</h3>
        <p>Python + Streamlit</p>
    </div>
    """, unsafe_allow_html=True)

with d2:
    st.markdown(f"""
    <div class="panel">
        <h3>Source Repository</h3>
        <p><a href="{GITHUB_URL}" target="_blank">View GitHub Repository ↗</a></p>
        <h3>Automation</h3>
        <p>GitHub Actions + Pytest</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")
st.markdown(
    "<p style='text-align:center;color:#9bb6c9;'>"
    "Built by ZettaCloud | Cloud FinOps & DevOps Automation"
    "</p>",
    unsafe_allow_html=True
)
