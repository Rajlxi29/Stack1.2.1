import { useState } from "react"
import Navbar from "../components/Navbar"
import "./Home.css"
import Sidebar from "../components/Sidebar";
import ChatWindow from "../components/ChatWindow";

function Home(){
    const [query, setQuery] = useState("");
    const [selectedRepo, setSelectedRepo] = useState("Codebase-analysis");
    const [messages, setMessage] = useState([]);

    const repositories = [
    {
        name: "Swasthya-mitra",
        language: "Java",
        type: "SpringBoot"
    },
    {
        name: "Stock-monitoring",
        language: "Python",
        type: "AgenticAI"
    }];

    const handleSend = () => {
        if(!query.trim) return

        setMessage((prev) => [
            prev, {role: "user", "query": query}
        ])

        setQuery("")
    };
    
    return (
    <>
    <Navbar />
      <div className="app-container">
      <div className="main-layout"> 

        <Sidebar
          repositories={repositories}
          selectedRepo={selectedRepo}
          setSelectedRepo={setSelectedRepo}
        />

        {/* Main content */}
        <main className="content-area">

          {/*Welcome section */}
          <section className="welcome-section">
            <div className="welcome-icon">&lt;/&gt;</div>

            <h1>
              Welcome to <span>Codebase Graph</span>
            </h1>

            <p>
              Ask questions about your codebase and get accurate,
              context-aware answers powered by Graph RAG.
            </p>

            <div className="feature-cards">
              <div className="feature-card">
                <span>⌕</span>
                <div>
                  <h3>Explore Code</h3>
                  <p>Understand your codebase with natural language.</p>
                </div>
              </div>

              <div className="feature-card">
                <span>⌘</span>
                <div>
                  <h3>Graph-Powered</h3>
                  <p>Explore code structure and dependencies.</p>
                </div>
              </div>

              <div className="feature-card">
                <span>ϟ</span>
                <div>
                  <h3>Accurate Answers</h3>
                  <p>Get grounded responses from your repository.</p>
                </div>
              </div>
            </div>
          </section>

          <ChatWindow
            messages={messages}
            query={query}
            setQuery={setQuery}
            handleSend={handleSend}
            selectedRepo={selectedRepo}
          />

        </main> 
      </div>
      </div> 
    </>
    );

}

export default Home;
