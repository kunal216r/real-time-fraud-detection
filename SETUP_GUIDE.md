# Setup Guide (beginner friendly)

Follow the steps in order. Total time: about 10 minutes.
Commands in `grey boxes` are typed into the **VS Code terminal** (Terminal > New Terminal).

---

## Part 1 - Install the tools (one time only)

1. **Python 3.10 or newer** - download from https://www.python.org/downloads/
   - On Windows, tick **"Add Python to PATH"** on the first installer screen.
   - Check it worked: `python --version`
2. **VS Code** - https://code.visualstudio.com
   - Install the **Python** extension (Extensions icon on the left, search "Python").
3. **Git** (only needed for GitHub, Part 5) - https://git-scm.com

## Part 2 - Open the project

1. Unzip `fraud-detection-project.zip`.
2. In VS Code choose **File > Open Folder** and select the `fraud-detection-project` folder.
3. Open a terminal: **Terminal > New Terminal**. The path shown should end with `fraud-detection-project`.

## Part 3 - Install packages and run

**Windows (PowerShell):**
```
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python run_project.py
```

**Mac / Linux:**
```
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python run_project.py
```

What happens:
- `python -m venv .venv` creates a private box for this project's packages.
- After `activate`, your prompt starts with `(.venv)`. If it does not, activation did not work (see Troubleshooting).
- `pip install ...` downloads pandas, scikit-learn, streamlit and plotly.
- `python run_project.py` starts the live transaction stream and opens the dashboard at
  **http://localhost:8501**. Leave the terminal open. Press **Ctrl+C** to stop.

The zip already contains generated data and a trained model, so the dashboard appears immediately.

## Part 4 - Using the dashboard

- **Sidebar:** filter by Region, Channel and Time window. Turn "Live auto-refresh" on to watch new transactions arrive.
- **KPI cards:** reversal ratio, users with more than 5 recharges per hour, cross-channel switches, midnight recharges, fraud prevented, blocked, detection rate, under review.
- **Charts:** reversal trend, regional map, detection timeline, risk tiers, hour-by-day heatmap, fraud by pattern, model health.
- **Tables:** unusual users, alert log, recent blocks, and a **Transaction Explorer** where you can search a user (for example `U00123`).

### Running the steps one by one (to understand each part)
```
python -m src.generate_data      # 1. creates the database + 95k synthetic transactions
python -m src.train_model        # 2. trains the model and scores history
python -m src.stream_simulator   # 3. live stream (keep running in its own terminal)
streamlit run dashboard/app.py   # 4. dashboard (in another terminal)
python -m src.eda_report         # 5. writes reports/insights.md
```
In VS Code you can also press **F5** and choose any of these from the list.

### Rebuild everything from scratch
```
python run_project.py --reset
```

## Part 5 - Put it on GitHub

1. Create an empty repository on github.com (do NOT tick README / .gitignore / license).
2. In the VS Code terminal:
```
git init
git add .
git commit -m "Initial commit: real-time fraud detection project"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/real-time-fraud-detection.git
git push -u origin main
```
3. If Git says "Authentication failed", GitHub no longer accepts your password. Sign in through the browser window
   that opens, or use a Personal Access Token as the password (GitHub > Settings > Developer settings > Tokens).
4. **Screenshots:** four dashboard screenshots are already in the `docs/` folder and shown in `README.md`,
   so your GitHub page looks complete right after the push. To replace one, save a new image with the same file name.
5. Every later change: `git add .` then `git commit -m "what you changed"` then `git push`.

Note: `data/fraud.db` and the trained model are generated files. They are included in the zip so the project runs
instantly, and `python run_project.py --reset` can rebuild them any time.

---

## Troubleshooting

| Problem | Fix |
|---|---|
| `No module named streamlit` (or pandas ...) | Packages are missing in the Python you are using. Activate `.venv` and run `pip install -r requirements.txt`. |
| `python` is not recognized | Reinstall Python and tick "Add Python to PATH". Try `py` instead of `python` on Windows. |
| `.venv\Scripts\activate` is blocked ("running scripts is disabled") | Run `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` once, then try again. Or use the Command Prompt terminal. |
| Prompt does not show `(.venv)` | Press Ctrl+Shift+P > "Python: Select Interpreter" > choose the `.venv` one > open a new terminal. |
| Port 8501 already in use | Close the old dashboard (Ctrl+C in its terminal) or run `streamlit run dashboard/app.py --server.port 8502`. |
| `database is locked` | Close other programs using `data/fraud.db`, then run again. |
| Dashboard shows "Run train_model first" | Run `python -m src.train_model` (or `python run_project.py --reset`). |
| Strange symbols like `â†’` when printing the README in PowerShell | Only a display issue of the terminal. The file is fine in VS Code and on GitHub. |
| Charts empty after changing filters | Pick a longer time window; a 24-hour window may have few rows for one region. |
