from flask import Flask, render_template_string
import datetime
import platform

app = Flask(__name__)

HTML_PAGE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>INFS3203 - Lab 7 App</title>
    <style>
        body { font-family: Arial, sans-serif; max-width: 700px; margin: 60px auto; padding: 0 20px; color: #1f2937; }
        h1   { color: #1a5494; border-bottom: 2px solid #2e86c1; padding-bottom: 10px; }
        .card { background: #eff6ff; border-left: 4px solid #2e86c1; padding: 16px 20px; border-radius: 4px; margin: 20px 0; }
        .label { font-weight: bold; color: #1a5494; }
        .tag   { display: inline-block; background: #1a5494; color: white; padding: 2px 10px;
                 border-radius: 12px; font-size: 0.85em; margin-left: 8px; }
    </style>
</head>
<body>
    <h1>INFS3203 · Lab 7 – Flask App <span class="tag">Running in Docker</span></h1>
    <div class="card">
        <p><span class="label">Status:</span> ✅ Container is up and running!</p>
        <p><span class="label">Server time:</span> {{ time }}</p>
        <p><span class="label">Python version:</span> {{ python }}</p>
        <p><span class="label">Hostname:</span> {{ host }}</p>
    </div>
    <p>If you can see this page, your Dockerfile is correct and the container is working.</p>
    <h2>Available Routes</h2>
    <ul>
        <li><a href="/">/</a> — This page</li>
        <li><a href="/health">/health</a> — Health check (JSON)</li>
        <li><a href="/info">/info</a> — Container info (JSON)</li>
    </ul>
</body>
</html>
"""

@app.route("/")
def index():
    return render_template_string(
        HTML_PAGE,
        time=datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        python=platform.python_version(),
        host=platform.node()
    )

@app.route("/health")
def health():
    return {"status": "ok", "timestamp": str(datetime.datetime.now())}

@app.route("/info")
def info():
    return {
        "app": "INFS3203 Lab 7",
        "python": platform.python_version(),
        "hostname": platform.node(),
        "platform": platform.system()
    }

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
