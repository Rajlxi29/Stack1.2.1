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

    const handleSend = async () => {
        if(!query.trim()) return

        const userQuery = query
        console.log("Got the query")

        setMessage((prev) => [
            prev, {role: "user", "query": query}
        ])

        setQuery("")

        try{
          console.log("fetching the repository")
          const response = await fetch(
            "http://127.0.0.1:8000/repositories/query",
            {
            method:"POST",
            headers:{"Content-Type": "application/json"},
            body: JSON.stringify({
              query: userQuery,
              repository_id: "Swasthya-mitra"
            })
            },
            console.log("fetched the repository")
          );

           if(!response.ok){
            console.log("API_ERROR", data)
            throw new Error(data.detail || "Query Failed")
          }

          const rawresponse = response.text

          console.log("Status", response.status)
          console.log("Response", rawresponse)
          console.log("Headers", [...response.headers.entries()])
          
          const data = await response.json()

         

          setMessage(prev => [
            ...prev, {role: "assistant", content: data.result}
          ]);

        }catch(error){
          setMessage(prev => [
            ...prev, {role: "assistant", content: error.message}
          ])
        }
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
