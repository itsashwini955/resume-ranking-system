# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity
# import re
# import os
# import docx
# import PyPDF2

# app = Flask(__name__)
# CORS(app)  # Allow frontend to connect

# # Allowed file types
# ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}

# # Sample skill list
# SKILLS = ["Python", "JavaScript", "React", "Node.js", "MySQL", "AWS", "Communication", "Teamwork"]


# def allowed_file(filename):
#     return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


# def extract_text_from_file(file):
#     ext = file.filename.rsplit(".", 1)[1].lower()

#     if ext == "pdf":
#         pdf_reader = PyPDF2.PdfReader(file)
#         return " ".join([page.extract_text() for page in pdf_reader.pages if page.extract_text()])

#     elif ext == "docx":
#         doc = docx.Document(file)
#         return " ".join([para.text for para in doc.paragraphs])

#     elif ext == "txt":
#         return file.read().decode("utf-8")

#     return ""


# def extract_skills(text):
#     found, missing = [], []
#     for skill in SKILLS:
#         if re.search(rf"\b{skill}\b", text, re.IGNORECASE):
#             found.append(skill)
#         else:
#             missing.append(skill)
#     return found, missing


# @app.route('/rank', methods=['POST'])
# def rank_resumes():
#     # Get JD file
#     jd_file = request.files.get("jd")
#     if not jd_file or not allowed_file(jd_file.filename):
#         return jsonify({"error": "Invalid JD file"}), 400

#     jd_text = extract_text_from_file(jd_file)

#     # Get resume files
#     resumes_files = request.files.getlist("resumes")
#     if not resumes_files:
#         return jsonify({"error": "No resumes uploaded"}), 400

#     resumes_texts = []
#     for file in resumes_files:
#         if allowed_file(file.filename):
#             resumes_texts.append(extract_text_from_file(file))

#     results = []
#     vectorizer = TfidfVectorizer().fit([jd_text] + resumes_texts)
#     jd_vec = vectorizer.transform([jd_text])

#     for i, resume in enumerate(resumes_texts):
#         res_vec = vectorizer.transform([resume])
#         score = int(cosine_similarity(jd_vec, res_vec)[0][0] * 100)
#         matching, missing = extract_skills(resume)

#         results.append({
#             "rank": i + 1,
#             "score": score,
#             "summary": resume[:300] + "...",
#             "matching_skills": matching,
#             "missing_skills": missing
#         })

#     results = sorted(results, key=lambda x: x["score"], reverse=True)
#     return jsonify(results)


# if __name__ == '__main__':
#     app.run(debug=True)


# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity
# import re
# import docx
# import PyPDF2

# app = Flask(__name__)
# CORS(app)  # Allow frontend to connect

# # Allowed file types
# ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}

# # Sample skill list
# SKILLS = [
#     "Python", "JavaScript", "React", "Node.js", "MySQL", "AWS",
#     "Communication", "Teamwork"
# ]


# def allowed_file(filename):
#     return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS


# def extract_text_from_file(file):
#     ext = file.filename.rsplit(".", 1)[1].lower()

#     if ext == "pdf":
#         pdf_reader = PyPDF2.PdfReader(file)
#         return " ".join([page.extract_text() for page in pdf_reader.pages if page.extract_text()])

#     elif ext == "docx":
#         doc = docx.Document(file)
#         return " ".join([para.text for para in doc.paragraphs])

#     elif ext == "txt":
#         return file.read().decode("utf-8")

#     return ""


# def extract_skills(text):
#     found, missing = [], []
#     for skill in SKILLS:
#         if re.search(rf"\b{skill}\b", text, re.IGNORECASE):
#             found.append(skill)
#         else:
#             missing.append(skill)
#     return found, missing


# @app.route('/rank', methods=['POST'])
# def rank_resumes():
#     # Get JD file
#     jd_file = request.files.get("jd")
#     if not jd_file or not allowed_file(jd_file.filename):
#         return jsonify({"error": "Invalid JD file"}), 400

#     jd_text = extract_text_from_file(jd_file)

#     # Get resume files
#     resumes_files = request.files.getlist("resumes")
#     if not resumes_files:
#         return jsonify({"error": "No resumes uploaded"}), 400

#     results = []
#     resumes_texts = []

#     # Extract text and keep filename for each resume
#     for file in resumes_files:
#         if allowed_file(file.filename):
#             text = extract_text_from_file(file)
#             resumes_texts.append((file.filename, text))

#     # Vectorize JD + resumes
#     vectorizer = TfidfVectorizer().fit([jd_text] + [t[1] for t in resumes_texts])
#     jd_vec = vectorizer.transform([jd_text])

#     # Score each resume
#     for i, (filename, resume_text) in enumerate(resumes_texts):
#         res_vec = vectorizer.transform([resume_text])
#         score = int(cosine_similarity(jd_vec, res_vec)[0][0] * 100)
#         matching, missing = extract_skills(resume_text)

#         results.append({
#             "rank": i + 1,
#             "name": filename.rsplit(".", 1)[0],  # candidate name from filename
#             "score": score,
#             "summary": resume_text[:300] + "...",
#             "matching_skills": matching,
#             "missing_skills": missing
#         })

#     # Sort by score (highest first) and reassign ranks
#     results = sorted(results, key=lambda x: x["score"], reverse=True)
#     for idx, res in enumerate(results):
#         res["rank"] = idx + 1

#     return jsonify(results)


# if __name__ == '__main__':
#     app.run(debug=True)


# from flask import Flask, request, jsonify
# from flask_cors import CORS

# # -------------------
# # Resume Ranking Imports
# # -------------------
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity
# import re
# import docx
# import PyPDF2

# app = Flask(__name__)
# CORS(app)  # Allow frontend to connect

# # -------------------
# # Fake In-Memory Database (replace with real DB later)
# # -------------------
# HR_ACCOUNTS = [
#     {"id": 1, "name": "Default HR", "email": "hr@example.com"}
# ]
# USAGE_STATS = {"total_resumes": 0, "total_jds": 0}

