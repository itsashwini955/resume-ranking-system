// import { useNavigate } from "react-router-dom";
// import { FaUserPlus, FaClipboardList, FaUsersCog, FaSignOutAlt } from "react-icons/fa";
// import "./AdminDashboard.css";

// function AdminDashboard() {
//   const navigate = useNavigate();

//   const handleLogout = () => {
//     localStorage.removeItem("token");
//     navigate("/login");
//   };

//   const handleCreateHR = (e) => {
//     e.preventDefault();
//     alert("HR Account Created Successfully!");
//   };

//   const handleManageHR = () => {
//     alert("Redirecting to HR Account Management...");
//     // navigate("/manage-hr"); // add later
//   };

//   return (
//     <div className="admin-dashboard">
//       {/* Navbar */}
//       <nav className="navbar">
//         <h1 className="navbar-title">AI Resume Ranker</h1>
//         <button className="logout-btn" onClick={handleLogout}>
//           <FaSignOutAlt /> Logout
//         </button>
//       </nav>

//       {/* Dashboard Content */}
//       <div className="dashboard-content">
//         <h2 className="dashboard-heading">Admin Dashboard</h2>

//         <div className="card-container">
//           {/* Create HR Account */}
//           <div className="card">
//             <FaUserPlus className="card-icon" />
//             <h3>Create HR Account</h3>
//             <form onSubmit={handleCreateHR}>
//               <input type="text" placeholder="Jane Doe" required />
//               <input type="email" placeholder="jane.doe@company.com" required />
//               <button type="submit" className="create-btn">
//                 Create
//               </button>
//             </form>
//           </div>

//           {/* View Reports */}
//           <div className="card">
//             <FaClipboardList className="card-icon" />
//             <h3>View Reports</h3>
//             <p>
//               Generate detailed reports on system usage, resume processing, and HR activity.
//             </p>
//             <button className="report-btn">Generate Report</button>
//           </div>

//           {/* Manage HR Accounts */}
//           <div className="card">
//             <FaUsersCog className="card-icon" />
//             <h3>Manage HR Accounts</h3>
//             <p>View all HR accounts, reset passwords, or remove inactive users.</p>
//             <button className="create-btn" onClick={handleManageHR}>
//               Manage Accounts
//             </button>
//           </div>
//         </div>
//       </div>
//     </div>
//   );
// }

// export default AdminDashboard;


// import { useState } from "react";
// import { useNavigate } from "react-router-dom";
// import {
//   FaUserPlus,
//   FaClipboardList,
//   FaUsersCog,
//   FaSignOutAlt,
// } from "react-icons/fa";
// import "./AdminDashboard.css";

// function AdminDashboard() {
//   const navigate = useNavigate();

//   // State
//   const [hrList, setHrList] = useState([]);
//   const [report, setReport] = useState(null);
//   const [name, setName] = useState("");
//   const [email, setEmail] = useState("");

//   // Logout
//   const handleLogout = () => {
//     localStorage.removeItem("role");
//     navigate("/login");
//   };

//   // Create HR Account
//   const handleCreateHR = async (e) => {
//     e.preventDefault();
//     try {
//       const res = await fetch("http://127.0.0.1:5000/create_hr", {
//         method: "POST",
//         headers: { "Content-Type": "application/json" },
//         body: JSON.stringify({ name, email }),
//       });

//       const data = await res.json();
//       if (res.ok) {
//         alert("✅ HR Account Created Successfully!");
//         setName("");
//         setEmail("");
//       } else {
//         alert(data.error || "Failed to create HR.");
//       }
//     } catch (err) {
//       console.error(err);
//       alert("Server error while creating HR");
//     }
//   };

//   // List HR Accounts
//   const handleManageHR = async () => {
//     try {
//       const res = await fetch("http://127.0.0.1:5000/list_hr");
//       const data = await res.json();
//       setHrList(data);
//     } catch (err) {
//       console.error(err);
//       alert("Error fetching HR accounts");
//     }
//   };

//   // Generate Report
//   const handleGenerateReport = async () => {
//     try {
//       const res = await fetch("http://127.0.0.1:5000/generate_report");
//       const data = await res.json();
//       setReport(data);
//     } catch (err) {
//       console.error(err);
//       alert("Error generating report");
//     }
//   };

//   return (
//     <div className="admin-dashboard">
//       {/* Navbar */}
//       <nav className="navbar">
//         <h1 className="navbar-title">AI Resume Ranker</h1>
//         <button className="logout-btn" onClick={handleLogout}>
//           <FaSignOutAlt /> Logout
//         </button>
//       </nav>

//       {/* Dashboard Content */}
//       <div className="dashboard-content">
//         <h2 className="dashboard-heading">Admin Dashboard</h2>

