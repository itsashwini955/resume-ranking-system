import { useEffect, useState } from "react";
import { useNavigate } from "react-router-dom";
import "./ATSResults.css";

function ATSCheckResults() {
  const navigate = useNavigate();
  const [atsResults, setAtsResults] = useState(null);

  useEffect(() => {
    const stored = localStorage.getItem("atsResults");
    if (stored) {
      setAtsResults(JSON.parse(stored));
    }
  }, []);

  if (!atsResults) {
    return (
      <div className="ats-wrapper">
        <p>No ATS results found. Please upload a resume.</p>
      </div>
    );
  }

  return (
    <div className="ats-wrapper">
      {/* Sidebar */}
      <aside className="ats-sidebar">
        <h2 className="ats-logo">AI Ranker</h2>
        <ul className="ats-sidebar-menu">
          <li onClick={() => navigate("/hr")}>Dashboard</li>
          <li onClick={() => navigate("/results")}>Rank Results</li>
          <li className="active">ATS Check</li>
        </ul>
      </aside>

      {/* Main Content */}
      <div className="ats-main-content">
        <nav className="ats-top-navbar">
          <h1>ATS Compliance Results</h1>
        </nav>

        <div className="ats-container">
          {/* ATS Score */}
          <div className="ats-score-card">
            <h3>ATS Score</h3>
            <div className="ats-score-circle">{atsResults.ats_score}%</div>
          </div>

          {/* Missing Sections */}
          <div className="ats-card">
            <h3>Missing Sections</h3>
            {atsResults.missing_sections.length > 0 ? (
              <div className="ats-tags">
                {atsResults.missing_sections.map((sec, i) => (
                  <span key={i} className="ats-tag missing">
                    {sec}
                  </span>
                ))}
              </div>
            ) : (
              <p className="ats-success">All required sections are present ✅</p>
            )}
          </div>

          {/* Formatting Issues */}
          <div className="ats-card">
            <h3>Formatting Issues</h3>
            {atsResults.formatting_issues.length > 0 ? (
              <ul>
                {atsResults.formatting_issues.map((issue, i) => (
                  <li key={i} className="ats-issue">
                    ⚠ {issue}
                  </li>
                ))}
              </ul>
            ) : (
              <p className="ats-success">No formatting issues detected 🎉</p>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

export default ATSCheckResults;