# # -------------------
# # Resume Ranking Logic
# # -------------------
# ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}
# SKILLS = ["Python", "JavaScript", "React", "Node.js", "MySQL", "AWS", "Communication", "Teamwork"]

# def allowed_file(filename):
#     return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

# def extract_text_from_file(file):
#     ext = file.filename.rsplit(".", 1)[1].lower()
#     if ext == "pdf":
#         pdf_reader = PyPDF2.PdfReader(file)
#         return " ".join([page.extract_text() for page in pdf_reader.pages if page.extract_text()])
#     elif ext == "docx":
#         doc = docx.Document(file)
#         return " ".join([para.text for para in doc.paragraphs])
#     elif ext == "txt":
#         return file.read().decode("utf-8")
#     return ""

# def extract_skills(text):
#     found, missing = [], []
#     for skill in SKILLS:
#         if re.search(rf"\b{skill}\b", text, re.IGNORECASE):
#             found.append(skill)
#         else:
#             missing.append(skill)
#     return found, missing

# @app.route('/rank', methods=['POST'])
# def rank_resumes():
#     jd_file = request.files.get("jd")
#     if not jd_file or not allowed_file(jd_file.filename):
#         return jsonify({"error": "Invalid JD file"}), 400

#     jd_text = extract_text_from_file(jd_file)
#     USAGE_STATS["total_jds"] += 1  # Count uploaded JDs

#     resumes_files = request.files.getlist("resumes")
#     if not resumes_files:
#         return jsonify({"error": "No resumes uploaded"}), 400

#     resumes_texts = []
#     for file in resumes_files:
#         if allowed_file(file.filename):
#             resumes_texts.append(extract_text_from_file(file))
#             USAGE_STATS["total_resumes"] += 1  # Count resumes

#     results = []
#     vectorizer = TfidfVectorizer().fit([jd_text] + resumes_texts)
#     jd_vec = vectorizer.transform([jd_text])

#     for i, resume in enumerate(resumes_texts):
#         res_vec = vectorizer.transform([resume])
#         score = int(cosine_similarity(jd_vec, res_vec)[0][0] * 100)
#         matching, missing = extract_skills(resume)

#         results.append({
#             "name": f"Candidate {i+1}",
#             "rank": i + 1,
#             "score": score,
#             "summary": resume[:300] + "...",
#             "matching_skills": matching,
#             "missing_skills": missing
#         })

#     results = sorted(results, key=lambda x: x["score"], reverse=True)
#     return jsonify(results)

# # -------------------
# # Admin Routes
# # -------------------

# # Create HR Account
# @app.route("/create_hr", methods=["POST"])
# def create_hr():
#     data = request.get_json()
#     if not data.get("name") or not data.get("email"):
#         return jsonify({"error": "Name and Email required"}), 400

#     new_hr = {
#         "id": len(HR_ACCOUNTS) + 1,
#         "name": data["name"],
#         "email": data["email"]
#     }
#     HR_ACCOUNTS.append(new_hr)
#     return jsonify({"msg": "HR Account Created", "hr": new_hr}), 201

# # List HR Accounts
# @app.route("/list_hr", methods=["GET"])
# def list_hr():
#     return jsonify(HR_ACCOUNTS)

# # Generate Report
# @app.route("/generate_report", methods=["GET"])
# def generate_report():
#     report = {
#         "total_hr_accounts": len(HR_ACCOUNTS),
#         "total_resumes_uploaded": USAGE_STATS["total_resumes"],
#         "total_jds_uploaded": USAGE_STATS["total_jds"]
#     }
#     return jsonify(report)

# # -------------------
# # Run Server
# # -------------------
# if __name__ == '__main__':
#     app.run(debug=True)


# from flask import Flask, request, jsonify
# from flask_cors import CORS
# from flask_sqlalchemy import SQLAlchemy
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity
# import re
# import docx
# import PyPDF2

# # -------------------
# # Flask App Setup
# # -------------------
# app = Flask(__name__)
# CORS(app)

# # SQLite Database
# app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///resume_ranker.db"
# app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
# db = SQLAlchemy(app)

# # -------------------
# # Database Models
# # -------------------
# class HRAccount(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(120), nullable=False)
#     email = db.Column(db.String(120), unique=True, nullable=False)

# class UsageStats(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     total_resumes = db.Column(db.Integer, default=0)
#     total_jds = db.Column(db.Integer, default=0)

# # Create tables
# with app.app_context():
#     db.create_all()
#     # Ensure one row for usage stats
#     if not UsageStats.query.first():
#         db.session.add(UsageStats(total_resumes=0, total_jds=0))
#         db.session.commit()

# # -------------------
# # Resume Ranking Logic
# # -------------------
# ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}
# SKILLS = ["Python", "JavaScript", "React", "Node.js", "MySQL", "AWS", "Communication", "Teamwork"]

# def allowed_file(filename):
#     return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

# def extract_text_from_file(file):
#     ext = file.filename.rsplit(".", 1)[1].lower()
#     if ext == "pdf":
#         pdf_reader = PyPDF2.PdfReader(file)
#         return " ".join([page.extract_text() for page in pdf_reader.pages if page.extract_text()])
#     elif ext == "docx":
#         doc = docx.Document(file)
#         return " ".join([para.text for para in doc.paragraphs])
#     elif ext == "txt":
#         return file.read().decode("utf-8")
#     return ""

# def extract_skills(text):
#     found, missing = [], []
#     for skill in SKILLS:
#         if re.search(rf"\b{skill}\b", text, re.IGNORECASE):
#             found.append(skill)
#         else:
#             missing.append(skill)
#     return found, missing

# @app.route('/rank', methods=['POST'])
# def rank_resumes():
#     jd_file = request.files.get("jd")
#     if not jd_file or not allowed_file(jd_file.filename):
#         return jsonify({"error": "Invalid JD file"}), 400

