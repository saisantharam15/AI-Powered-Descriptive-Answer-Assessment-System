# Assessment Checker - Multi-System Setup Guide

## Windows Setup

### Option 1: Using PowerShell (Recommended)
```powershell
# Navigate to project directory
cd c:\Users\YourUsername\OneDrive\Desktop\cod\assessment-checker

# Create virtual environment
python -m venv venv

# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Run application
python app.py
```

### Option 2: Using Command Prompt
```cmd
cd c:\Users\YourUsername\OneDrive\Desktop\cod\assessment-checker
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

### Option 3: Using Anaconda
```powershell
# Create conda environment
conda create -n assessment python=3.9

# Activate environment
conda activate assessment

# Install pip dependencies
pip install -r requirements.txt

# Run app
python app.py
```

---

## macOS Setup

### Option 1: Using Homebrew
```bash
# Install Python (if not already installed)
brew install python@3.9

# Navigate to project
cd ~/Desktop/cod/assessment-checker

# Create virtual environment
python3.9 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
python app.py
```

### Option 2: Using Anaconda
```bash
# Create conda environment
conda create -n assessment python=3.9

# Activate environment
conda activate assessment

# Install dependencies
pip install -r requirements.txt

# Run app
python app.py
```

### Troubleshooting (macOS)
If you encounter `ModuleNotFoundError`, ensure you're using Python 3.8+:
```bash
python3 --version
python3 -m venv venv
source venv/bin/activate
```

---

## Linux Setup (Ubuntu/Debian)

### Option 1: Using apt
```bash
# Update package manager
sudo apt-get update

# Install Python and pip
sudo apt-get install python3.9 python3.9-venv python3-pip

# Navigate to project
cd ~/Desktop/cod/assessment-checker

# Create virtual environment
python3.9 -m venv venv

# Activate virtual environment
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run application
python3 app.py
```

### Option 2: Using Anaconda
```bash
# Download Anaconda (if not installed)
wget https://repo.anaconda.com/archive/Anaconda3-latest-Linux-x86_64.sh
bash Anaconda3-latest-Linux-x86_64.sh

# Create environment
conda create -n assessment python=3.9

# Activate environment
conda activate assessment

# Install dependencies
pip install -r requirements.txt

# Run app
python app.py
```

### Troubleshooting (Linux)
```bash
# If permission denied
chmod +x venv/bin/activate

# If port 5000 in use
sudo netstat -tulpn | grep 5000
sudo kill -9 <PID>
```

---

## Linux Setup (CentOS/RHEL)

```bash
# Install Python
sudo yum install python39 python39-devel

# Navigate to project
cd ~/Desktop/cod/assessment-checker

# Create virtual environment
python3.9 -m venv venv

# Activate
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run
python app.py
```

---

## Docker Setup (Any OS)

Create `Dockerfile`:
```dockerfile
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 5000

CMD ["python", "app.py"]
```

Create `docker-compose.yml`:
```yaml
version: '3.8'
services:
  assessment:
    build: .
    ports:
      - "5000:5000"
    environment:
      - FLASK_ENV=development
    volumes:
      - .:/app
```

**Run with Docker:**
```bash
docker-compose up
```

---

## Cloud Deployment

### Heroku Deployment

1. Install Heroku CLI
2. Create `Procfile`:
```
web: python app.py
```

3. Deploy:
```bash
heroku login
heroku create your-app-name
git push heroku main
heroku open
```

### AWS EC2 Deployment

```bash
# Connect to EC2 instance
ssh -i your-key.pem ec2-user@your-instance-ip

# Install dependencies
sudo yum update -y
sudo yum install python39 -y

# Clone/transfer project
git clone your-repo-url
cd assessment-checker

# Setup venv
python3.9 -m venv venv
source venv/bin/activate
pip install -r requirements.txt

# Run in background
nohup python app.py > app.log 2>&1 &
```

### Google Cloud Run

1. Create `requirements.txt` (already have)
2. Create `main.py` wrapper:
```python
import os
from app import app

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=False)
```

3. Deploy:
```bash
gcloud run deploy assessment-checker \
  --source . \
  --platform managed \
  --region us-central1
