import { useState, useEffect } from "react";
import axios from "axios";

// Add CSS animations
const styles = `
@keyframes fadeIn {
  from { opacity: 0; transform: translateY(10px); }
  to { opacity: 1; transform: translateY(0); }
}
@keyframes pulse {
  0% { transform: scale(1); }
  50% { transform: scale(1.1); }
  100% { transform: scale(1); }
}
@keyframes float {
  0% { transform: translateY(0px); }
  50% { transform: translateY(-5px); }
  100% { transform: translateY(0px); }
}
`;

function App() {
  // Add styles to document
  useEffect(() => {
    const styleSheet = document.createElement("style");
    styleSheet.type = "text/css";
    styleSheet.innerText = styles;
    document.head.appendChild(styleSheet);
    
    return () => {
      document.head.removeChild(styleSheet);
    };
  }, []);
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [isLoading, setIsLoading] = useState(false);
  const [chatHistory, setChatHistory] = useState([]);

  const askQuestion = async () => {
    if (!question.trim()) return;
    
    setIsLoading(true);
    
    try {
      const res = await axios.post("http://localhost:5000/ask", {
        question: question
      });

      const newEntry = {
        id: Date.now(),
        question: question,
        answer: res.data.answer
      };
      
      setChatHistory(prev => [newEntry, ...prev]);
      setAnswer(res.data.answer);
    } catch (error) {
      const errorEntry = {
        id: Date.now(),
        question: question,
        answer: "Error occurred while processing your request. Please try again."
      };
      
      setChatHistory(prev => [errorEntry, ...prev]);
      setAnswer("Error occurred while processing your request. Please try again.");
    } finally {
      setIsLoading(false);
      setQuestion("");
    }
  };

  const handleSubmit = (e) => {
    e.preventDefault();
    askQuestion();
  };

  return (
    <div style={{
      minHeight: "100vh",
      background: "linear-gradient(135deg, #667eea 0%, #764ba2 100%)",
      fontFamily: "'Segoe UI', Tahoma, Geneva, Verdana, sans-serif",
      padding: "0",
      margin: "0"
    }}>
      <div style={{
        maxWidth: "100%",
        height: "100vh",
        margin: "0",
        backgroundColor: "rgba(255, 255, 255, 0.95)",
        borderRadius: "0",
        boxShadow: "none",
        overflow: "hidden",
        display: "flex",
        flexDirection: "column"
      }}>
        {/* Header */}
        <div style={{
          background: "linear-gradient(135deg, #4CAF50, #45a049)",
          color: "white",
          padding: "20px",
          textAlign: "center",
          boxShadow: "0 4px 12px rgba(0, 0, 0, 0.1)"
        }}>
          <h1 style={{ margin: 0, fontSize: "2.5rem", fontWeight: "bold", textShadow: "2px 2px 4px rgba(0, 0, 0, 0.3)" }}>🌸 मराठी संगणक (Marathi Sanganak)</h1>
          <p style={{ margin: "10px 0 0 0", opacity: 0.9, fontSize: "1.1rem" }}>Ask questions in English, get answers in Marathi • Powered by AI</p>
        </div>

        {/* Chat History */}
        <div style={{
          flex: 1,
          overflowY: "auto",
          padding: "20px",
          backgroundColor: "#f9f9f9",
          minHeight: 0
        }}>
          {chatHistory.length === 0 ? (
            <div style={{
              textAlign: "center",
              color: "#666",
              fontStyle: "italic",
              padding: "40px 20px",
              height: "100%",
              display: "flex",
              flexDirection: "column",
              justifyContent: "center",
              alignItems: "center"
            }}>
              <div style={{ fontSize: "4rem", marginBottom: "20px" }}>💬</div>
              <p style={{ fontSize: "1.5rem", fontWeight: "bold", color: "#555", marginBottom: "10px" }}>Welcome to मराठी संगणक!</p>
              <p>No conversations yet. Start by asking a question!</p>
              <div style={{ marginTop: "30px", fontSize: "1rem", maxWidth: "600px" }}>
                <p><strong>Try asking:</strong></p>
                <div style={{ display: "grid", gridTemplateColumns: "repeat(auto-fit, minmax(200px, 1fr))", gap: "10px", marginTop: "15px" }}>
                  <div style={{ padding: "10px", backgroundColor: "#e8f5e8", borderRadius: "8px", border: "1px solid #c8e6c8" }}>"Who is Shivaji Maharaj?"</div>
                  <div style={{ padding: "10px", backgroundColor: "#e8f5e8", borderRadius: "8px", border: "1px solid #c8e6c8" }}>"What is cricket?"</div>
                  <div style={{ padding: "10px", backgroundColor: "#e8f5e8", borderRadius: "8px", border: "1px solid #c8e6c8" }}>"Run score by virat kohali in ODI cricket"</div>
                  <div style={{ padding: "10px", backgroundColor: "#e8f5e8", borderRadius: "8px", border: "1px solid #c8e6c8" }}>"Tell me about Maratha Empire"</div>
                </div>
              </div>
            </div>
          ) : (
            <div style={{ display: "flex", flexDirection: "column-reverse" }}>
              {chatHistory.map((entry) => (
                <div key={entry.id} style={{ marginBottom: "15px", animation: "fadeIn 0.3s ease-in" }}>
                  <div style={{
                    backgroundColor: "#e3f2fd",
                    padding: "15px",
                    borderRadius: "12px 12px 12px 0",
                    marginBottom: "8px",
                    borderLeft: "4px solid #2196F3",
                    boxShadow: "0 2px 4px rgba(0,0,0,0.1)"
                  }}>
                    <div style={{ fontWeight: "bold", color: "#0d47a1", fontSize: "0.9rem", marginBottom: "5px" }}>👤 You:</div>
                    <div style={{ lineHeight: "1.5" }}>{entry.question}</div>
                  </div>
                  <div style={{
                    backgroundColor: "#f1f8e9",
                    padding: "15px",
                    borderRadius: "12px 12px 0 12px",
                    borderLeft: "4px solid #689f38",
                    boxShadow: "0 2px 4px rgba(0,0,0,0.1)"
                  }}>
                    <div style={{ fontWeight: "bold", color: "#33691e", fontSize: "0.9rem", marginBottom: "5px" }}>🤖 मराठी संगणक:</div>
                    <div style={{ lineHeight: "1.6", color: "#2e2e2e" }}>{entry.answer}</div>
                  </div>
                </div>
              ))}
            </div>
          )}
        </div>

        {/* Input Area */}
        <div style={{
          padding: "20px",
          borderTop: "1px solid #e0e0e0",
          backgroundColor: "#ffffff",
          boxShadow: "0 -2px 10px rgba(0, 0, 0, 0.05)"
        }}>
          <form onSubmit={handleSubmit} style={{ display: "flex", gap: "15px", alignItems: "center" }}>
            <div style={{ flex: 1, position: "relative" }}>
              <input 
                value={question}
                onChange={(e) => setQuestion(e.target.value)}
                placeholder="Ask in English... (e.g., 'Who is Shivaji Maharaj?', 'What is cricket?', 'Run score by virat kohali in ODI cricket')"
                style={{
                  width: "100%",
                  padding: "16px 20px",
                  border: "2px solid #e0e0e0",
                  borderRadius: "50px",
                  fontSize: "16px",
                  outline: "none",
                  transition: "border-color 0.3s ease, box-shadow 0.3s ease",
                  paddingRight: "50px"
                }}
                onFocus={(e) => {
                  e.target.style.borderColor = "#4CAF50";
                  e.target.style.boxShadow = "0 0 0 3px rgba(76, 175, 80, 0.2)";
                }}
                onBlur={(e) => {
                  e.target.style.borderColor = "#e0e0e0";
                  e.target.style.boxShadow = "none";
                }}
                disabled={isLoading}
              />
              <div style={{
                position: "absolute",
                right: "15px",
                top: "50%",
                transform: "translateY(-50%)",
                color: "#999",
                fontSize: "14px"
              }}>
                💬
              </div>
            </div>
            <button 
              type="submit"
              style={{
                padding: "16px 32px",
                backgroundColor: "#4CAF50",
                color: "white",
                border: "none",
                borderRadius: "50px",
                cursor: isLoading ? "not-allowed" : "pointer",
                fontSize: "16px",
                fontWeight: "bold",
                boxShadow: "0 4px 12px rgba(76, 175, 80, 0.3)",
                transition: "all 0.3s ease",
                minWidth: "100px"
              }}
              onMouseEnter={(e) => {
                e.target.style.backgroundColor = "#45a049";
                e.target.style.transform = "translateY(-2px)";
                e.target.style.boxShadow = "0 6px 16px rgba(76, 175, 80, 0.4)";
              }}
              onMouseLeave={(e) => {
                e.target.style.backgroundColor = "#4CAF50";
                e.target.style.transform = "translateY(0)";
                e.target.style.boxShadow = "0 4px 12px rgba(76, 175, 80, 0.3)";
              }}
              disabled={isLoading}
            >
              {isLoading ? "🤔 Asking..." : "🚀 Ask"}
            </button>
          </form>
          
          {isLoading && (
            <div style={{
              textAlign: "center",
              marginTop: "15px",
              color: "#666",
              fontSize: "14px",
              display: "flex",
              alignItems: "center",
              justifyContent: "center",
              gap: "8px"
            }}>
              <div style={{ display: "inline-block", animation: "pulse 1.5s infinite" }}>⏳</div> Processing your question...
            </div>
          )}
        </div>
      </div>
  </div>
  );
}

export default App;
