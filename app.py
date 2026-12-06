
import streamlit as st
from datetime import datetime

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

.status {
    color: #32D6C5;
    font-weight: bold;
}

a {
    color: #32D6C5 !important;
}
</style>
""", unsafe_allow_html=True)

# Header
st.markdown(
    "<h1>🚀 ZettaCloud</h1>",
    unsafe_allow_html=True
)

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
        <div class="metric-note">Healthy</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">AUTOMATED TESTS</div>
        <div class="metric-value">3 / 3</div>
        <div class="metric-note">All tests passed</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown("""
    <div class="metric-card">
        <div class="metric-label">CI/CD PIPELINE</div>
        <div class="metric-value">Successful</div>
        <div class="metric-note">Latest reported run</div>
    </div>
    """, unsafe_allow_html=True)

st.write("")

# Pipeline
st.subheader("CI/CD Pipeline")

st.markdown("""
<div class="section-card">
    <h4>GitHub Actions Workflow</h4>
    <p class="status">● Pipeline completed successfully</p>
    <p>01 &nbsp; ✓ &nbsp; Source code checkout</p>
    <p>02 &nbsp; ✓ &nbsp; Python environment setup</p>
    <p>03 &nbsp; ✓ &nbsp; Dependency installation</p>
    <p>04 &nbsp; ✓ &nbsp; Automated testing</p>
</div>
""", unsafe_allow_html=True)

# Deployment
st.subheader("Deployment Information")

st.markdown("""
<div class="section-card">
    <p><b>Project:</b> ZettaCloud DevOps CI/CD Demo</p>
    <p><b>Platform:</b> Streamlit Community Cloud</p>
    <p><b>Testing Framework:</b> Pytest</p>
    <p><b>Automation:</b> GitHub Actions</p>
</div>
""", unsafe_allow_html=True)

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

st.divider()

st.caption(
    "Built by ZettaCloud | Cloud FinOps & DevOps Automation"
)

st.caption(
    f"Dashboard generated: {datetime.now().strftime('%d-%m-%Y %H:%M:%S')}"
)
