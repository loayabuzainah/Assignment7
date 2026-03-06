# INFS3203 · Lab 7 — Starter App

A minimal Python/Flask web application for the Lab 7 containerisation exercise.

## What the app does

Serves a simple HTML page at `http://localhost:5000` displaying:
- Server status
- Current timestamp
- Python version
- Container hostname

It also exposes two JSON endpoints: `/health` and `/info`.

## Your task

Complete the `Dockerfile` in this directory to containerise the app.
Each instruction has a hint to guide you. Once complete:

```bash
# Build the image  (replace <your_udst_id>)
docker build -t lab7-app-<your_udst_id> .

# Run the container
docker run -d -p 5000:5000 --name lab7 lab7-app-<your_udst_id>

# Visit the app
open http://localhost:5000   # macOS
# or open a browser and go to http://localhost:5000

# Check logs
docker logs lab7

# Stop and clean up
docker stop lab7 && docker rm lab7
```

## Running locally (without Docker)

If you want to test the app before writing your Dockerfile:

```bash
pip install -r requirements.txt
python app.py
```

Then visit `http://localhost:5000`.

## Files

| File | Description |
|------|-------------|
| `app.py` | Flask application — **do not modify** |
| `requirements.txt` | Python dependencies — **do not modify** |
| `Dockerfile` | **Your task** — complete all 7 steps |
| `README.md` | This file |
