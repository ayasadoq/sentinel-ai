from flask import Flask, render_template, request, jsonify
from scanner.header_checker import check_headers
from scanner.code_scanner import scan_code
from ollama_client.reporter import generate_report

app = Flask(__name__)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/scan", methods=["POST"])
def scan():
    data = request.get_json()
    scan_type = data.get("type")        # "url" or "code"
    payload   = data.get("payload", "").strip()

    if not payload:
        return jsonify({"error": "No input provided."}), 400

    # --- Run the right scanner ---
    if scan_type == "url":
        scan_results = check_headers(payload)
    elif scan_type == "code":
        scan_results = scan_code(payload)
    else:
        return jsonify({"error": "Invalid scan type."}), 400

    # --- Send findings to Ollama ---
    report = generate_report({
        "scan_type": scan_type,
        "payload": payload,
        "results": scan_results
    })

    return jsonify({
        "scan_type": scan_type,
        "raw": scan_results,
        "report": report
    })

if __name__ == "__main__":
    app.run(debug=True)