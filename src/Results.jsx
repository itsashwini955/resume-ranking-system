import { useState, useEffect } from "react";
import { useNavigate } from "react-router-dom";
import "./Results.css";

function Results() {
  const navigate = useNavigate();
  const [results, setResults] = useState([]);
  const [activeIndex, setActiveIndex] = useState(null);

  useEffect(() => {
    const storedResults = localStorage.getItem("rankResults");
    if (storedResults) {
      setResults(JSON.parse(storedResults));
    }
  }, []);

  const toggleDropdown = (index) => {
    setActiveIndex(activeIndex === index ? null : index);
  };

  const downloadCSV = () => {
    const headers = ["Rank", "Score", "Matching Skills", "Missing Skills"];
    const rows = results.map((res) => [
      res.rank,
      res.score,
      res.matching_skills.join(", "),
      res.missing_skills.join(", "),
    ]);
    const csvContent =
      "data:text/csv;charset=utf-8," +
      [headers.join(","), ...rows.map((r) => r.join(","))].join("\n");
    const link = document.createElement("a");
    link.setAttribute("href", csvContent);
    link.setAttribute("download", "resume_results.csv");
    link.click();
  };

  const downloadPDF = () => {
    window.print();
  };

  return (
    <div className="results-wrapper">
      {/* Sidebar */}
      <aside className="sidebar">
        <h2 className="logo">AI Ranker</h2>
        <ul className="sidebar-menu">
          <li onClick={() => navigate("/hr")}>Dashboard</li>
          <li className="active">Results</li>
          <li onClick={() => navigate("/login")}>Logout</li>
        </ul>
      </aside>

      {/* Main */}
      <div className="main-content">
        <nav className="top-navbar">
          <h1>Ranking Results</h1>
          <div className="profile-section">
            <span className="profile-name">HR Admin</span>
            <img
                 src="https://cdn-icons-png.flaticon.com/512/3135/3135715.png"
                 alt="profile"
                 className="profile-pic"
          />
          </div>
        </nav>

        <div className="download-buttons">
          <button onClick={downloadCSV}>Download CSV</button>
          <button onClick={downloadPDF}>Download PDF</button>
        </div>

        {/* Results */}
        <div className="results-container">
          {results.length === 0 ? (
            <p>No results found. Go to Dashboard and upload resumes.</p>
          ) : (
            results.map((res, index) => (
              <div key={index} className="dropdown-card">
                {/* Header */}
                <div
                  className="dropdown-header"
                  onClick={() => toggleDropdown(index)}
                >
                  <div className="rank-badge">#{res.rank}</div>
                  <h3>{res.name}</h3>

                  <div
                    className={`score-circle ${
                      res.score >= 50 ? "score-green" : "score-red"
                    }`}
                  >
                    {res.score}%
                  </div>
                  <span className="dropdown-icon">
                    {activeIndex === index ? "▲" : "▼"}
                  </span>
                </div>

                {/* Body */}
                {activeIndex === index && (
                  <div className="dropdown-body">
                    <p className="summary">{res.summary}</p>
                    <div className="skills-row">
                      <div>
                        <strong>Matching Skills:</strong>
                        <div className="skill-tags">
                          {res.matching_skills.length > 0 ? (
                            res.matching_skills.map((skill, i) => (
                              <span key={i} className="skill-tag match">
                                {skill}
                              </span>
                            ))
                          ) : (
                            <span className="skill-tag missing">
                              None
                            </span>
                          )}
                        </div>
                      </div>
                      <div>
                        <strong>Missing Skills:</strong>
                        <div className="skill-tags">
                          {res.missing_skills.length > 0 ? (
                            res.missing_skills.map((skill, i) => (
                              <span key={i} className="skill-tag missing">
                                {skill}
                              </span>
                            ))
                          ) : (
                            <span className="skill-tag match">
                              None
                            </span>
                          )}
                        </div>
                      </div>
                    </div>
                  </div>
                )}
              </div>
            ))
          )}
        </div>
      </div>
    </div>
  );
}

export default Results;


