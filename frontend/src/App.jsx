import { useState } from 'react'
import ReactMarkdown from 'react-markdown'
import './App.css'

const quickPrompts = [
  'Create a beginner workout plan',
  'How can I improve my posture?',
  'Suggest healthy meals for energy',
]

function App() {
  const [messages, setMessages] = useState([
    {
      id: 1,
      sender: 'assistant',
      text: 'Hi there! I can help with workout ideas, nutrition tips, and daily fitness habits.',
    },
  ])
  const [input, setInput] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState('')

  const handleSend = async (messageText = input) => {
    const text = messageText.trim()
    if (!text || isLoading) return

    setInput('')
    setError('')
    setMessages((prev) => [
      ...prev,
      { id: Date.now(), sender: 'user', text },
    ])
    setIsLoading(true)

    try {
      const response = await fetch('http://localhost:8000/api/chat', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({ message: text }),
      })

      const data = await response.json()

      if (!response.ok) {
        throw new Error(data.detail || 'Unable to get a response right now.')
      }

      setMessages((prev) => [
        ...prev,
        {
          id: Date.now() + 1,
          sender: 'assistant',
          text: data.response || 'Here is a quick tip to keep you moving.',
        },
      ])
    } catch (err) {
      setError(
        err instanceof Error
          ? err.message
          : 'Something went wrong while contacting the coach.'
      )
    } finally {
      setIsLoading(false)
    }
  }

  return (
    <div className="app-shell">
      <header className="top-header">
        <div className="brand">
          <div className="brand-icon">F</div>
          <div>
            <p className="eyebrow">Fitness companion</p>
            <h1>FitGeneie</h1>
          </div>
        </div>

        <nav className="nav-links">
          <a href="#coach">Coach</a>
          <a href="#insights">Insights</a>
          <a href="#footer">Support</a>
        </nav>
      </header>

      <main className="content-layout">
        <section className="hero-panel">
          <div>
            <p className="eyebrow">Daily guidance</p>
            <h2>Build healthy habits with confidence.</h2>
            <p className="hero-text">
              Get simple workout advice, nutrition ideas, and motivation tailored to your goals.
            </p>
            <div className="hero-actions">
              <button className="primary-btn" onClick={() => handleSend('Create a beginner workout plan')}>
                Start a plan
              </button>
              <button className="secondary-btn" onClick={() => handleSend('Give me a 5-minute mobility routine')}>
                Quick routine
              </button>
            </div>
          </div>
          <div className="hero-card">
            <span>Today</span>
            <strong>72% consistency</strong>
            <p>You're on track to hit your weekly goal.</p>
          </div>
        </section>

        <section className="main-grid">
          <aside className="insights-panel" id="insights">
            <div className="insight-card">
              <p>Hydration</p>
              <strong>2.1L</strong>
            </div>
            <div className="insight-card">
              <p>Sleep</p>
              <strong>7.8 hrs</strong>
            </div>
            <div className="insight-card">
              <p>Steps</p>
              <strong>8,420</strong>
            </div>
          </aside>

          <section className="chat-panel" id="coach">
            <div className="chat-header">
              <div>
                <p className="eyebrow">AI coach</p>
                <h3>Ask anything</h3>
              </div>
              <span className="status-pill">Online</span>
            </div>

            <div className="quick-prompts">
              {quickPrompts.map((prompt) => (
                <button key={prompt} onClick={() => handleSend(prompt)}>
                  {prompt}
                </button>
              ))}
            </div>

            <div className="messages">
              {messages.map((message) => (
                <div
                  key={message.id}
                  className={`message-row ${message.sender === 'user' ? 'user' : 'assistant'}`}
                >
                  <div className="message-bubble">
                    {message.sender === 'assistant' ? (
                      <ReactMarkdown>{message.text}</ReactMarkdown>
                    ) : (
                      message.text
                    )}
                  </div>
                </div>
              ))}
              {isLoading && (
                <div className="message-row assistant">
                  <div className="message-bubble typing">Thinking…</div>
                </div>
              )}
            </div>

            {error && <p className="error-text">{error}</p>}

            <form
              className="chat-input-row"
              onSubmit={(e) => {
                e.preventDefault()
                handleSend()
              }}
            >
              <input
                type="text"
                value={input}
                onChange={(e) => setInput(e.target.value)}
                placeholder="Ask for workouts, meals, or motivation..."
              />
              <button type="submit" disabled={isLoading}>
                {isLoading ? 'Sending...' : 'Send'}
              </button>
            </form>
          </section>
        </section>
      </main>

      <footer className="site-footer" id="footer">
        <p>© 2026 FitGeneie</p>
        <div>
          <a href="#">Privacy</a>
          <a href="#">Terms</a>
        </div>
      </footer>
    </div>
  )
}

export default App
