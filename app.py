from flask import Flask, jsonify, render_template_string

app = Flask(__name__)
VERSION = "5.0"

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>CI/CD Pipeline Demo</title>
<style>
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Segoe UI,Arial,sans-serif;color:#e8eefc;
min-height:100vh;display:flex;align-items:center;
justify-content:center;padding:24px;
background:linear-gradient(135deg,#0f2027,#203a43,#2c5364)}
.card{max-width:820px;width:100%;padding:40px;border-radius:20px;
background:rgba(255,255,255,0.08);
border:1px solid rgba(255,255,255,0.18);
box-shadow:0 20px 50px rgba(0,0,0,0.4)}
.badge{display:inline-block;padding:6px 14px;border-radius:999px;
background:#22c55e;color:#04210f;font-weight:700;font-size:13px}
h1{margin:16px 0 8px;font-size:38px}
.sub{color:#a9bcd6;margin-bottom:26px;line-height:1.6}
.me{padding:18px 20px;border-radius:14px;margin-bottom:26px;
background:rgba(0,0,0,0.25);line-height:1.7}
.me b{color:#7dd3fc}
.steps{display:flex;flex-wrap:wrap;gap:10px;align-items:center;
margin-bottom:26px}
.step{padding:10px 16px;border-radius:10px;font-size:14px;
background:rgba(125,211,252,0.15);border:1px solid #7dd3fc}
.arrow{color:#7dd3fc;font-weight:700}
.row{display:flex;flex-wrap:wrap;gap:12px;align-items:center}
.btn{padding:11px 20px;border-radius:10px;text-decoration:none;
background:#38bdf8;color:#04202e;font-weight:700}
.ver{color:#a9bcd6;font-size:14px}
footer{margin-top:28px;font-size:13px;color:#7f93b2}
</style>
</head>
<body>
<div class="card">
<span class="badge">&#9679; LIVE on AWS</span>
<h1>CI/CD Pipeline Demo</h1>
<p class="sub">This page was built, tested and deployed
automatically by a Jenkins pipeline.
Every git push goes live without touching the server.</p>
<div class="me">
Hi, I am <b>Ahsan Asif</b>, son of Prof. Asif Iqbal.<br>
From <b>Sabzazar near liyakat chowk(iqbal town, Lahore</b> &mdash; Pakistan Zindabad!<br>
University of Lahore &middot; Cloud Computing
</div>
<div class="steps">
<span class="step">GitHub</span><span class="arrow">&rarr;</span>
<span class="step">Jenkins</span><span class="arrow">&rarr;</span>
<span class="step">Lint &amp; Test</span><span class="arrow">&rarr;</span>
<span class="step">Docker</span><span class="arrow">&rarr;</span>
<span class="step">AWS Server</span>
</div>
<div class="row">
<a class="btn" href="/health">Check /health</a>
<span class="ver">Version {{ version }} - deployed by Jenkins</span>
</div>
<footer>Built with Flask &middot; Docker &middot; Jenkins</footer>
</div>
</body>
</html>
"""


@app.route("/")
def home():
    return render_template_string(PAGE, version=VERSION)


@app.route("/health")
def health():
    return jsonify(status="ok", version=VERSION)


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
