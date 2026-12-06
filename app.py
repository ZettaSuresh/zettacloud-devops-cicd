import json
from datetime import datetime
from urllib.error import URLError
from urllib.request import Request, urlopen

import streamlit as st


REPOSITORY = "ZettaSuresh/zettacloud-devops-cicd"
LIVE_APP_URL = "https://zettacloud-devops-demo.streamlit.app/"
GITHUB_REPOSITORY_URL = f"https://github.com/{REPOSITORY}"
WORKFLOW_API_URL = (
    f"https://api.github.com/repos/{REPOSITORY}/actions/runs?per_page=1"
)


@st.cache_data(ttl=60)
def get_latest_workflow():
    """Return the latest public GitHub Actions run, or an error message."""
    request = Request(
        WORKFLOW_API_URL,
        headers={
            "Accept": "application/vnd.github+json",
            "User-Agent": "ZettaCloud-DevOps-Dashboard",
        },
    )
    try:
        with urlopen(request, timeout=10) as response:
            payload = json.loads(response.read().decode("utf-8"))

        runs = payload.get("workflow_runs", [])
        if not runs:
            return {"error": "No workflow runs were found."}

        run = runs[0]
        return {
            "status": run.get("status", "unknown"),
            "conclusion": run.get("conclusion"),
            "run_number": run.get("run_number"),
            "created_at": run.get("created_at"),
            "html_url": run.get("html_url"),
            "branch": run.get("head_branch"),
            "commit": (run.get("head_sha") or "")[:7],
        }
    except (URLError, TimeoutError, ValueError, OSError) as error:
        return {"error": str(error)}


st.set_page_config(
    page_title="ZettaCloud | DevOps Dashboard",
    page_icon="🚀",
    layout="wide",
)

st.markdown(
    """
    <style>
    .stApp {
        background: #081426;
        color: #EAF4FF;
    }
    .block-container {
        max-width: 1180px;
        padding-top: 2rem;
        padding-bottom: 2rem;
    }
    h1, h2, h3, h4 { color: #FFFFFF !important; }
    p, label, .stCaption { color: #B8C9DC; }
    .zc-card {
        background: #12243A;
        border: 1px solid #1E4260;
        border-radius: 14px;
        padding: 20px;
        min-height: 118px;
    }
    .zc-label {
        color: #9FB4CC;
        font-size: 0.82rem;
        letter-spacing: 0.04em;
    }
    .zc-value {
        color: #32D6C5;
        font-size: 1.65rem;
        font-weight: 700;
        margin-top: 8px;
    }
    a { color: #32D6C5 !important; }
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown("# 🚀 ZettaCloud")
st.markdown("### DevOps CI/CD Monitoring Dashboard")
st.caption(
    "A demonstration of source control, automated testing, "
    "CI workflows and hosted application monitoring."
)
st.divider()

st.subheader("Application Overview")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(
        """
        <div class="zc-card">
            <div class="zc-label">APPLICATION</div>
            <div class="zc-value">Streamlit</div>
            <div>Hosted demo application</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col2:
    st.markdown(
        """
        <div class="zc-card">
            <div class="zc-label">AUTOMATED TESTS</div>
            <div class="zc-value">Pytest</div>
            <div>Runs on GitHub Actions</div>
        </div>
        """,
        unsafe_allow_html=True,
    )
with col3:
    st.markdown(
        """
        <div class="zc-card">
            <div class="zc-label">PIPELINE</div>
            <div class="zc-value">GitHub Actions</div>
            <div>Latest run shown below</div>
        </div>
        """,
        unsafe_allow_html=True,
    )

st.write("")
st.subheader("CI/CD Pipeline Status")
workflow = get_latest_workflow()

if "error" in workflow:
    st.warning(f"GitHub status is currently unavailable: {workflow['error']}")
else:
    if workflow["status"] == "completed":
        if workflow["conclusion"] == "success":
            st.success("Latest GitHub Actions run: Successful")
        elif workflow["conclusion"] == "failure":
            st.error("Latest GitHub Actions run: Failed")
        else:
            st.info(
                "Latest GitHub Actions run completed: "
                f"{workflow['conclusion'] or 'No conclusion'}"
            )
    else:
        st.info(f"Latest GitHub Actions run: {workflow['status'].title()}")

    st.write(f"**Workflow run:** #{workflow['run_number']}")
    st.write(f"**Branch:** {workflow['branch'] or 'Not available'}")
    st.write(f"**Commit:** `{workflow['commit'] or 'Not available'}`")
    if workflow["created_at"]:
        st.write(f"**Started:** {workflow['created_at']}")

    if workflow["html_url"]:
        st.link_button("View GitHub Actions Run", workflow["html_url"])

st.divider()
st.subheader("Deployment Information")
left, right = st.columns(2)
with left:
    st.markdown("**Hosting platform**")
    st.write("Streamlit Community Cloud")
    st.markdown("**Application framework**")
    st.write("Python + Streamlit")
with right:
    st.markdown("**Automated testing**")
    st.write("Pytest")
    st.markdown("**CI automation**")
    st.write("GitHub Actions")

st.link_button("Open Live Application", LIVE_APP_URL)
st.link_button("View GitHub Repository", GITHUB_REPOSITORY_URL)

st.divider()
st.caption("Built by ZettaCloud | Cloud FinOps & DevOps Automation")
st.caption(
    "Dashboard refreshed: "
    + datetime.now().astimezone().strftime("%d %b %Y, %I:%M:%S %p %Z")
)