#     jd_text = extract_text_from_file(jd_file)

#     # Update JD counter
#     stats = UsageStats.query.first()
#     stats.total_jds += 1
#     db.session.commit()

#     resumes_files = request.files.getlist("resumes")
#     if not resumes_files:
#         return jsonify({"error": "No resumes uploaded"}), 400

#     resumes_texts = []
#     for file in resumes_files:
#         if allowed_file(file.filename):
#             resumes_texts.append(extract_text_from_file(file))
#             stats.total_resumes += 1
#     db.session.commit()

#     results = []
#     vectorizer = TfidfVectorizer().fit([jd_text] + resumes_texts)
#     jd_vec = vectorizer.transform([jd_text])

#     for i, resume in enumerate(resumes_texts):
#         res_vec = vectorizer.transform([resume])
#         score = int(cosine_similarity(jd_vec, res_vec)[0][0] * 100)
#         matching, missing = extract_skills(resume)

#         results.append({
#             "name": f"Candidate {i+1}",
#             "rank": i + 1,
#             "score": score,
#             "summary": resume[:300] + "...",
#             "matching_skills": matching,
#             "missing_skills": missing
#         })

#     results = sorted(results, key=lambda x: x["score"], reverse=True)
#     return jsonify(results)

# # -------------------
# # Admin Routes
# # -------------------
# @app.route("/create_hr", methods=["POST"])
# def create_hr():
#     data = request.get_json()
#     if not data.get("name") or not data.get("email"):
#         return jsonify({"error": "Name and Email required"}), 400

#     if HRAccount.query.filter_by(email=data["email"]).first():
#         return jsonify({"error": "Email already exists"}), 400

#     new_hr = HRAccount(name=data["name"], email=data["email"])
#     db.session.add(new_hr)
#     db.session.commit()
#     return jsonify({"msg": "HR Account Created", "hr": {"id": new_hr.id, "name": new_hr.name, "email": new_hr.email}}), 201

# @app.route("/list_hr", methods=["GET"])
# def list_hr():
#     hr_accounts = HRAccount.query.all()
#     return jsonify([{"id": hr.id, "name": hr.name, "email": hr.email} for hr in hr_accounts])

# @app.route("/generate_report", methods=["GET"])
# def generate_report():
#     stats = UsageStats.query.first()
#     report = {
#         "total_hr_accounts": HRAccount.query.count(),
#         "total_resumes_uploaded": stats.total_resumes,
#         "total_jds_uploaded": stats.total_jds
#     }
#     return jsonify(report)

# # -------------------
# # Run Server
# # -------------------
# if __name__ == '__main__':
#     app.run(debug=True)

# from flask import Flask, request, jsonify
# from flask_sqlalchemy import SQLAlchemy
# from flask_cors import CORS
# from werkzeug.security import generate_password_hash, check_password_hash

# # Resume Ranking Imports
# import re, docx, PyPDF2
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity

# app = Flask(__name__)
# CORS(app)

# # SQLite Database
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///resume_ranker.db'
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# db = SQLAlchemy(app)

# # ----------------------------
# # Database Models
# # ----------------------------
# class HR(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100), nullable=False)
#     email = db.Column(db.String(100), unique=True, nullable=False)
#     password = db.Column(db.String(200), nullable=False)  # hashed password

# class UsageStats(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     total_resumes = db.Column(db.Integer, default=0)
#     total_jds = db.Column(db.Integer, default=0)

# # ----------------------------
# # Resume Ranking Helpers
# # ----------------------------
# ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}
# SKILLS = ["Python", "JavaScript", "React", "Node.js", "MySQL", "AWS", "Communication", "Teamwork"]

# def allowed_file(filename):
#     return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

# def extract_text_from_file(file):
#     ext = file.filename.rsplit(".", 1)[1].lower()
#     if ext == "pdf":
#         pdf_reader = PyPDF2.PdfReader(file)
#         return " ".join([page.extract_text() for page in pdf_reader.pages if page.extract_text()])
#     elif ext == "docx":
#         doc = docx.Document(file)
#         return " ".join([para.text for para in doc.paragraphs])
#     elif ext == "txt":
#         return file.read().decode("utf-8")
#     return ""

# def extract_skills(text):
#     found, missing = [], []
#     for skill in SKILLS:
#         if re.search(rf"\b{skill}\b", text, re.IGNORECASE):
#             found.append(skill)
#         else:
#             missing.append(skill)
#     return found, missing

# # ----------------------------
# # Routes
# # ----------------------------

# # ✅ Login route (Admin + HR)
# @app.route("/login", methods=["POST"])
# def login():
#     data = request.json
#     role = data.get("role")
#     username = data.get("username")
#     password = data.get("password")

#     if role == "Admin":
#         # Fixed admin credentials
#         if username == "admin" and password == "admin@12345":
#             return jsonify({"message": "Admin login successful", "role": "Admin"}), 200
#         else:
#             return jsonify({"error": "Invalid Admin credentials"}), 401

#     elif role == "HR":
#         hr = HR.query.filter_by(email=username).first()
#         if hr and check_password_hash(hr.password, password):
#             return jsonify({"message": "HR login successful", "role": "HR"}), 200
#         else:
#             return jsonify({"error": "Invalid HR credentials"}), 401

#     return jsonify({"error": "Invalid role"}), 400


# # ✅ Create HR account
# @app.route("/create_hr", methods=["POST"])
# def create_hr():
#     data = request.json
#     name = data.get("name")
#     email = data.get("email")
#     password = data.get("password")

#     if not name or not email or not password:
#         return jsonify({"error": "All fields are required"}), 400

#     # Check if HR already exists
#     if HR.query.filter_by(email=email).first():
#         return jsonify({"error": "HR with this email already exists"}), 400

#     # Save HR with hashed password
#     hashed_pw = generate_password_hash(password)
#     new_hr = HR(name=name, email=email, password=hashed_pw)
#     db.session.add(new_hr)
#     db.session.commit()

