from fastapi import FastAPI, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
detector = __import__('4_anomaly_detector')
detect_anomalies = detector.detect_anomalies
ai_analyst = __import__('5_ai_analyst')
get_explanation = ai_analyst.get_explanation
import re
import pandas as pd
from datetime import datetime

app = FastAPI(title="SOC Assistant Pro API")

# Enable CORS so our Next.js frontend can talk to this API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

def parse_ai_response(text):
    """Pulls out structured data from LLM response"""
    result = {"attack_type": "Unknown", "severity": "Medium", "explanation": "", "action": ""}
    
    attack_match = re.search(r"Attack Type:\s*(.+)", text)
    severity_match = re.search(r"Severity:\s*(.+)", text, re.IGNORECASE)
    explanation_match = re.search(r"Explanation:\s*(.+?)(?=Recommended Action:|$)", text, re.DOTALL)
    action_match = re.search(r"Recommended Action:\s*(.+)", text, re.DOTALL)

    if attack_match: result["attack_type"] = attack_match.group(1).strip()
    if severity_match: 
        severity = severity_match.group(1).strip().lower()
        if "high" in severity or "critical" in severity: result["severity"] = "High"
        elif "medium" in severity: result["severity"] = "Medium"
        else: result["severity"] = "Low"
        
    if explanation_match: result["explanation"] = explanation_match.group(1).strip()
    if action_match: result["action"] = action_match.group(1).strip()
    
    return result

@app.get("/analyze")
async def run_analysis():
    """Runs the full pipeline: Detect -> RAG -> LLM Explainer"""
    raw_events = detect_anomalies()
    results = []

    for event in raw_events:
        # Get AI explanation for each event
        raw_ai_text = get_explanation(event)
        structured_data = parse_ai_response(raw_ai_text)
        structured_data["id"] = hash(event)
        structured_data["raw_event"] = event
        structured_data["timestamp"] = datetime.now().isoformat()
        results.append(structured_data)

    return {"status": "success", "count": len(results), "incidents": results}

@app.get("/stats")
async def get_stats():
    """Returns quick metrics for the dashboard"""
    df = pd.read_csv("data/sample_logs.csv")
    total_logs = len(df)
    unique_ips = df["ip"].nunique()
    
    # Simple alert count (re-run quick detection)
    alerts = detect_anomalies()
    
    return {
        "total_logs": total_logs,
        "unique_ips": unique_ips,
        "alert_count": len(alerts),
        "system_status": "Secure" if len(alerts) == 0 else "Under Attack"
    }

@app.get("/logs/recent")
async def get_recent_logs(limit: int = 10):
    """Returns the most recent raw logs"""
    df = pd.read_csv("data/sample_logs.csv")
    recent = df.tail(limit).to_dict(orient="records")
    return recent

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