//         <div className="card-container">
//           {/* Create HR Account */}
//           <div className="card">
//             <FaUserPlus className="card-icon" />
//             <h3>Create HR Account</h3>
//             <form onSubmit={handleCreateHR}>
//               <input
//                 type="text"
//                 placeholder="HR Name"
//                 value={name}
//                 onChange={(e) => setName(e.target.value)}
//                 required
//               />
//               <input
//                 type="email"
//                 placeholder="HR Email"
//                 value={email}
//                 onChange={(e) => setEmail(e.target.value)}
//                 required
//               />
//               <button type="submit" className="create-btn">
//                 Create
//               </button>
//             </form>
//           </div>

//           {/* View Reports */}
//           <div className="card">
//             <FaClipboardList className="card-icon" />
//             <h3>View Reports</h3>
//             <p>Generate detailed reports on usage and resume processing.</p>
//             <button className="report-btn" onClick={handleGenerateReport}>
//               Generate Report
//             </button>
//             {report && (
//               <div className="report-box">
//                 <p>Total HR Accounts: {report.total_hr_accounts}</p>
//                 <p>Total Resumes Uploaded: {report.total_resumes_uploaded}</p>
//                 <p>Total JDs Uploaded: {report.total_jds_uploaded}</p>
//               </div>
//             )}
//           </div>

//           {/* Manage HR Accounts */}
//           <div className="card">
//             <FaUsersCog className="card-icon" />
//             <h3>Manage HR Accounts</h3>
//             <p>View all HR accounts created in the system.</p>
//             <button className="create-btn" onClick={handleManageHR}>
//               Show Accounts
//             </button>
//             {hrList.length > 0 && (
//               <ul className="hr-list">
//                 {hrList.map((hr) => (
//                   <li key={hr.id}>
//                     👤 {hr.name} ({hr.email})
//                   </li>
//                 ))}
//               </ul>
//             )}
//           </div>
//         </div>
//       </div>
//     </div>
//   );
// }

// export default AdminDashboard;

import { useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  FaUserPlus,
  FaClipboardList,
  FaUsersCog,
  FaSignOutAlt,
  FaTrash,
  FaEdit,
  FaSave,
  FaTimes,
} from "react-icons/fa";
import "./AdminDashboard.css";

