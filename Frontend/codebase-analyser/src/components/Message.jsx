
import "./Message.css";

function Message({ role, content }) {
  const isUser = role === "user";

  return (
    <div className={`message-row ${isUser ? "user" : "assistant"}`}>

      {!isUser && (
        <div className="message-avatar">
          AI
        </div>
      )}

      <div className="message-bubble">
        {content}
      </div>

      {isUser && (
        <div className="user-avatar">
          N
        </div>
      )}

    </div>
  );
}

export default Message;
