from flask import Flask, request, jsonify, render_template
import os

app = Flask(__name__)

# ---- ROUTES ----
@app.route("/")
def home():
    # serve your HTML file
    return render_template("index.html")

@app.route("/api/verify", methods=["POST"])
def verify_prescription():
    """
    Mock verification route.
    Later replace with IBM Granite + Hugging Face API calls.
    """
    results = {
        "status": "success",
        "latency": "1.2s",
        "confidence": "0.92",
        "entities": {
            "drug": "Amoxicillin",
            "dose": "500 mg",
            "route": "Oral",
            "frequency": "TID",
            "duration": "5 days",
            "patient": "John Doe",
            "allergies": "Penicillin"
        },
        "safety": [
            {"check": "Dose within recommended range", "status": "pass"},
            {"check": "Potential interaction with current meds", "status": "warn"},
            {"check": "Allergy risk detected", "status": "fail"}
        ],
        "summary": "Prescription requires review due to allergy conflict."
    }

    # If user uploaded a file
    if "file" in request.files:
        file = request.files["file"]
        if file.filename:
            results["uploaded_file"] = file.filename

    # If user pasted text
    if "text" in request.form:
        prescription_text = request.form["text"]
        results["input_text"] = prescription_text

    return jsonify(results)

@app.route("/api/contact", methods=["POST"])
def contact():
    name = request.form.get("name")
    email = request.form.get("email")
    message = request.form.get("message")
    return jsonify({
        "status": "received",
        "name": name,
        "email": email,
        "message": message
    })

# ---- RUN ----
if __name__ == "__main__":
    app.run(debug=True)
@app.route("/api/chat", methods=["POST"])
def chat():
    user_msg = request.json.get("message", "")
    # Dummy reply – replace with IBM Granite/HuggingFace integration later
    reply = f"I received: {user_msg}. (AI response here)"
    return jsonify({"reply": reply})