function AdminDashboard() {
  const navigate = useNavigate();

  // States
  const [hrList, setHrList] = useState([]);
  const [report, setReport] = useState(null);
  const [loading, setLoading] = useState(false);

  // Form states
  const [name, setName] = useState("");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");

  // Edit mode
  const [editId, setEditId] = useState(null);
  const [editName, setEditName] = useState("");
  const [editEmail, setEditEmail] = useState("");

  // Logout
  const handleLogout = () => {
    localStorage.removeItem("role");
    navigate("/login");
  };

  // Create HR Account
  const handleCreateHR = async (e) => {
    e.preventDefault();
    if (!name || !email || !password) {
      alert("⚠️ Please fill all fields");
      return;
    }

    try {
      setLoading(true);
      const res = await fetch("http://127.0.0.1:5000/create_hr", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name, email, password }),
      });

      const data = await res.json();
      if (res.ok) {
        alert("✅ HR Account Created Successfully!");
        setName("");
        setEmail("");
        setPassword("");
        handleManageHR(); // refresh list
      } else {
        alert(data.error || "❌ Failed to create HR.");
      }
    } catch (err) {
      console.error(err);
      alert("⚠️ Server error while creating HR");
    } finally {
      setLoading(false);
    }
  };

  // List HR Accounts
  const handleManageHR = async () => {
    try {
      setLoading(true);
      const res = await fetch("http://127.0.0.1:5000/list_hr");
      const data = await res.json();
      setHrList(data);
    } catch (err) {
      console.error(err);
      alert("⚠️ Error fetching HR accounts");
    } finally {
      setLoading(false);
    }
  };

  // Delete HR
  const handleDeleteHR = async (id) => {
    if (!window.confirm("Are you sure you want to delete this HR account?")) return;

    try {
      setLoading(true);
      const res = await fetch(`http://127.0.0.1:5000/delete_hr/${id}`, {
        method: "DELETE",
      });

      if (res.ok) {
        alert("🗑️ HR Account Deleted");
        setHrList(hrList.filter((hr) => hr.id !== id));
      } else {
        alert("❌ Failed to delete HR.");
      }
    } catch (err) {
      console.error(err);
      alert("⚠️ Server error while deleting HR");
    } finally {
      setLoading(false);
    }
  };

  // Start editing HR
  const handleEditHR = (hr) => {
    setEditId(hr.id);
    setEditName(hr.name);
    setEditEmail(hr.email);
  };

  // Save updated HR
  const handleSaveEdit = async () => {
    if (!editName || !editEmail) {
      alert("⚠️ Please fill fields");
      return;
    }

    try {
      setLoading(true);
      const res = await fetch(`http://127.0.0.1:5000/update_hr/${editId}`, {
        method: "PUT",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ name: editName, email: editEmail }),
      });

      if (res.ok) {
        alert("✅ HR Account Updated");
        setHrList(
          hrList.map((hr) =>
            hr.id === editId ? { ...hr, name: editName, email: editEmail } : hr
          )
        );
        setEditId(null);
        setEditName("");
        setEditEmail("");
      } else {
        alert("❌ Failed to update HR.");
      }
    } catch (err) {
      console.error(err);
      alert("⚠️ Server error while updating HR");
    } finally {
      setLoading(false);
    }
  };

  // Cancel edit
  const handleCancelEdit = () => {
    setEditId(null);
    setEditName("");
    setEditEmail("");
  };

  // Generate Report
  const handleGenerateReport = async () => {
    try {
      setLoading(true);
      const res = await fetch("http://127.0.0.1:5000/generate_report");
      const data = await res.json();
      setReport(data);
    } catch (err) {
      console.error(err);
      alert("⚠️ Error generating report");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="admin-dashboard">
      {/* Navbar */}
      <nav className="navbar">
        <h1 className="navbar-title">AI Resume Ranker</h1>
        <button className="logout-btn" onClick={handleLogout}>
          <FaSignOutAlt /> Logout
        </button>
      </nav>

      {/* Dashboard Content */}
      <div className="dashboard-content">
        <h2 className="dashboard-heading">Admin Dashboard</h2>

        {loading && <p className="loading-msg">⏳ Processing...</p>}

        <div className="card-container">
          {/* Create HR Account */}
          <div className="card">
            <FaUserPlus className="card-icon" />
            <h3>Create HR Account</h3>
            <form onSubmit={handleCreateHR}>
              <input
                type="text"
                placeholder="HR Name"
                value={name}
                onChange={(e) => setName(e.target.value)}
                required
              />
              <input
                type="email"
                placeholder="HR Email"
                value={email}
                onChange={(e) => setEmail(e.target.value)}
                required
              />
              <input
                type="password"
                placeholder="HR Password"
                value={password}
                onChange={(e) => setPassword(e.target.value)}
                required
              />
              <button type="submit" className="create-btn" disabled={loading}>
                {loading ? "Creating..." : "Create"}
              </button>
            </form>
          </div>

          {/* View Reports */}
          <div className="card">
            <FaClipboardList className="card-icon" />
            <h3>View Reports</h3>
            <p>Generate detailed reports on usage and resume processing.</p>
            <button
              className="report-btn"
              onClick={handleGenerateReport}
              disabled={loading}
            >
              {loading ? "Generating..." : "Generate Report"}
            </button>
            {report && (
              <div className="report-box">
                <p>📊 Total HR Accounts: {report.total_hr_accounts}</p>
                <p>📄 Total Resumes Uploaded: {report.total_resumes_uploaded}</p>
                <p>📝 Total JDs Uploaded: {report.total_jds_uploaded}</p>
              </div>
            )}
          </div>

          {/* Manage HR Accounts */}
          <div className="card">
            <FaUsersCog className="card-icon" />
            <h3>Manage HR Accounts</h3>
            <p>View, edit, or delete HR accounts.</p>
            <button
              className="create-btn"
              onClick={handleManageHR}
              disabled={loading}
            >
              {loading ? "Loading..." : "Show Accounts"}
            </button>

            {hrList.length > 0 && (
              <ul className="hr-list">
                {hrList.map((hr) => (
                  <li key={hr.id}>
                    {editId === hr.id ? (
                      <>
                        ✏️{" "}
                        <input
                          type="text"
                          value={editName}
                          onChange={(e) => setEditName(e.target.value)}
                        />
                        <input
                          type="email"
                          value={editEmail}
                          onChange={(e) => setEditEmail(e.target.value)}
                        />
                        <button
                          className="save-btn"
                          onClick={handleSaveEdit}
                          disabled={loading}
                        >
                          <FaSave /> Save
                        </button>
                        <button
                          className="cancel-btn"
                          onClick={handleCancelEdit}
                        >
                          <FaTimes /> Cancel
                        </button>
                      </>
                    ) : (
                      <>
                        👤 <strong>{hr.name}</strong> ({hr.email})
                        <button
                          className="edit-btn"
                          onClick={() => handleEditHR(hr)}
                        >
                          <FaEdit /> Edit
                        </button>
                        <button
                          className="delete-btn"
                          onClick={() => handleDeleteHR(hr.id)}
                        >
                          <FaTrash /> Delete
                        </button>
                      </>
                    )}
                  </li>
                ))}
              </ul>
            )}
          </div>
        </div>
      </div>
    </div>
  );
}

export default AdminDashboard;
