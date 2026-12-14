import "./ChatInput.css";

function ChatInput({ query, setQuery, handleSend, selectedRepo }) {
  return (
    <div className="chat-input-container">

      <input
        type="text"
        placeholder={`Ask a question about ${selectedRepo}...`}
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        onKeyDown={(e) => {
          if (e.key === "Enter") {
            handleSend();
          }
        }}
      />

      <button
        onClick={handleSend}
        disabled={!query.trim()}
      >
        ➤
      </button>

    </div>
  );
}

export default ChatInput;