#     return jsonify({"message": "HR account created successfully"}), 201


# # ✅ List HR accounts
# @app.route("/list_hr", methods=["GET"])
# def list_hr():
#     hrs = HR.query.all()
#     return jsonify([{"id": hr.id, "name": hr.name, "email": hr.email} for hr in hrs])


# # ✅ Generate Report
# @app.route("/generate_report", methods=["GET"])
# def generate_report():
#     stats = UsageStats.query.first()
#     if not stats:
#         stats = UsageStats(total_resumes=0, total_jds=0)
#         db.session.add(stats)
#         db.session.commit()

#     total_hr = HR.query.count()
#     return jsonify({
#         "total_hr_accounts": total_hr,
#         "total_resumes_uploaded": stats.total_resumes,
#         "total_jds_uploaded": stats.total_jds
#     })


# # ✅ Resume Ranking
# @app.route('/rank', methods=['POST'])
# def rank_resumes():
#     jd_file = request.files.get("jd")
#     if not jd_file or not allowed_file(jd_file.filename):
#         return jsonify({"error": "Invalid JD file"}), 400

#     jd_text = extract_text_from_file(jd_file)

#     # Update JD counter
#     stats = UsageStats.query.first()
#     if not stats:
#         stats = UsageStats(total_resumes=0, total_jds=0)
#         db.session.add(stats)
#     stats.total_jds += 1
#     db.session.commit()

#     resumes_files = request.files.getlist("resumes")
#     if not resumes_files:
#         return jsonify({"error": "No resumes uploaded"}), 400

#     resumes_texts = []
#     for file in resumes_files:
#         if allowed_file(file.filename):
#             resumes_texts.append(extract_text_from_file(file))
#             stats.total_resumes += 1
#     db.session.commit()

#     results = []
#     vectorizer = TfidfVectorizer().fit([jd_text] + resumes_texts)
#     jd_vec = vectorizer.transform([jd_text])

#     for i, resume in enumerate(resumes_texts):
#         res_vec = vectorizer.transform([resume])
#         score = int(cosine_similarity(jd_vec, res_vec)[0][0] * 100)
#         matching, missing = extract_skills(resume)

#         results.append({
#             "name": f"Candidate {i+1}",
#             "rank": i + 1,
#             "score": score,
#             "summary": resume[:300] + "...",
#             "matching_skills": matching,
#             "missing_skills": missing
#         })

#     results = sorted(results, key=lambda x: x["score"], reverse=True)
#     return jsonify(results)


# # ----------------------------
# # Initialize Database
# # ----------------------------
# if __name__ == "__main__":
#     with app.app_context():
#         db.create_all()
#     app.run(debug=True)

# from flask import Flask, request, jsonify
# from flask_sqlalchemy import SQLAlchemy
# from flask_cors import CORS
# from werkzeug.security import generate_password_hash, check_password_hash

# # Resume Ranking Imports
# import re, docx, PyPDF2
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity

# app = Flask(__name__)
# CORS(app)

# # SQLite Database
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///resume_ranker.db'
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# db = SQLAlchemy(app)

# # ----------------------------
# # Database Models
# # ----------------------------
# class HR(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100), nullable=False)
#     email = db.Column(db.String(100), unique=True, nullable=False)
#     password = db.Column(db.String(200), nullable=False)  # hashed password

# class UsageStats(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     total_resumes = db.Column(db.Integer, default=0)
#     total_jds = db.Column(db.Integer, default=0)

# # ----------------------------
# # Resume Helpers
# # ----------------------------
# ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}
# SKILLS = ["Python", "JavaScript", "React", "Node.js", "MySQL", "AWS", "Communication", "Teamwork"]

# def allowed_file(filename):
#     return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

# def extract_text_from_file(file):
#     ext = file.filename.rsplit(".", 1)[1].lower()
#     if ext == "pdf":
#         pdf_reader = PyPDF2.PdfReader(file)
#         return " ".join([page.extract_text() for page in pdf_reader.pages if page.extract_text()])
#     elif ext == "docx":
#         doc = docx.Document(file)
#         return " ".join([para.text for para in doc.paragraphs])
#     elif ext == "txt":
#         return file.read().decode("utf-8")
#     return ""

# def extract_skills(text):
#     found, missing = [], []
#     for skill in SKILLS:
#         if re.search(rf"\b{skill}\b", text, re.IGNORECASE):
#             found.append(skill)
#         else:
#             missing.append(skill)
#     return found, missing

# # ----------------------------
# # Routes
# # ----------------------------

# # ✅ Login route (Admin + HR)
# @app.route("/login", methods=["POST"])
# def login():
#     data = request.json
#     role = data.get("role")
#     username = data.get("username")
#     password = data.get("password")

#     if role == "Admin":
#         if username == "admin" and password == "admin@12345":
#             return jsonify({"message": "Admin login successful", "role": "Admin"}), 200
#         else:
#             return jsonify({"error": "Invalid Admin credentials"}), 401

#     elif role == "HR":
#         hr = HR.query.filter_by(email=username).first()
#         if hr and check_password_hash(hr.password, password):
#             return jsonify({"message": "HR login successful", "role": "HR"}), 200
#         else:
#             return jsonify({"error": "Invalid HR credentials"}), 401

#     return jsonify({"error": "Invalid role"}), 400


# # ✅ Create HR account
# @app.route("/create_hr", methods=["POST"])
# def create_hr():
#     data = request.json
#     name = data.get("name")
#     email = data.get("email")
#     password = data.get("password")

#     if not name or not email or not password:
#         return jsonify({"error": "All fields are required"}), 400

#     if HR.query.filter_by(email=email).first():
#         return jsonify({"error": "HR with this email already exists"}), 400

#     hashed_pw = generate_password_hash(password)
#     new_hr = HR(name=name, email=email, password=hashed_pw)
#     db.session.add(new_hr)
#     db.session.commit()

