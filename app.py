"""GET /jobs?city=Pune&q=analyst[&fresher_only=false] -> JSON, newest first. Run: python app.py"""
import os
from flask import Flask, jsonify, request
from jobfeed.feed import load, search

app = Flask(__name__)
JOBS = load(os.path.join(os.path.dirname(__file__), "data", "jobs.json"))
from flask import Flask, jsonify, redirect, request

@app.get("/")
def index():
    return redirect("/jobs")
@app.get("/jobs")
def jobs():
    fresher = request.args.get("fresher_only", "true").lower() not in ("false", "0", "no")
    res = search(JOBS, city=request.args.get("city"), role_contains=request.args.get("q"), fresher_only=fresher)
    return jsonify(res)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
