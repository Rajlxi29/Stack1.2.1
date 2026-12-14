import ChatInput from "./ChatInput";
import "./ChatWindow.css";
import Message from "./Message";

function ChatWindow({
  messages,
  query,
  setQuery,
  handleSend,
  selectedRepo
}) {
  return (
    <section className="chat-container">

      {/* Chat Messages */}
      <div className="chat-messages">

        {messages.length === 0 ? (
          <div className="welcome-message">

            <div className="bot-avatar">AI</div>

            <div className="message-bubble">
              <strong>
                Hello! How can I help you today?
              </strong>

              <p>
                You can ask about files, functions, dependencies
                or anything related to your repository.
              </p>
            </div>

          </div>
        ) : (

          messages.map((message, index) => (
            <Message
                key={index}
                role={message.role}
                content={message.content}
            />
          ))

        )}

      </div>

      {/* Chat Input */}
      <ChatInput
        query={query}
        setQuery={setQuery}
        handleSend={handleSend}
        selectedRepo={selectedRepo}
      />

    </section>
  );
}

export default ChatWindow;