#     return jsonify({"message": "HR account created successfully"}), 201


# # ✅ List HR accounts
# @app.route("/list_hr", methods=["GET"])
# def list_hr():
#     hrs = HR.query.all()
#     return jsonify([{"id": hr.id, "name": hr.name, "email": hr.email} for hr in hrs])


# # ✅ Generate Report
# @app.route("/generate_report", methods=["GET"])
# def generate_report():
#     stats = UsageStats.query.first()
#     if not stats:
#         stats = UsageStats(total_resumes=0, total_jds=0)
#         db.session.add(stats)
#         db.session.commit()

#     total_hr = HR.query.count()
#     return jsonify({
#         "total_hr_accounts": total_hr,
#         "total_resumes_uploaded": stats.total_resumes,
#         "total_jds_uploaded": stats.total_jds
#     })


# # ✅ Resume Ranking
# @app.route('/rank', methods=['POST'])
# def rank_resumes():
#     jd_file = request.files.get("jd")
#     if not jd_file or not allowed_file(jd_file.filename):
#         return jsonify({"error": "Invalid JD file"}), 400

#     jd_text = extract_text_from_file(jd_file)

#     stats = UsageStats.query.first()
#     if not stats:
#         stats = UsageStats(total_resumes=0, total_jds=0)
#         db.session.add(stats)
#     stats.total_jds += 1
#     db.session.commit()

#     resumes_files = request.files.getlist("resumes")
#     if not resumes_files:
#         return jsonify({"error": "No resumes uploaded"}), 400

#     resumes_texts = []
#     for file in resumes_files:
#         if allowed_file(file.filename):
#             resumes_texts.append(extract_text_from_file(file))
#             stats.total_resumes += 1
#     db.session.commit()

#     results = []
#     vectorizer = TfidfVectorizer().fit([jd_text] + resumes_texts)
#     jd_vec = vectorizer.transform([jd_text])

#     for i, resume in enumerate(resumes_texts):
#         res_vec = vectorizer.transform([resume])
#         score = int(cosine_similarity(jd_vec, res_vec)[0][0] * 100)
#         matching, missing = extract_skills(resume)

#         results.append({
#             "name": f"Candidate {i+1}",
#             "rank": i + 1,
#             "score": score,
#             "summary": resume[:300] + "...",
#             "matching_skills": matching,
#             "missing_skills": missing
#         })

#     results = sorted(results, key=lambda x: x["score"], reverse=True)
#     return jsonify(results)


# # ✅ ATS Compliance Check
# @app.route("/ats_check", methods=["POST"])
# def ats_check():
#     resume_file = request.files.get("resume")
#     if not resume_file or not allowed_file(resume_file.filename):
#         return jsonify({"error": "Invalid resume file"}), 400

#     text = extract_text_from_file(resume_file)

#     # Check for important sections
#     sections = ["education", "experience", "skills", "projects"]
#     missing_sections = [sec for sec in sections if sec not in text.lower()]

#     # Check skills
#     matching, missing = extract_skills(text)

#     # Formatting issues: symbols, tables, length
#     formatting_issues = []
#     if len(text) < 200:
#         formatting_issues.append("Resume is too short")
#     if len(text) > 5000:
#         formatting_issues.append("Resume is too long")
#     if re.search(r"[\u25A0-\u25FF]", text):
#         formatting_issues.append("Contains unusual symbols (may break ATS)")
#     if "table" in text.lower():
#         formatting_issues.append("Contains tables (ATS may not read them)")

#     ats_score = 100 - (len(missing_sections) * 10 + len(formatting_issues) * 5)

#     return jsonify({
#         "ats_score": max(0, ats_score),
#         "matching_skills": matching,
#         "missing_skills": missing,
#         "missing_sections": missing_sections,
#         "formatting_issues": formatting_issues
#     })


# # ----------------------------
# # Initialize Database
# # ----------------------------
# if __name__ == "__main__":
#     with app.app_context():
#         db.create_all()
#     app.run(debug=True)

# from flask import Flask, request, jsonify
# from flask_sqlalchemy import SQLAlchemy
# from flask_cors import CORS
# from werkzeug.security import generate_password_hash, check_password_hash

# # Resume Ranking Imports
# import re, docx, PyPDF2
# from sklearn.feature_extraction.text import TfidfVectorizer
# from sklearn.metrics.pairwise import cosine_similarity

# app = Flask(__name__)
# CORS(app)

# # SQLite Database
# app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///resume_ranker.db'
# app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
# db = SQLAlchemy(app)

# # ----------------------------
# # Database Models
# # ----------------------------
# class HR(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100), nullable=False)
#     email = db.Column(db.String(100), unique=True, nullable=False)
#     password = db.Column(db.String(200), nullable=False)  # hashed password

# class UsageStats(db.Model):
#     id = db.Column(db.Integer, primary_key=True)
#     total_resumes = db.Column(db.Integer, default=0)
#     total_jds = db.Column(db.Integer, default=0)

# # ----------------------------
# # Resume Helpers
# # ----------------------------
# ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}
# SKILLS = ["Python", "JavaScript", "React", "Node.js", "MySQL", "AWS", "Communication", "Teamwork"]

# SECTION_PATTERNS = {
#     "education": r"(education|academic background)",
#     "experience": r"(experience|work history|employment)",
#     "skills": r"(skills|competencies)",
#     "projects": r"(projects|portfolio)"
# }

# def extract_name(text, filename):
#     """Extracts a candidate's name from resume text or filename."""
#     # Method 1: Search for a name pattern (e.g., two capitalized words)
#     # This regex looks for two consecutive words starting with a capital letter.
#     name_match = re.search(r'\b([A-Z][a-z]+)\s([A-Z][a-z]+)\b', text)
#     if name_match:
#         # Avoid matching common section headers like "Work Experience"
#         potential_name = name_match.group(0)
#         if potential_name.lower() not in ["work experience", "technical skills", "education background"]:
#              return potential_name

