// import { useNavigate } from "react-router-dom";
// import "./App.css";

// function App() {
//   const navigate = useNavigate();

//   return (
//     <div className="home-container">
//       <h1 className="home-title">AI Resume Ranker</h1>
//       <p className="home-subtitle">
//         Smart Resume Filtering using Machine Learning & NLP
//       </p>
//       <button className="home-button" onClick={() => navigate("/login")}>
//         Get Started
//       </button>
//     </div>
//   );
// }

// export default App;

import { useNavigate } from "react-router-dom";
import { FaClipboardList, FaUserShield, FaCheckCircle } from "react-icons/fa"; 
import "./App.css";

function App() {
  const navigate = useNavigate();

  return (
    <div className="home-container">
      <div className="home-content">
        <h1 className="home-title">AI Resume Ranker</h1>
        <p className="home-subtitle">
          Smart Resume Filtering powered by Machine Learning & NLP
        </p>

        <div className="features">
          <div className="feature-card">
            <FaClipboardList className="feature-icon" />
            <h3>Resume Ranking</h3>
            <p>Rank resumes based on job descriptions with AI precision.</p>
          </div>
          <div className="feature-card">
            <FaCheckCircle className="feature-icon" />
            <h3>ATS Friendly Check</h3>
            <p>Ensure resumes pass Applicant Tracking System (ATS) filters.</p>
          </div>
          <div className="feature-card">
            <FaUserShield className="feature-icon" />
            <h3>HR/Admin Access</h3>
            <p>Secure dashboard access for HR managers and admins.</p>
          </div>
        </div>

        <button className="home-button" onClick={() => navigate("/login")}>
          Get Started →
        </button>
      </div>
    </div>
  );
}

export default App;



