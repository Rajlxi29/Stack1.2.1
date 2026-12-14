import "./Repository.css"
import {useNavigate} from "react-router-dom"

function Repository(){
    const navigate = useNavigate();
    const repository = {
       name: "Codebase-Engineering-Graph",
        description:
        "An intelligent codebase analysis system using Knowledge Graphs and Graph RAG.",
        language: "Python",
        type: "Graph RAG",
        stars: 12,
        branches: 3,
        files: 145,
        status: "Analyzed"
    };

    return (
        <div className="repository-page">

        {/* Header */}
        <header className="repository-header">

            <div>
            <h1>Repository Details</h1>
            <p>Explore your repository information and analysis.</p>
            </div>

            <button
            className="back-btn"
            onClick={() => navigate("/")}
            >
            ← Back to Home
            </button>

        </header>

        {/* Repository Overview */}
        <section className="repository-overview">

            <div className="repository-title">

            <div className="repository-icon">
                GH
            </div>

            <div>
                <h2>{repository.name}</h2>
                <p>{repository.description}</p>
            </div>

            </div>

            <span className="analysis-status">
            ● {repository.status}
            </span>

        </section>

        {/* Repository Information */}
        <section className="repository-stats">

            <div className="stat-card">
            <p>Language</p>
            <h3>{repository.language}</h3>
            </div>

            <div className="stat-card">
            <p>Project Type</p>
            <h3>{repository.type}</h3>
            </div>

            <div className="stat-card">
            <p>Stars</p>
            <h3>{repository.stars}</h3>
            </div>

            <div className="stat-card">
            <p>Branches</p>
            <h3>{repository.branches}</h3>
            </div>

            <div className="stat-card">
            <p>Total Files</p>
            <h3>{repository.files}</h3>
            </div>

        </section>

        {/* Analysis Section */}
        <section className="repository-analysis">

            <h2>Graph RAG Analysis</h2>

            <div className="analysis-card">
            <div>
                <h3>Codebase Analysis</h3>
                <p>
                Analyze classes, functions, imports and dependencies
                present in your repository.
                </p>
            </div>

            <span className="analysis-tag">
                {repository.status}
            </span>
            </div>

            <div className="analysis-card">
            <div>
                <h3>Knowledge Graph</h3>
                <p>
                Explore relationships between files, classes,
                functions and dependencies.
                </p>
            </div>

            <button className="view-btn">
                View Graph
            </button>
            </div>

            <div className="analysis-card">
            <div>
                <h3>Repository Query</h3>
                <p>
                Ask questions about the repository using
                context-aware Graph RAG retrieval.
                </p>
            </div>

            <button
                className="view-btn"
                onClick={() => navigate("/")}
            >
                Open Chat
            </button>
            </div>

        </section>

        </div>

    );
}

export default Repository