#     # Method 2: Fallback to filename if regex fails or is inconclusive
#     name_from_file = filename.rsplit('.', 1)[0]
#     # Clean up common resume suffixes and separators like '_', '-', or numbers
#     name_from_file = re.sub(r'(resume|cv)', '', name_from_file, flags=re.IGNORECASE)
#     name_from_file = re.sub(r'[\d_-]', ' ', name_from_file).strip()
#     # Collapse multiple spaces into one
#     name_from_file = re.sub(r'\s+', ' ', name_from_file)
    
#     return name_from_file if name_from_file else "Unknown Candidate"

# def allowed_file(filename):
#     return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

# def extract_text_from_file(file):
#     ext = file.filename.rsplit(".", 1)[1].lower()
#     text = ""
#     try:
#         if ext == "pdf":
#             pdf_reader = PyPDF2.PdfReader(file)
#             text = " ".join([page.extract_text() for page in pdf_reader.pages if page.extract_text()])
#         elif ext == "docx":
#             doc = docx.Document(file)
#             text = " ".join([para.text for para in doc.paragraphs])
#         elif ext == "txt":
#             text = file.read().decode("utf-8")
#     except Exception as e:
#         print(f"Error reading file {file.filename}: {e}")
#     return text

# def extract_skills(text):
#     found, missing = [], []
#     for skill in SKILLS:
#         if re.search(rf"\b{skill}\b", text, re.IGNORECASE):
#             found.append(skill)
#         else:
#             missing.append(skill)
#     return found, missing

# # ----------------------------
# # Routes
# # ----------------------------

# #Login route (Admin + HR)
# @app.route("/login", methods=["POST"])
# def login():
#     data = request.json
#     role = data.get("role")
#     username = data.get("username")
#     password = data.get("password")

#     if role == "Admin":
#         if username == "admin" and password == "admin@12345":
#             return jsonify({"message": "Admin login successful", "role": "Admin"}), 200
#         else:
#             return jsonify({"error": "Invalid Admin credentials"}), 401

#     elif role == "HR":
#         hr = HR.query.filter_by(email=username).first()
#         if hr and check_password_hash(hr.password, password):
#             return jsonify({"message": "HR login successful", "role": "HR"}), 200
#         else:
#             return jsonify({"error": "Invalid HR credentials"}), 401

#     return jsonify({"error": "Invalid role"}), 400


# #Create HR account
# @app.route("/create_hr", methods=["POST"])
# def create_hr():
#     data = request.json
#     name = data.get("name")
#     email = data.get("email")
#     password = data.get("password")

#     if not name or not email or not password:
#         return jsonify({"error": "All fields are required"}), 400

#     if HR.query.filter_by(email=email).first():
#         return jsonify({"error": "HR with this email already exists"}), 400

#     hashed_pw = generate_password_hash(password)
#     new_hr = HR(name=name, email=email, password=hashed_pw)
#     db.session.add(new_hr)
#     db.session.commit()

#     return jsonify({"message": "HR account created successfully"}), 201


# #List HR accounts
# @app.route("/list_hr", methods=["GET"])
# def list_hr():
#     hrs = HR.query.all()
#     return jsonify([{"id": hr.id, "name": hr.name, "email": hr.email} for hr in hrs])


# #Generate Report
# @app.route("/generate_report", methods=["GET"])
# def generate_report():
#     stats = UsageStats.query.first()
#     if not stats:
#         stats = UsageStats(total_resumes=0, total_jds=0)
#         db.session.add(stats)
#         db.session.commit()

#     total_hr = HR.query.count()
#     return jsonify({
#         "total_hr_accounts": total_hr,
#         "total_resumes_uploaded": stats.total_resumes,
#         "total_jds_uploaded": stats.total_jds
#     })


# #Resume Ranking
# @app.route('/rank', methods=['POST'])
# def rank_resumes():
#     jd_file = request.files.get("jd")
#     if not jd_file or not allowed_file(jd_file.filename):
#         return jsonify({"error": "Invalid JD file"}), 400

#     jd_text = extract_text_from_file(jd_file)

#     stats = UsageStats.query.first()
#     if not stats:
#         stats = UsageStats(total_resumes=0, total_jds=0)
#         db.session.add(stats)
#     stats.total_jds += 1
#     db.session.commit()

#     resumes_files = request.files.getlist("resumes")
#     if not resumes_files:
#         return jsonify({"error": "No resumes uploaded"}), 400

#     resumes_data = []
#     for file in resumes_files:
#         if allowed_file(file.filename):
#             resume_text = extract_text_from_file(file)
#             # Extract name using the new helper function
#             candidate_name = extract_name(resume_text, file.filename)
#             resumes_data.append({'name': candidate_name, 'text': resume_text})
#             stats.total_resumes += 1
#     db.session.commit()

#     if not resumes_data:
#          return jsonify({"error": "No valid resumes found or processed"}), 400

#     resumes_texts = [data['text'] for data in resumes_data]
#     vectorizer = TfidfVectorizer().fit([jd_text] + resumes_texts)
#     jd_vec = vectorizer.transform([jd_text])

#     results = []
#     for data in resumes_data:
#         res_vec = vectorizer.transform([data['text']])
#         score = int(cosine_similarity(jd_vec, res_vec)[0][0] * 100)
#         matching, missing = extract_skills(data['text'])

#         results.append({
#             "name": data['name'],
#             "score": score,
#             "summary": data['text'][:300] + "...",
#             "matching_skills": matching,
#             "missing_skills": missing
#         })

#     # Sort results by score in descending order
#     sorted_results = sorted(results, key=lambda x: x["score"], reverse=True)
    
#     # Add rank to each result after sorting
#     for i, result in enumerate(sorted_results):
#         result['rank'] = i + 1

#     return jsonify(sorted_results)


