import GenAIIllustration from '../../components/GenAIIllustration.jsx'
import PublicNavbar from './PublicNavbar.jsx'

const topics = [
  {
    number: '01',
    title: 'Large language models',
    description: 'Understand the building blocks behind modern generative AI.',
  },
  {
    number: '02',
    title: 'Prompt design',
    description: 'Learn how clear instructions shape more useful responses.',
  },
  {
    number: '03',
    title: 'Retrieval-augmented generation',
    description: 'Connect language models with relevant knowledge sources.',
  },
  {
    number: '04',
    title: 'AI agents',
    description: 'Explore how models can plan and use tools to complete tasks.',
  },
]

function HomePage() {
  return (
    <>
      <PublicNavbar />
      <main className="public-home">
        <section className="public-hero">
          <div className="public-hero-copy">
            <p className="public-eyebrow"><span /> GENERATIVE AI · GUIDED LEARNING</p>
            <h1>
              Understand Gen AI.
              <br />
              <span>Build what’s next.</span>
            </h1>
            <p className="public-hero-description">
              Learn how generative models work, shape better prompts, and turn
              emerging AI ideas into practical projects—with an AI tutor by your side.
            </p>
            <div className="public-hero-actions">
              <a className="public-cta public-cta-large" href="/register">
                Start learning <span aria-hidden="true">→</span>
              </a>
              <a className="public-secondary-link" href="/login">I already have an account</a>
            </div>
            <p className="public-preview-note">
              Learners and working professionals welcome · Frontend preview
            </p>
          </div>
          <div className="home-visual">
            <div className="visual-heading">
              <span className="visual-status"><span /> MODEL WORKFLOW</span>
              <span className="visual-caption">From idea to response</span>
            </div>
            <GenAIIllustration />
            <div className="visual-footnote">
              <span className="visual-spark">✦</span>
              <span>Explore the ideas shaping generative AI</span>
            </div>
          </div>
        </section>

        <section className="topic-section" id="topics">
          <div className="section-heading">
            <p className="public-eyebrow">YOUR LEARNING PATH</p>
            <h2>Explore generative AI</h2>
            <p>Build from core concepts to the systems and applications around them.</p>
          </div>
          <div className="topic-grid">
            {topics.map((topic) => (
              <article className="topic-card" key={topic.number}>
                <span className="topic-number">{topic.number}</span>
                <h3>{topic.title}</h3>
                <p>{topic.description}</p>
                <a href="/register" aria-label={`Start learning about ${topic.title}`}>
                  Explore topic <span aria-hidden="true">↗</span>
                </a>
              </article>
            ))}
          </div>
        </section>

        <section className="about-section" id="about">
          <div>
            <p className="public-eyebrow">LEARN AT YOUR PACE</p>
            <h2>From first question to confident builder.</h2>
          </div>
          <div className="about-copy">
            <p>
              AI Tutor is designed for students and working professionals
              learning generative AI. Create a learner profile, explore the
              topics, and build understanding one step at a time.
            </p>
            <a className="public-cta" href="/register">Create a learner account <span aria-hidden="true">→</span></a>
          </div>
        </section>
      </main>
      <footer className="public-footer">
        <span>© 2026 AI Tutor</span>
        <span>Generative AI learning, made approachable.</span>
      </footer>
    </>
  )
}

export default HomePage
