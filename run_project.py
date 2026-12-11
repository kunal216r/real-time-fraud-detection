"""
One-click launcher
==================
    python run_project.py              -> sets everything up (first time only) and opens the dashboard
    python run_project.py --no-stream  -> dashboard only, no live transactions
    python run_project.py --reset      -> rebuild the data and model from scratch

What it does, in order:
  1. Creates the database + synthetic data   (skipped if it already exists)
  2. Trains the fraud model                  (skipped if it already exists)
  3. Starts the live transaction stream in the background
  4. Starts the dashboard and opens it in your browser
Press Ctrl+C in this terminal to stop everything.
"""
import argparse
import subprocess
import sys
import threading
import time
import webbrowser
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PYTHON = sys.executable                      # the Python that is running this file (your venv)
DB_FILE = ROOT / "data" / "fraud.db"
MODEL_FILE = ROOT / "models" / "fraud_model.joblib"
DASHBOARD_URL = "http://localhost:8501"


def check_packages():
    """Stop early with a clear message if a required package is missing (the #1 beginner problem)."""
    missing = []
    for name in ["pandas", "numpy", "sklearn", "joblib", "streamlit", "plotly"]:
        try:
            __import__(name)
        except ImportError:
            missing.append(name)
    if missing:
        sys.exit(
            f"\nMissing packages: {', '.join(missing)}\n"
            "Fix: activate your virtual environment and run   pip install -r requirements.txt\n"
            f"(Python used right now: {PYTHON})"
        )


def run_step(title, module):
    """Run `python -m <module>` and stop with a clear message if it fails."""
    print(f"\n=== {title} ===", flush=True)
    result = subprocess.run([PYTHON, "-m", module], cwd=ROOT)
    if result.returncode != 0:
        sys.exit(f"\nStep failed: {title}. Read the error above (did you run 'pip install -r requirements.txt'?).")


def open_browser_later(seconds=6):
    threading.Timer(seconds, lambda: webbrowser.open(DASHBOARD_URL)).start()


def main():
    parser = argparse.ArgumentParser(description="Launch the fraud detection project")
    parser.add_argument("--no-stream", action="store_true", help="do not start the live transaction stream")
    parser.add_argument("--reset", action="store_true", help="rebuild data and model from scratch")
    args = parser.parse_args()
    check_packages()

    if args.reset or not DB_FILE.exists():
        run_step("Step 1/2: generating synthetic data", "src.generate_data")
        run_step("Step 2/2: training the fraud model", "src.train_model")
    elif not MODEL_FILE.exists():
        run_step("Training the fraud model", "src.train_model")
    else:
        print("Data and model found - skipping setup (use --reset to rebuild).")

    stream = None
    if not args.no_stream:
        print("\nStarting live transaction stream in the background ...")
        stream = subprocess.Popen([PYTHON, "-m", "src.stream_simulator"], cwd=ROOT,
                                  stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        time.sleep(2)

    print(f"\nDashboard: {DASHBOARD_URL}   (Ctrl+C to stop)\n")
    open_browser_later()
    try:
        subprocess.run([PYTHON, "-m", "streamlit", "run", "dashboard/app.py"], cwd=ROOT)
    except KeyboardInterrupt:
        pass
    finally:
        if stream:
            stream.terminate()
        print("\nStopped. Bye!")


if __name__ == "__main__":
    main()
