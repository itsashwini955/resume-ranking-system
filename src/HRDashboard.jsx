import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { FaFileAlt, FaFileUpload, FaClipboardCheck } from "react-icons/fa"; // Added icon
import "./HRDashboard.css";

function HRDashboard() {
  const navigate = useNavigate();
  const [jdFile, setJdFile] = useState(null);
  const [resumes, setResumes] = useState([]);
  const [atsFile, setAtsFile] = useState(null);
  const [loading, setLoading] = useState(false);

  const handleLogout = () => {
    localStorage.removeItem("token");
    navigate("/login");
  };

  const handleJdChange = (e) => {
    setJdFile(e.target.files[0]);
  };

  const handleResumeChange = (e) => {
    setResumes(e.target.files);
  };

  const handleAtsChange = (e) => {
    setAtsFile(e.target.files[0]);
  };

  // ✅ Rank resumes
  const fetchRankingResults = async () => {
    if (!jdFile || resumes.length === 0) {
      alert("Please upload JD and resumes first!");
      return;
    }

    setLoading(true);
    const formData = new FormData();
    formData.append("jd", jdFile);
    for (let i = 0; i < resumes.length; i++) {
      formData.append("resumes", resumes[i]);
    }

    try {
      const response = await fetch("http://127.0.0.1:5000/rank", {
        method: "POST",
        body: formData,
      });

      if (!response.ok) throw new Error("Failed to rank resumes");

      const data = await response.json();
      localStorage.setItem("rankResults", JSON.stringify(data));
      navigate("/results");
    } catch (error) {
      console.error(error);
      alert("Error while ranking resumes!");
    } finally {
      setLoading(false);
    }
  };

  // ✅ ATS Check
  const fetchATSCheck = async () => {
    if (!atsFile) {
      alert("Please upload a resume for ATS check!");
      return;
    }

    setLoading(true);
    const formData = new FormData();
    formData.append("resume", atsFile);

    try {
      const response = await fetch("http://127.0.0.1:5000/ats_check", {
        method: "POST",
        body: formData,
      });

      if (!response.ok) throw new Error("ATS check failed");

      const data = await response.json();
      localStorage.setItem("atsResults", JSON.stringify(data));
      navigate("/atsresults");
    } catch (error) {
      console.error(error);
      alert("Error while checking ATS compliance!");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="dashboard-wrapper">
      {/* Sidebar */}
      <aside className="sidebar">
        <h2 className="logo">AI Ranker</h2>
        <ul className="sidebar-menu">
          <li className="active">Dashboard</li>
          <li onClick={() => navigate("/results")}>Results</li>
          <li onClick={() => navigate("/atsresults")}>ATS Results</li>
          <li onClick={handleLogout}>Logout</li>
        </ul>
      </aside>

      {/* Main Dashboard */}
      <div className="main-content">
        <nav className="top-navbar">
          <h1>HR Dashboard</h1>
          <div className="profile-section">
            <span className="profile-name">HR</span>
            <img
              src="https://cdn-icons-png.flaticon.com/512/3135/3135715.png"
              alt="profile"
              className="profile-pic"
            />
          </div>
        </nav>

        <div className="card-grid">
          {/* Upload JD */}
          <div className="card">
            <FaFileAlt className="card-icon" />
            <h3>Upload Job Description</h3>
            <p className="helper-text">Upload JD in PDF/DOCX format</p>
            <input type="file" onChange={handleJdChange} />
          </div>

          {/* Upload Resumes */}
          <div className="card">
            <FaFileUpload className="card-icon" />
            <h3>Upload Resumes</h3>
            <p className="helper-text">Upload multiple resumes</p>
            <input type="file" multiple onChange={handleResumeChange} />
            <button
              className="upload-btn"
              onClick={fetchRankingResults}
              disabled={loading}
            >
              {loading ? "Processing..." : "Upload & Rank"}
            </button>
          </div>

          {/* ATS Check */}
          <div className="card">
            <FaClipboardCheck className="card-icon" />
            <h3>ATS Friendly Check</h3>
            <p className="helper-text">Upload a resume to check ATS compliance</p>
            <input type="file" onChange={handleAtsChange} />
            <button
              className="upload-btn"
              onClick={fetchATSCheck}
              disabled={loading}
            >
              {loading ? "Checking..." : "Check ATS"}
            </button>
          </div>
        </div>

        {/* Footer */}
        <footer className="footer">
          © 2025 AI Resume Ranker | Powered by ML & NLP
        </footer>
      </div>
    </div>
  );
}

export default HRDashboard;
