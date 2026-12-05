
import streamlit as st

st.set_page_config(
    page_title="ZettaCloud DevOps Demo",
    page_icon="🚀"
)

st.title("🚀 ZettaCloud DevOps CI/CD Demo")

st.subheader("Welcome to our sample application!")

st.write(
    "This application demonstrates automated "
    "testing and deployment using GitHub Actions."
)

st.success("Application is running successfully!")

st.write("Built by ZettaCloud")
