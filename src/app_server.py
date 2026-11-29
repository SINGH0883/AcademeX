"""
Interactive Web Application Server for L&T EduTech Project-1
Predictive Analytics for Student Performance in Exams
Uses Python's built-in http.server (Zero external dependencies).
"""

import os
import sys
import json
from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse

# Ensure module path
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from src.deployment import StudentPerformancePredictor

HTML_TEMPLATE = r"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>AcademeX | Student Exam Performance Predictor</title>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap" rel="stylesheet">
    <style>
        :root {
            --primary: #1A365D;
            --primary-light: #2B6CB0;
            --accent: #D69E2E;
            --success: #28a745;
            --danger: #e53e3e;
            --warning: #dd6b20;
            --bg: #F7FAFC;
            --card: #FFFFFF;
            --text: #2D3748;
            --text-muted: #718096;
            --border: #E2E8F0;
        }
        * { box-sizing: border-box; margin: 0; padding: 0; font-family: 'Inter', sans-serif; }
        body { background: var(--bg); color: var(--text); padding: 20px; line-height: 1.5; }
        .container { max-width: 1100px; margin: 0 auto; }
        header { background: var(--primary); color: white; padding: 24px 30px; border-radius: 12px; margin-bottom: 24px; box-shadow: 0 4px 6px -1px rgba(0,0,0,0.1); }
        header h1 { font-size: 22px; font-weight: 700; margin-bottom: 6px; letter-spacing: -0.5px; }
        header p { font-size: 13px; color: #E2E8F0; }
        .grid { display: grid; grid-template-columns: 1.1fr 1.2fr; gap: 24px; }
        @media (max-width: 850px) { .grid { grid-template-columns: 1fr; } }
        .card { background: var(--card); border-radius: 12px; padding: 24px; box-shadow: 0 1px 3px rgba(0,0,0,0.08); border: 1px solid var(--border); }
        .card-title { font-size: 16px; font-weight: 600; color: var(--primary); margin-bottom: 16px; padding-bottom: 8px; border-bottom: 2px solid var(--border); display: flex; justify-content: space-between; align-items: center; }
        .form-group { margin-bottom: 14px; }
        label { display: block; font-size: 12px; font-weight: 600; margin-bottom: 5px; color: #4A5568; }
        .range-wrap { display: flex; align-items: center; gap: 12px; }
        input[type="range"] { flex: 1; accent-color: var(--primary-light); cursor: pointer; }
        .val-badge { background: #EDF2F7; padding: 3px 8px; border-radius: 6px; font-weight: 600; font-size: 12px; min-width: 40px; text-align: center; }
        select, input[type="number"] { width: 100%; padding: 8px 10px; border-radius: 6px; border: 1px solid var(--border); font-size: 13px; outline: none; }
        select:focus, input:focus { border-color: var(--primary-light); }
        .btn-predict { background: var(--primary-light); color: white; border: none; padding: 12px 20px; font-size: 14px; font-weight: 600; border-radius: 8px; width: 100%; cursor: pointer; transition: 0.2s; margin-top: 10px; }
        .btn-predict:hover { background: var(--primary); }
        
        /* Results Styles */
        .score-hero { text-align: center; padding: 20px; background: #EDF2F7; border-radius: 10px; margin-bottom: 18px; border: 1px solid var(--border); }
        .score-val { font-size: 42px; font-weight: 700; color: var(--primary); line-height: 1; margin-bottom: 4px; }
        .score-sub { font-size: 13px; color: var(--text-muted); font-weight: 500; }
        .pill-row { display: flex; gap: 10px; margin-bottom: 18px; }
        .pill { flex: 1; padding: 10px; border-radius: 8px; text-align: center; font-weight: 600; font-size: 12px; }
        .pill-pass { background: #DEF7EC; color: #03543F; }
        .pill-fail { background: #FDE8E8; color: #9B1C1C; }
        .pill-tier { background: #E1EFFE; color: #1E429F; }
        .ci-box { background: #FFFBEB; border-left: 4px solid var(--accent); padding: 10px 14px; border-radius: 4px; font-size: 12px; color: #744210; margin-bottom: 18px; }
        .recs-list { list-style: none; }
        .recs-list li { position: relative; padding-left: 20px; margin-bottom: 8px; font-size: 13px; color: #4A5568; }
        .recs-list li::before { content: "•"; position: absolute; left: 6px; color: var(--primary-light); font-weight: bold; font-size: 16px; }
        footer { margin-top: 24px; text-align: center; font-size: 12px; color: var(--text-muted); }
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>L&T EduTech: Student Academic Performance Predictor</h1>
            <p>Econometric Machine Learning Engine &bull; Regularized Lasso (L1) Regression &bull; Portuguese Secondary Curriculum</p>
        </header>

        <div class="grid">
            <!-- Input Form -->
            <div class="card">
                <div class="card-title">
                    <span>Student Academic Parameters</span>
                    <span style="font-size: 11px; color: var(--text-muted); font-weight: normal;">Live Input</span>
                </div>

                <div class="form-group">
                    <label>Period 1 Grade (G1: 0 - 20)</label>
                    <div class="range-wrap">
                        <input type="range" id="g1" min="0" max="20" value="12" step="0.5" oninput="updateVal('g1')">
                        <span class="val-badge" id="g1_val">12.0</span>
                    </div>
                </div>

                <div class="form-group">
                    <label>Period 2 Grade (G2: 0 - 20) [Dominant Regressor]</label>
                    <div class="range-wrap">
                        <input type="range" id="g2" min="0" max="20" value="13" step="0.5" oninput="updateVal('g2')">
                        <span class="val-badge" id="g2_val">13.0</span>
                    </div>
                </div>

                <div class="form-group">
                    <label>Weekly Study Time (studytime)</label>
                    <select id="studytime">
                        <option value="1">Level 1 (&lt; 2 hours / week)</option>
                        <option value="2" selected>Level 2 (2 to 5 hours / week)</option>
                        <option value="3">Level 3 (5 to 10 hours / week)</option>
                        <option value="4">Level 4 (&gt; 10 hours / week)</option>
                    </select>
                </div>

                <div class="form-group">
                    <label>Class Absences (0 - 50 days)</label>
                    <div class="range-wrap">
                        <input type="range" id="absences" min="0" max="40" value="3" oninput="updateVal('absences')">
                        <span class="val-badge" id="absences_val">3</span>
                    </div>
                </div>

                <div class="form-group">
                    <label>Past Class Failures (failures)</label>
                    <select id="failures">
                        <option value="0" selected>0 previous class failures</option>
                        <option value="1">1 previous failure</option>
                        <option value="2">2 previous failures</option>
                        <option value="3">3 previous failures</option>
                    </select>
                </div>

                <div class="form-group">
                    <label>Aspirations for Higher Education (higher)</label>
                    <select id="higher">
                        <option value="1" selected>Yes, plans to pursue Higher Education</option>
                        <option value="0">No plans for Higher Education</option>
                    </select>
                </div>

                <div class="form-group">
                    <label>Institutional Academic Support (schoolsup)</label>
                    <select id="schoolsup">
                        <option value="0" selected>No extra school support</option>
                        <option value="1">Yes, receiving extra school support</option>
                    </select>
                </div>

                <button class="btn-predict" onclick="triggerPredict()">Predict Performance</button>
            </div>

            <!-- Output Dashboard -->
            <div class="card">
                <div class="card-title">
                    <span>Performance Forecast & Risk Advisory</span>
                    <span style="font-size: 11px; color: var(--success); font-weight: bold;" id="live_status">● Model Active</span>
                </div>

                <div id="results_container">
                    <div class="score-hero">
                        <div class="score-val" id="res_score">--</div>
                        <div class="score-sub" id="res_pct">Predicted Terminal Exam Score (G3)</div>
                    </div>

                    <div class="pill-row">
                        <div class="pill pill-pass" id="res_status_pill">Status: --</div>
                        <div class="pill pill-tier" id="res_tier_pill">Tier: --</div>
                    </div>

                    <div class="ci-box" id="res_ci_box">
                        <strong>95% Empirical Prediction Interval:</strong><br>
                        <span id="res_ci_text">Calculating confidence bounds...</span>
                    </div>

                    <div style="margin-top: 14px;">
                        <h4 style="font-size: 13px; font-weight: 600; margin-bottom: 8px; color: var(--primary);">Personalized Pedagogical Advisories:</h4>
                        <ul class="recs-list" id="res_recs">
                            <li>Adjust inputs and click Predict to generate guidance.</li>
                        </ul>
                    </div>
                </div>
            </div>
        </div>

        <footer>
            L&T EduTech Project-1 &bull; AcademeX Machine Learning System &bull; <a href="Student_Performance_Report.pdf" target="_blank" style="color: var(--primary-light); text-decoration: underline;">Download Formal PDF Report</a>
        </footer>
    </div>

    <script>
        function updateVal(id) {
            document.getElementById(id + '_val').innerText = document.getElementById(id).value;
            triggerPredict();
        }

        async function triggerPredict() {
            const payload = {
                G1: parseFloat(document.getElementById('g1').value),
                G2: parseFloat(document.getElementById('g2').value),
                studytime: parseInt(document.getElementById('studytime').value),
                absences: parseInt(document.getElementById('absences').value),
                failures: parseInt(document.getElementById('failures').value),
                higher: parseInt(document.getElementById('higher').value),
                schoolsup: parseInt(document.getElementById('schoolsup').value)
            };

            try {
                const res = await fetch('/api/predict', {
                    method: 'POST',
                    headers: { 'Content-Type': 'application/json' },
                    body: JSON.stringify(payload)
                });
                const data = await res.json();

                // Update UI
                document.getElementById('res_score').innerText = data.predicted_grade.toFixed(2) + ' / 20';
                document.getElementById('res_pct').innerText = 'Predicted Score Percentage: ' + data.percentage.toFixed(1) + '%';
                
                const statusPill = document.getElementById('res_status_pill');
                if (data.status === 'PASS') {
                    statusPill.className = 'pill pill-pass';
                    statusPill.innerText = 'Pass Status: PASS (≥10/20)';
                } else {
                    statusPill.className = 'pill pill-fail';
                    statusPill.innerText = 'Pass Status: AT-RISK (<10/20)';
                }

                document.getElementById('res_tier_pill').innerText = 'Tier: ' + data.academic_tier;
                document.getElementById('res_ci_text').innerText = '[' + data.ci_lower_95.toFixed(2) + ' to ' + data.ci_upper_95.toFixed(2) + '] on 0-20 scale (RMSE = ±2.03)';

                const recsUl = document.getElementById('res_recs');
                recsUl.innerHTML = '';
                data.recommendations.forEach(r => {
                    const li = document.createElement('li');
                    li.innerText = r;
                    recsUl.appendChild(li);
                });
            } catch (err) {
                console.error("Prediction error:", err);
            }
        }

        // Run once on load
        window.onload = triggerPredict;
    </script>
</body>
</html>
"""

class RequestHandler(BaseHTTPRequestHandler):
    predictor = None

    def do_GET(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path in ['/', '/index.html']:
            self.send_response(200)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(HTML_TEMPLATE.encode('utf-8'))
        elif parsed.path == '/Student_Performance_Report.pdf':
            pdf_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'Student_Performance_Report.pdf'))
            if os.path.exists(pdf_path):
                self.send_response(200)
                self.send_header('Content-Type', 'application/pdf')
                self.send_header('Content-Length', str(os.path.getsize(pdf_path)))
                self.end_headers()
                with open(pdf_path, 'rb') as f:
                    self.wfile.write(f.read())
            else:
                self.send_error(404, "PDF not found")
        else:
            self.send_error(404, "Page Not Found")

    def do_POST(self):
        parsed = urllib.parse.urlparse(self.path)
        if parsed.path == '/api/predict':
            content_length = int(self.headers.get('Content-Length', 0))
            body = self.rfile.read(content_length)
            try:
                data = json.loads(body.decode('utf-8'))
                if RequestHandler.predictor is None:
                    RequestHandler.predictor = StudentPerformancePredictor()
                result = RequestHandler.predictor.predict(data)
                
                self.send_response(200)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps(result).encode('utf-8'))
            except Exception as e:
                self.send_response(500)
                self.send_header('Content-Type', 'application/json')
                self.end_headers()
                self.wfile.write(json.dumps({'error': str(e)}).encode('utf-8'))
        else:
            self.send_error(404)

def run_server(port=8501):
    RequestHandler.predictor = StudentPerformancePredictor()
    server_address = ('', port)
    httpd = HTTPServer(server_address, RequestHandler)
    print(f"\n=======================================================")
    print(f" AcademeX Web Application Server Live at:")
    print(f" http://localhost:{port}")
    print(f"=======================================================\n")
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        print("\nShutting down web server...")
        httpd.server_close()

if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8501
    run_server(port)
