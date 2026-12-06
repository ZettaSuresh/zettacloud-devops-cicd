
import streamlit as st
from datetime import datetime
import json
from urllib.request import Request, urlopen
from urllib.error import URLError


# Get the latest GitHub Actions workflow status
@st.cache_data(ttl=60)
def get_latest_workflow():
    url = (
        "https://api.github.com/repos/"
        "ZettaSuresh/zettacloud-devops-cicd/actions/runs?per_page=1"
    )

    request = Request(
        url,
        headers={"User-Agent": "ZettaCloud-Dashboard"}
    )

    try:
        with urlopen(request, timeout=10) as response:
            data = json.loads(response.read().decode("utf-8"))

        runs = data.get("workflow_runs", [])

        if not runs:
            return None

        run = runs[0]

        return {
            "status": run.get("status"),
            "conclusion": run.get("conclusion"),
            "run_number": run.get("run_number"),
            "html_url": run.get("html_url"),
            "created_at": run.get("created_at")
        }

    except (URLError, TimeoutError, ValueError) as error:
        return {"error": str(error)}


# Page configuration
st.set_page_config(
    page_title="ZettaCloud | DevOps Dashboard",
    page_icon="🚀",
    layout="wide"
)


# Custom ZettaCloud theme
st.markdown("""
<style>
.stApp {
    background-color: #081426;
    color: #EAF4FF;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1200px;
}

h1, h2, h3 {
    color: #FFFFFF !important;
}

p, label {
    color: #B8C9DC !important;
}

.metric-card {
    background: #12243A;
    border: 1px solid #1E4260;
    border-radius: 12px;
    padding: 22px;
    min-height: 135px;
}

.metric-label {
    color: #9FB4CC;
    font-size: 14px;
}

.metric-value {
    color: #32D6C5;
    font-size: 28px;
    font-weight: bold;
    margin-top: 10px;
}

.metric-note {
    color: #A8BED2;
    font-size: 13px;
}

.section-card {
    background: #12243A;
    border: 1px solid #1E4260;
    border-radius: 12px;
    padding: 22px;
    margin-bottom: 15px;
}

a {
    color: #32D6C5 !important;
}
</style>
""", unsafe_allow_html=True)


# Header
st.markdown("<h1>🚀 ZettaCloud</h1>", unsafe_allow_html=True)

st.markdown(
    "<h3>DevOps CI/CD Monitoring Dashboard</h3>",
    unsafe_allow_html=True
)

st.caption(
    "Cloud automation | Continuous Integration | Continuous Deployment"
)

st.divider()


# Application overview
st.subheader("Application Overview")

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">APPLICATION STATUS</div>
        <div class="metric-value">● Running</div>
        <div class="metric-note">Dashboard available</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">AUTOMATED TESTS</div>
        <div class="metric-value">3 / 3</div>
        <div class="metric-note">Expected project tests</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">CI/CD PIPELINE</div>
        <div class="metric-value">Live Status</div>
        <div class="metric-note">Retrieved from GitHub</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")


# Actual GitHub Actions pipeline status
st.subheader("CI/CD Pipeline")

workflow = get_latest_workflow()

if workflow and "error" not in workflow:

    if workflow["status"] == "completed":
        if workflow["conclusion"] == "success":
            pipeline_status = "🟢 Successful"
        else:
            pipeline_status = "🔴 Failed"
    else:
        pipeline_status = "🟡 In Progress"

    st.markdown(f"### {pipeline_status}")

    st.write(f"Latest workflow run: #{workflow['run_number']}")

    st.write(f"Run created: {workflow['created_at']}")

    st.link_button(
        "View Actual GitHub Workflow",
        workflow["html_url"]
    )

elif workflow and "error" in workflow:
    st.warning("Unable to retrieve GitHub workflow status.")
else:
    st.info("No GitHub workflow runs found.")


# Deployment information
st.subheader("Deployment Information")

st.markdown("""
<div class="section-card">
    <p><b>Project:</b> ZettaCloud DevOps CI/CD Demo</p>
    <p><b>Platform:</b> Streamlit Community Cloud</p>
    <p><b>Testing Framework:</b> Pytest</p>
    <p><b>Automation:</b> GitHub Actions</p>
    <p><b>Repository:</b> Public GitHub Repository</p>
</div>
""", unsafe_allow_html=True)


# Project links
col1, col2 = st.columns(2)

with col1:
    st.link_button(
        "View Live Application",
        "https://zettacloud-devops-demo.streamlit.app/"
    )

with col2:
    st.link_button(
        "View GitHub Repository",
        "https://github.com/ZettaSuresh/zettacloud-devops-cicd"
    )


# Footer
st.divider()

st.caption(
    "Built by ZettaCloud | Cloud FinOps & DevOps Automation"
)

st.caption(
    f"Dashboard generated: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
)
