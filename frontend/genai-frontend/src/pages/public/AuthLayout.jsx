import GenAIIllustration from '../../components/GenAIIllustration.jsx'
import PublicNavbar from './PublicNavbar.jsx'

function AuthLayout({ children }) {
  return (
    <>
      <PublicNavbar />
      <main className="page-shell auth-shell">
        <section className="welcome-panel" aria-label="About AI Tutor">
          <div className="welcome-content">
            <div className="welcome-copy">
              <p className="eyebrow"><span /> GENERATIVE AI · GUIDED LEARNING</p>
              <h1>
                Understand Gen AI.
                <br />
                <span>Build what’s next.</span>
              </h1>
              <p className="welcome-description">
                Learn how generative models work, shape better prompts, and
                turn emerging AI ideas into practical projects.
              </p>
              <div className="feature-list">
                <div className="feature-item">
                  <span className="feature-icon" aria-hidden="true">01</span>
                  <span>
                    <strong>Understand the foundations</strong>
                    <small>Explore LLMs, tokens, and generative models.</small>
                  </span>
                </div>
                <div className="feature-item">
                  <span className="feature-icon" aria-hidden="true">02</span>
                  <span>
                    <strong>Move from concepts to applications</strong>
                    <small>Practice prompt design, RAG, and AI workflows.</small>
                  </span>
                </div>
              </div>
            </div>
            <GenAIIllustration />
            <p className="welcome-footer">Learn the ideas. Build with intelligence.</p>
          </div>
        </section>
        <section className="auth-panel" aria-label="Account access">
          <header className="auth-header">
            <span className="secure-label">
              <svg viewBox="0 0 16 16" aria-hidden="true">
                <path d="M4.5 7V5a3.5 3.5 0 0 1 7 0v2m-8 0h9v7h-9V7Z" />
              </svg>
              Preview mode
            </span>
          </header>
          <div className="auth-content">{children}</div>
          <footer className="auth-footer">
            <span>© 2026 AI Tutor</span>
            <span>Learn at your own pace.</span>
          </footer>
        </section>
      </main>
    </>
  )
}

export default AuthLayout