# #ATS Compliance Check
# @app.route("/ats_check", methods=["POST"])
# def ats_check():
#     resume_file = request.files.get("resume")
#     if not resume_file or not allowed_file(resume_file.filename):
#         return jsonify({"error": "Invalid resume file"}), 400

#     text = extract_text_from_file(resume_file).lower()

#     # Check for important sections (regex based)
#     missing_sections = []
#     for sec, pattern in SECTION_PATTERNS.items():
#         if not re.search(pattern, text):
#             missing_sections.append(sec)

#     # Check skills
#     matching, missing = extract_skills(text)

#     # Formatting issues: symbols, tables, length
#     formatting_issues = []
#     if len(text) < 200:
#         formatting_issues.append("Resume is too short")
#     if len(text) > 5000:
#         formatting_issues.append("Resume is too long")
#     if re.search(r"[\u25A0-\u25FF]", text):
#         formatting_issues.append("Contains unusual symbols (may break ATS)")
#     if "table" in text:
#         formatting_issues.append("Contains tables (ATS may not read them)")

#     ats_score = 100 - (len(missing_sections) * 10 + len(formatting_issues) * 5)

#     return jsonify({
#         "ats_score": max(0, ats_score),
#         "matching_skills": matching,
#         "missing_skills": missing,
#         "missing_sections": missing_sections,
#         "formatting_issues": formatting_issues
#     })


# # Forgot Password
# @app.route("/forgot_password", methods=["POST"])
# def forgot_password():
#     data = request.json
#     email = data.get("email")

#     hr = HR.query.filter_by(email=email).first()
#     if not hr:
#         return jsonify({"error": "Email not registered"}), 404

#     # For now just a message (in real app you’d send email with token)
#     return jsonify({"message": "Email verified. Proceed to reset password."}), 200


# #Reset Password
# @app.route("/reset_password", methods=["POST"])
# def reset_password():
#     data = request.json
#     email = data.get("email")
#     new_password = data.get("new_password")

#     hr = HR.query.filter_by(email=email).first()
#     if not hr:
#         return jsonify({"error": "Email not registered"}), 404

#     hr.password = generate_password_hash(new_password)
#     db.session.commit()

#     return jsonify({"message": "Password updated successfully"}), 200


# # ----------------------------
# # Initialize Database
# # ----------------------------
# if __name__ == "__main__":
#     with app.app_context():
#         db.create_all()
#     app.run(debug=True)


from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS
from werkzeug.security import generate_password_hash, check_password_hash

# Resume Ranking Imports
import re, docx, PyPDF2
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

app = Flask(__name__)
CORS(app)

# SQLite Database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///resume_ranker.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
db = SQLAlchemy(app)

# ----------------------------
# Database Models
# ----------------------------
class HR(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(200), nullable=False)  # hashed password

