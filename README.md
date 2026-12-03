# Gemini Automation Risk Analyzer

A beginner-friendly hackathon project using Google's Gemini API to analyze automation feasibility for:
- Medium-criticality e-commerce tasks
- High-criticality medical tasks
- AI vs quantum computing across low/medium/high criticality

## Important
This is an educational decision-support demo. It does not make medical decisions, diagnose, recommend treatment, or execute transactions. Medical outputs must be reviewed by qualified professionals. Quantum computing is not a drop-in replacement for AI; current quantum systems are specialized and often experimental.

## Setup (Windows / VS Code)

### 1. Install
- Python 3.12 (recommended for compatibility): https://www.python.org/downloads/
- Git: https://git-scm.com/download/win
- VS Code: https://code.visualstudio.com/

During Python installation, check **Add Python to PATH**.

### 2. Open the project
Unzip the project, open VS Code, then choose **File → Open Folder** and select `gemini_automation_hackathon`.

### 3. Create and activate the virtual environment
Open **Terminal → New Terminal** in VS Code and run:

```powershell
py -3.12 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If activation is blocked in PowerShell, run:
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

If `py -3.12` is not found, install Python 3.12 and reopen VS Code.

### 4. Get Gemini API key
Open Google AI Studio: https://aistudio.google.com/app/apikey
Create/copy an API key.

In VS Code Explorer:
1. Right-click `.env.example` → Copy.
2. Paste in the same folder and rename the copy to `.env`.
3. Open `.env` and replace `your_api_key_here` with your key.

Do not share the key or upload `.env` to GitHub. `.gitignore` is configured to exclude it.

### 5. Run
```powershell
streamlit run app.py
```
If the command is not recognized:
```powershell
python -m streamlit run app.py
```
Open the Local URL printed in the terminal (usually `http://localhost:8501`).

## GitHub upload

1. Sign in to GitHub and create a new repository. Do not initialize it with a README.
2. In the VS Code terminal, run these commands from this project folder:

```powershell
git init
git add .
git commit -m "Create Gemini automation risk analyzer"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
git push -u origin main
```

Replace the remote URL with your own repository URL. Check your repository page after pushing.

## Suggested hackathon demo
1. E-commerce: "Classify customer support messages and draft replies. Flag refund requests for staff approval."
2. Medical: "Automate appointment reminders and summarize non-identifying administrative messages for staff review."
3. Quantum comparison: select the comparison mode and ask about low-, medium-, and high-criticality tasks.

## Improve before submitting
- Add your team name and problem statement.
- Add a simple architecture diagram.
- Test with at least three example prompts.
- Add screenshots of your running app.
- Explain risks and limitations in your presentation.
- Never paste real patient information or confidential customer data into the demo.
