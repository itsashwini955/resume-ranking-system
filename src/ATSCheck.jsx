import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import "./ATSCheckResults.css";

function ATSCheckResults() {
  const navigate = useNavigate();
  const [atsResult, setAtsResult] = useState(null);

  useEffect(() => {
    const storedResult = localStorage.getItem("atsResult");
    if (storedResult) {
      setAtsResult(JSON.parse(storedResult));
    }
  }, []);

  return (
    <div className="results-wrapper">
      {/* Sidebar */}
      <aside className="sidebar">
        <h2 className="logo">AI Ranker</h2>
        <ul className="sidebar-menu">
          <li onClick={() => navigate("/hr")}>Dashboard</li>
          <li onClick={() => navigate("/results")}>Results</li>
          <li className="active">ATS Results</li>
          <li onClick={() => navigate("/login")}>Logout</li>
        </ul>
      </aside>

      {/* Main */}
      <div className="main-content">
        <nav className="top-navbar">
          <h1>ATS Compliance Results</h1>
          <div className="profile-section">
            <span className="profile-name">HR Admin</span>
            <img
              src="https://cdn-icons-png.flaticon.com/512/3135/3135715.png"
              alt="profile"
              className="profile-pic"
            />
          </div>
        </nav>

        <div className="ats-results-container">
          {!atsResult ? (
            <p>No ATS check results found. Please upload a resume in the dashboard.</p>
          ) : (
            <div className="ats-card">
              <h2>{atsResult.filename}</h2>
              <p><strong>Score:</strong> {atsResult.score}%</p>
              <p><strong>Issues:</strong></p>
              <ul>
                {atsResult.issues.length > 0 ? (
                  atsResult.issues.map((issue, index) => (
                    <li key={index} className="issue">{issue}</li>
                  ))
                ) : (
                  <li className="no-issues">No major ATS issues detected ✅</li>
                )}
              </ul>
            </div>
          )}
        </div>
      </div>
    </div>
  );
}

export default ATSCheckResults;