class UsageStats(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    total_resumes = db.Column(db.Integer, default=0)
    total_jds = db.Column(db.Integer, default=0)

# ----------------------------
# Resume Helpers
# ----------------------------
ALLOWED_EXTENSIONS = {"pdf", "docx", "txt"}
SKILLS = ["Python", "JavaScript", "React", "Node.js", "MySQL", "AWS", "Communication", "Teamwork"]

SECTION_PATTERNS = {
    "education": r"(education|academic background)",
    "experience": r"(experience|work history|employment)",
    "skills": r"(skills|competencies)",
    "projects": r"(projects|portfolio)"
}

def extract_name(text, filename):
    name_match = re.search(r'\b([A-Z][a-z]+)\s([A-Z][a-z]+)\b', text)
    if name_match:
        potential_name = name_match.group(0)
        if potential_name.lower() not in ["work experience", "technical skills", "education background"]:
             return potential_name
    name_from_file = filename.rsplit('.', 1)[0]
    name_from_file = re.sub(r'(resume|cv)', '', name_from_file, flags=re.IGNORECASE)
    name_from_file = re.sub(r'[\d_-]', ' ', name_from_file).strip()
    name_from_file = re.sub(r'\s+', ' ', name_from_file)
    return name_from_file if name_from_file else "Unknown Candidate"

def allowed_file(filename):
    return "." in filename and filename.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS

def extract_text_from_file(file):
    ext = file.filename.rsplit(".", 1)[1].lower()
    text = ""
    try:
        if ext == "pdf":
            pdf_reader = PyPDF2.PdfReader(file)
            text = " ".join([page.extract_text() for page in pdf_reader.pages if page.extract_text()])
        elif ext == "docx":
            doc = docx.Document(file)
            text = " ".join([para.text for para in doc.paragraphs])
        elif ext == "txt":
            text = file.read().decode("utf-8")
    except Exception as e:
        print(f"Error reading file {file.filename}: {e}")
    return text

def extract_skills(text):
    found, missing = [], []
    for skill in SKILLS:
        if re.search(rf"\b{skill}\b", text, re.IGNORECASE):
            found.append(skill)
        else:
            missing.append(skill)
    return found, missing

# ----------------------------
# Routes
# ----------------------------

# Login route (Admin + HR)
@app.route("/login", methods=["POST"])
def login():
    data = request.json
    role = data.get("role")
    username = data.get("username")
    password = data.get("password")

    if role == "Admin":
        if username == "admin" and password == "admin@12345":
            return jsonify({"message": "Admin login successful", "role": "Admin"}), 200
        else:
            return jsonify({"error": "Invalid Admin credentials"}), 401

    elif role == "HR":
        hr = HR.query.filter_by(email=username).first()
        if hr and check_password_hash(hr.password, password):
            return jsonify({"message": "HR login successful", "role": "HR"}), 200
        else:
            return jsonify({"error": "Invalid HR credentials"}), 401

    return jsonify({"error": "Invalid role"}), 400


# Create HR account
@app.route("/create_hr", methods=["POST"])
def create_hr():
    data = request.json
    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    if not name or not email or not password:
        return jsonify({"error": "All fields are required"}), 400

    if HR.query.filter_by(email=email).first():
        return jsonify({"error": "HR with this email already exists"}), 400

    hashed_pw = generate_password_hash(password)
    new_hr = HR(name=name, email=email, password=hashed_pw)
    db.session.add(new_hr)
    db.session.commit()

    return jsonify({"message": "HR account created successfully"}), 201


# List HR accounts
@app.route("/list_hr", methods=["GET"])
def list_hr():
    hrs = HR.query.all()
    return jsonify([{"id": hr.id, "name": hr.name, "email": hr.email} for hr in hrs])


# Update HR account
@app.route("/update_hr/<int:hr_id>", methods=["PUT"])
def update_hr(hr_id):
    data = request.json
    hr = HR.query.get(hr_id)
    if not hr:
        return jsonify({"error": "HR account not found"}), 404

    if "name" in data:
        hr.name = data["name"]
    if "email" in data:
        existing_hr = HR.query.filter_by(email=data["email"]).first()
        if existing_hr and existing_hr.id != hr_id:
            return jsonify({"error": "Email already exists"}), 400
        hr.email = data["email"]
    if "password" in data:
        hr.password = generate_password_hash(data["password"])

    db.session.commit()
    return jsonify({"message": "HR account updated successfully"}), 200


# Delete HR account
@app.route("/delete_hr/<int:hr_id>", methods=["DELETE"])
def delete_hr(hr_id):
    hr = HR.query.get(hr_id)
    if not hr:
        return jsonify({"error": "HR account not found"}), 404

    db.session.delete(hr)
    db.session.commit()
    return jsonify({"message": "HR account deleted successfully"}), 200


# Generate Report
@app.route("/generate_report", methods=["GET"])
def generate_report():
    stats = UsageStats.query.first()
    if not stats:
        stats = UsageStats(total_resumes=0, total_jds=0)
        db.session.add(stats)
        db.session.commit()

    total_hr = HR.query.count()
    return jsonify({
        "total_hr_accounts": total_hr,
        "total_resumes_uploaded": stats.total_resumes,
        "total_jds_uploaded": stats.total_jds
    })


# Resume Ranking
@app.route('/rank', methods=['POST'])
def rank_resumes():
    jd_file = request.files.get("jd")
    if not jd_file or not allowed_file(jd_file.filename):
        return jsonify({"error": "Invalid JD file"}), 400

    jd_text = extract_text_from_file(jd_file)

    stats = UsageStats.query.first()
    if not stats:
        stats = UsageStats(total_resumes=0, total_jds=0)
        db.session.add(stats)
    stats.total_jds += 1
    db.session.commit()

    resumes_files = request.files.getlist("resumes")
    if not resumes_files:
        return jsonify({"error": "No resumes uploaded"}), 400

    resumes_data = []
    for file in resumes_files:
        if allowed_file(file.filename):
            resume_text = extract_text_from_file(file)
            candidate_name = extract_name(resume_text, file.filename)
            resumes_data.append({'name': candidate_name, 'text': resume_text})
            stats.total_resumes += 1
    db.session.commit()

    if not resumes_data:
         return jsonify({"error": "No valid resumes found or processed"}), 400

    resumes_texts = [data['text'] for data in resumes_data]
    vectorizer = TfidfVectorizer().fit([jd_text] + resumes_texts)
    jd_vec = vectorizer.transform([jd_text])

    results = []
    for data in resumes_data:
        res_vec = vectorizer.transform([data['text']])
        score = int(cosine_similarity(jd_vec, res_vec)[0][0] * 100)
        matching, missing = extract_skills(data['text'])

        results.append({
            "name": data['name'],
            "score": score,
            "summary": data['text'][:300] + "...",
            "matching_skills": matching,
            "missing_skills": missing
        })

    sorted_results = sorted(results, key=lambda x: x["score"], reverse=True)
    for i, result in enumerate(sorted_results):
        result['rank'] = i + 1

    return jsonify(sorted_results)


# ATS Compliance Check
@app.route("/ats_check", methods=["POST"])
def ats_check():
    resume_file = request.files.get("resume")
    if not resume_file or not allowed_file(resume_file.filename):
        return jsonify({"error": "Invalid resume file"}), 400

    text = extract_text_from_file(resume_file).lower()

    missing_sections = []
    for sec, pattern in SECTION_PATTERNS.items():
        if not re.search(pattern, text):
            missing_sections.append(sec)

    matching, missing = extract_skills(text)

    formatting_issues = []
    if len(text) < 200:
        formatting_issues.append("Resume is too short")
    if len(text) > 5000:
        formatting_issues.append("Resume is too long")
    if re.search(r"[\u25A0-\u25FF]", text):
        formatting_issues.append("Contains unusual symbols (may break ATS)")
    if "table" in text:
        formatting_issues.append("Contains tables (ATS may not read them)")

    ats_score = 100 - (len(missing_sections) * 10 + len(formatting_issues) * 5)

    return jsonify({
        "ats_score": max(0, ats_score),
        "matching_skills": matching,
        "missing_skills": missing,
        "missing_sections": missing_sections,
        "formatting_issues": formatting_issues
    })


# Forgot Password
@app.route("/forgot_password", methods=["POST"])
def forgot_password():
    data = request.json
    email = data.get("email")

    hr = HR.query.filter_by(email=email).first()
    if not hr:
        return jsonify({"error": "Email not registered"}), 404

    return jsonify({"message": "Email verified. Proceed to reset password."}), 200


# Reset Password
@app.route("/reset_password", methods=["POST"])
def reset_password():
    data = request.json
    email = data.get("email")
    new_password = data.get("new_password")

    hr = HR.query.filter_by(email=email).first()
    if not hr:
        return jsonify({"error": "Email not registered"}), 404

    hr.password = generate_password_hash(new_password)
    db.session.commit()

    return jsonify({"message": "Password updated successfully"}), 200


# ----------------------------
# Initialize Database
# ----------------------------
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
