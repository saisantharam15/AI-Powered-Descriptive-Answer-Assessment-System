# Cognitive Assessment Drift Detection System

This repository contains two related Python web applications:

- `assessment-checker/` — evaluates cognitive assessment responses and produces scoring/evaluation outputs.
- `metrics-dashboard/` — visualizes and monitors evaluation metrics through a dashboard UI.

## Project Structure

- `assessment-checker/` Flask app, scoring services, evaluation scripts, templates, and static assets.
- `metrics-dashboard/` Flask dashboard app with templates and static assets.

## Quick Start

### 1) Create and activate a virtual environment

```bash
python -m venv .venv
# Windows PowerShell
.\.venv\Scripts\Activate.ps1
```

### 2) Install dependencies

For assessment checker:

```bash
pip install -r assessment-checker/requirements.txt
```

For metrics dashboard:

```bash
pip install -r metrics-dashboard/requirements.txt
```

### 3) Run applications

Assessment checker:

```bash
python assessment-checker/app.py
```

Metrics dashboard:

```bash
python metrics-dashboard/app.py
```

## Notes

- `.gitignore` excludes virtual environments and common Python cache/build artifacts.
- Evaluation outputs and plots are currently versioned in the repository.
