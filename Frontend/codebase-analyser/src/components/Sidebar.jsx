import "./Sidebar.css";
import { useNavigate } from "react-router-dom";

function Sidebar({ repositories, selectedRepo, setSelectedRepo }) {
    const navigate = useNavigate()
  return (
    <aside className="sidebar">

      <h3>Repositories</h3>

      <button className="add-repo-btn">
        + Add Repository
      </button>

      {/* Repository List */}
      <div className="repository-list">
        {repositories.map((repo) => (
          <div
            key={repo.name}
            className={`repo-item ${
              selectedRepo === repo.name ? "active" : ""
            }`}
            onClick={() => setSelectedRepo(repo.name)}
          >
            <div className="repo-icon">GH</div>

            <div className="repo-info">
              <h4>{repo.name}</h4>
              <p>
                {repo.language} • {repo.type}
              </p>
            </div>

            <span className="repo-status"></span>
          </div>
        ))}
      </div>

      {/* Navigation */}
      <div className="sidebar-navigation">
        <div className="nav-item selected">
          <span>⌂</span> Home
        </div>

        <div className="nav-item" onClick={()=>navigate("/repository")}>
          <span>▤</span> Repository Details
        </div>
      </div>

      {/* Footer */}
      <div className="sidebar-footer">
        <span>⚡</span>

        <div>
          <p>Powered by</p>
          <strong>Graph RAG</strong>
          <small>
            Search your codebase with intelligent context.
          </small>
        </div>
      </div>

    </aside>
  );
}

export default Sidebar;
