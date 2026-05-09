from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_jwt_extended import (
    JWTManager, create_access_token, jwt_required, get_jwt_identity
)
from werkzeug.security import generate_password_hash, check_password_hash
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import re
import docx
import PyPDF2

app = Flask(__name__)
CORS(app)

# ---------------- JWT CONFIG ----------------
app.config["JWT_SECRET_KEY"] = "your-secret-key"
jwt = JWTManager(app)

# Example users (replace with DB later)
users = {
    "admin": {"password": generate_password_hash("admin123"), "role": "admin"},
    "hr": {"password": generate_password_hash("hr123"), "role": "hr"}
}

@app.route("/login", methods=["POST"])
def login():
    data = request.get_json()
    username = data.get("username")
    password = data.get("password")

    if username not in users or not check_password_hash(users[username]["password"], password):
        return jsonify({"msg": "Invalid username or password"}), 401

    access_token = create_access_token(identity={"username": username, "role": users[username]["role"]})
    return jsonify(access_token=access_token, role=users[username]["role"])

@app.route("/protected", methods=["GET"])
@jwt_required()
def protected():
    current_user = get_jwt_identity()
    return jsonify(logged_in_as=current_user), 200

# ---------------- RESUME RANKING ----------------
ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}

# Sample skill list
SKILLS = ["Python", "JavaScript", "React", "Node.js", "MySQL", "AWS", "Communication", "Teamwork"]

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_file(file):
    ext = file.filename.rsplit(".", 1)[1].lower()

    if ext == "pdf":
        pdf_reader = PyPDF2.PdfReader(file)
        return " ".join([page.extract_text() for page in pdf_reader.pages if page.extract_text()])

    elif ext == "docx":
        doc = docx.Document(file)
        return " ".join([para.text for para in doc.paragraphs])

    elif ext == "txt":
        return file.read().decode("utf-8")

    return ""

def extract_skills(text):
    found, missing = [], []
    for skill in SKILLS:
        if re.search(rf"\b{skill}\b", text, re.IGNORECASE):
            found.append(skill)
        else:
            missing.append(skill)
    return found, missing

@app.route('/rank', methods=['POST'])
@jwt_required()   # ✅ protect ranking with login
def rank_resumes():
    jd_file = request.files.get("jd")
    if not jd_file or not allowed_file(jd_file.filename):
        return jsonify({"error": "Invalid JD file"}), 400

    jd_text = extract_text_from_file(jd_file)

    resumes_files = request.files.getlist("resumes")
    if not resumes_files:
        return jsonify({"error": "No resumes uploaded"}), 400

    resumes_texts = []
    for file in resumes_files:
        if allowed_file(file.filename):
            resumes_texts.append(extract_text_from_file(file))

    results = []
    vectorizer = TfidfVectorizer().fit([jd_text] + resumes_texts)
    jd_vec = vectorizer.transform([jd_text])

    for i, resume in enumerate(resumes_texts):
        res_vec = vectorizer.transform([resume])
        score = int(cosine_similarity(jd_vec, res_vec)[0][0] * 100)
        matching, missing = extract_skills(resume)

        results.append({
            "rank": i + 1,
            "score": score,
            "summary": resume[:300] + "...",
            "matching_skills": matching,
            "missing_skills": missing
        })

    results = sorted(results, key=lambda x: x["score"], reverse=True)
    return jsonify(results)

# ---------------- MAIN ----------------
if __name__ == "__main__":
    app.run(debug=True)
