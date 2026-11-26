
import os
import sys
import pickle

from flask import Flask, render_template, request, jsonify
from underthesea import word_tokenize

# =====================================
# 1. CAU HINH DUONG DAN
# =====================================

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

MODEL_PATH = os.path.join(
    ROOT_DIR,
    "models",
    "email_underthesea_word_char.pkl"
)

WEEK05_DIR = os.path.join(
    ROOT_DIR,
    "scripts",
    "week05"
)

sys.path.append(WEEK05_DIR)

from explain_email import extract_indicators

# =====================================
# 2. KHOI TAO FLASK VA MO HINH
# =====================================

app = Flask(__name__)

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

print("DA TAI MO HINH M3 THANH CONG")


# =====================================
# 3. TRANG CHU
# =====================================

@app.route("/")
def index():
    return render_template("index.html")


# =====================================
# 4. API KIEM TRA EMAIL
# =====================================

@app.route("/api/check", methods=["POST"])
def check_email():

    data = request.get_json(silent=True) or {}

    title = str(data.get("title", "")).strip()
    content = str(data.get("content", "")).strip()

    if not title or not content:
        return jsonify({
            "success": False,
            "message": "Vui long nhap day du tieu de va noi dung email."
        }), 400

    email_text = title + " " + content

    # Tien xu ly giong luc huan luyen M3
    processed_text = word_tokenize(
        email_text,
        format="text"
    )

    # Du doan nhan
    prediction = str(model.predict([processed_text])[0])

    # Tinh do tin cay neu mo hinh ho tro
    confidence = None

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba([processed_text])[0]
        classes = list(model.classes_)

        if prediction in classes:
            confidence = float(
                probabilities[classes.index(prediction)]
            )

    # Xu ly canh bao
    if prediction == "lua_dao":

        status = "CANH BAO LUA DAO"

        indicators = extract_indicators(email_text)

    else:

        status = "EMAIL THONG THUONG"

        indicators = []

    return jsonify({
        "success": True,
        "prediction": prediction,
        "status": status,
        "confidence": confidence,
        "indicators": indicators[:3]
    })


# =====================================
# 5. CHAY UNG DUNG
# =====================================

if __name__ == "__main__":
    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