```

---

## Development vs Production

### Development Mode (Default)
```bash
python app.py
```
- Debug mode enabled
- Auto-reload on file changes
- Detailed error messages

### Production Mode
```bash
# Using Gunicorn (recommended)
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 app:app
```

Or using uWSGI:
```bash
pip install uwsgi
uwsgi --http :5000 --wsgi-file app.py --callable app --processes 4
```

---

## Environment Variables

Create `.env` file:
```
FLASK_ENV=development
FLASK_DEBUG=True
MODEL_NAME=sentence-transformers/all-MiniLM-L6-v2
MAX_MARKS=10
FULL_TH=0.7
PARTIAL_TH=0.4
```

Load in `app.py`:
```python
from dotenv import load_dotenv
import os

load_dotenv()
MODEL_NAME = os.getenv("MODEL_NAME", "sentence-transformers/all-MiniLM-L6-v2")
```

---

## Performance Optimization

### 1. Use Production Grade Server
```bash
pip install gunicorn
gunicorn -w 4 -b 0.0.0.0:5000 --timeout 120 app:app
```

### 2. Enable Caching
```python
from flask_caching import Cache

cache = Cache(app, config={'CACHE_TYPE': 'simple'})

@app.route('/grade', methods=['POST'])
@cache.cached(timeout=300)
def grade():
    # Grading logic
    pass
```

### 3. Use Lightweight Model
Edit `services/embedder.py`:
```python
def get_embedder(model_name: str = "sentence-transformers/all-MiniLM-L6-v2"):
    # Smaller model: faster but less accurate
    # sentence-transformers/paraphrase-MiniLM-L6-v2  (lighter)
    # sentence-transformers/all-mpnet-base-v2        (heavier, more accurate)
```

### 4. Batch Processing
```python
from concurrent.futures import ThreadPoolExecutor

def batch_grade(submissions):
    with ThreadPoolExecutor(max_workers=4) as executor:
        results = list(executor.map(grade_single, submissions))
    return results
```

---

## Troubleshooting by OS

### Windows Issues
**Issue**: `ModuleNotFoundError: No module named 'flask'`
```powershell
# Make sure venv is activated
.\venv\Scripts\Activate.ps1
# Then reinstall
pip install -r requirements.txt
```

**Issue**: Port 5000 already in use
```powershell
netstat -ano | findstr :5000
taskkill /PID <PID> /F
```

### macOS Issues
**Issue**: `command not found: python`
```bash
# Use python3 instead
python3 -m venv venv
source venv/bin/activate
python3 app.py
```

**Issue**: Package installation fails
```bash
# Update pip first
python3 -m pip install --upgrade pip
pip install -r requirements.txt
```

### Linux Issues
**Issue**: Permission denied
```bash
chmod +x venv/bin/activate
source venv/bin/activate
```

**Issue**: Missing build tools
```bash
# Ubuntu/Debian
sudo apt-get install build-essential python3-dev

# CentOS/RHEL
sudo yum groupinstall "Development Tools"
sudo yum install python39-devel
```

---

## System Requirements

| Component | Minimum | Recommended |
|-----------|---------|-------------|
| Python | 3.8 | 3.9+ |
| RAM | 1GB | 2GB+ |
| Disk Space | 500MB | 2GB+ |
| Internet | Required (first run) | For model download |
| OS | Any (Windows/Mac/Linux) | 64-bit |

---

## Verification

After setup, test installation:
```bash
# Activate venv
# Windows: .\venv\Scripts\Activate.ps1
# Mac/Linux: source venv/bin/activate

# Test imports
python -c "from flask import Flask; from sentence_transformers import SentenceTransformer; print('✅ All imports successful!')"

# Start app
python app.py

# In another terminal, test endpoint
curl http://127.0.0.1:5000
```

You should see HTML response indicating the app is running.

