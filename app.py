"""India-focused fake job & scam message detector.

A compact FastAPI demo that classifies job messages as Low / Medium / High
scam risk using a TF-IDF + Logistic Regression pipeline trained on a small
bundled sample dataset, and serves a single-page UI at "/".

Run:
    uvicorn app:app --reload
"""

from __future__ import annotations

import re
from typing import Dict, List

import pandas as pd
from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline

app = FastAPI(
    title="Fake Job Scam Detector",
    description="India-focused, explainable scam-risk scoring for job messages.",
)

# ================================
# SAMPLE DATA (TRAINING)
# ================================
data = [
    ("Pay registration fee via UPI for job confirmation", 1),
    ("Urgent hiring, limited seats, send payment screenshot", 1),
    ("Earn money from home, small joining fee required", 1),
    ("Interview scheduled tomorrow at 10 AM", 0),
    ("No payment required for job application", 0),
    ("Your resume has been shortlisted", 0),
]

df = pd.DataFrame(data, columns=["text", "label"])

def clean(text: str) -> str:
    """Lowercase the text and strip URLs before featurization."""
    text = text.lower()
    text = re.sub(r"http\S+", "", text)
    return text.strip()

df["text"] = df["text"].apply(clean)

# ================================
# MODEL
# ================================
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("clf", LogisticRegression())
])

model.fit(df["text"], df["label"])

# ================================
# INPUT SCHEMA
# ================================
class Input(BaseModel):
    message: str

def risk_label(probability: float) -> str:
    """Map a scam probability to a human-readable risk band."""
    if probability > 0.75:
        return "High"
    if probability > 0.4:
        return "Medium"
    return "Low"

# ================================
# API
# ================================
@app.post("/predict")
def predict(payload: Input) -> Dict[str, object]:
    """Score a job message and return risk level, probability and reasons."""
    if not payload.message.strip():
        raise HTTPException(status_code=400, detail="Message must not be empty.")

    text = clean(payload.message)
    prob = model.predict_proba([text])[0][1]

    reasons: List[str] = []
    if "upi" in text or "fee" in text:
        reasons.append("Mentions payment or UPI")
    if "urgent" in text:
        reasons.append("Uses urgency")
    if "telegram" in text or "whatsapp" in text:
        reasons.append("Suspicious platform shift")

    return {
        "risk_level": risk_label(prob),
        "scam_probability": round(float(prob), 2),
        "reasons": reasons,
    }

# ================================
# FRONTEND (HTML + CSS + JS)
# ================================
@app.get("/", response_class=HTMLResponse)
def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>Scam Detector</title>
        <style>
            body {
                font-family: Arial;
                background: linear-gradient(135deg, #0f172a, #1e293b);
                color: white;
                text-align: center;
            }
            .container {
                width: 500px;
                margin: 80px auto;
            }
            textarea {
                width: 100%;
                height: 120px;
                padding: 10px;
                border-radius: 8px;
                margin-top: 20px;
            }
            button {
                margin-top: 15px;
                padding: 10px 20px;
                background: #22c55e;
                border: none;
                border-radius: 6px;
                color: white;
                cursor: pointer;
            }
            #result {
                margin-top: 20px;
                padding: 15px;
                background: #1e293b;
                border-radius: 10px;
            }
            .high { color: red; }
            .medium { color: orange; }
            .low { color: green; }
        </style>
    </head>

    <body>
        <div class="container">
            <h1>🛡️ Scam Detector</h1>
            <p>Detect fake job messages instantly</p>

            <textarea id="message" placeholder="Paste job message here..."></textarea>

            <br>
            <button onclick="checkScam()">Analyze</button>

            <div id="result"></div>
        </div>

        <script>
            async function checkScam() {
                const message = document.getElementById("message").value;
                const resultEl = document.getElementById("result");

                if (!message.trim()) {
                    resultEl.innerHTML = "<p>Please paste a job message first.</p>";
                    return;
                }

                try {
                    const res = await fetch("/predict", {
                        method: "POST",
                        headers: {"Content-Type": "application/json"},
                        body: JSON.stringify({ message })
                    });

                    if (!res.ok) {
                        const err = await res.json().catch(() => ({}));
                        resultEl.innerHTML = `<p>Error: ${err.detail || res.status}</p>`;
                        return;
                    }

                    const data = await res.json();

                    resultEl.innerHTML = `
                        <h2>Result</h2>
                        <p class="${data.risk_level.toLowerCase()}">
                            Risk: ${data.risk_level}
                        </p>
                        <p>Probability: ${data.scam_probability}</p>
                        <h3>Reasons:</h3>
                        <ul>
                            ${data.reasons.map(r => `<li>${r}</li>`).join("")}
                        </ul>
                    `;
                } catch (e) {
                    resultEl.innerHTML = "<p>Could not reach the server. Is uvicorn running?</p>";
                }
            }
        </script>
    </body>
    </html>
    """

# ================================
# RUN
# ================================
if __name__ == "__main__":
    import uvicorn

    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)
