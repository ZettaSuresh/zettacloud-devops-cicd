# ZettaCloud DevOps CI/CD Demo

A portfolio demonstration of a Python Streamlit application with automated tests and a GitHub Actions CI/CD workflow.

## Live links

- Live application: https://zettacloud-devops-demo.streamlit.app/
- GitHub repository: https://github.com/ZettaSuresh/zettacloud-devops-cicd

## What this project demonstrates

- Python application development with Streamlit
- Source control with GitHub
- Automated tests with Pytest
- Continuous Integration with GitHub Actions
- A live application availability check after successful tests
- Reading the latest public GitHub Actions run in the dashboard

## Project structure

```text
zettacloud-devops-cicd/
├── .github/
│   └── workflows/
│       └── ci-cd.yml
├── app.py
├── test_app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Run locally on Windows

1. Install Python.
2. Open Command Prompt in this folder.
3. Install the dependencies:

   ```bash
   py -m pip install -r requirements.txt
   ```

4. Run the tests:

   ```bash
   py -m pytest -v
   ```

5. Start the dashboard:

   ```bash
   py -m streamlit run app.py
   ```

## CI/CD workflow

On pushes and pull requests targeting `main`, GitHub Actions installs the dependencies and runs Pytest.

After a successful push to `main`, a second job checks that the public Streamlit application responds with HTTP 200. It retries while the hosted application is starting.

Streamlit Community Cloud is connected to the GitHub repository and handles the app deployment when the repository is updated. The GitHub Actions availability job verifies reachability; it does not itself deploy the app.

## Important note

The dashboard reads the latest workflow run from the public GitHub Actions API. The live-app check is an availability check, not a full end-to-end test of every dashboard feature.
