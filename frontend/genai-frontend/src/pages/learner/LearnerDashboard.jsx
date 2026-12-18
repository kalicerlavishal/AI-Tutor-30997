import LearnerNavbar from './LearnerNavbar.jsx'
import UiIcon from '../../components/UiIcon.jsx'

const learnerTopics = [
  {
    label: 'FOUNDATIONS',
    title: 'Generative AI fundamentals',
    description: 'Start with language models, tokens, and how generation works.',
  },
  {
    label: 'PRACTICE',
    title: 'Prompt design',
    description: 'Practice writing prompts that provide clear context and intent.',
  },
  {
    label: 'APPLICATIONS',
    title: 'RAG and AI agents',
    description: 'Explore retrieval workflows and tool-using AI systems.',
  },
]

function LearnerHome() {
  return (
    <main className="workspace-page learner-workspace">
        <section className="workspace-hero">
          <div>
            <p className="workspace-kicker">LEARNER WORKSPACE</p>
            <h1>Your GenAI learning journey starts here.</h1>
            <p>
              Explore core ideas, practice with examples, and build your
              understanding at your own pace.
            </p>
            <a className="public-cta" href="#topics">Explore learning topics <span aria-hidden="true">→</span></a>
          </div>
          <div className="workspace-orbit" aria-hidden="true">
            <span className="orbit-label orbit-label-one">LLM</span>
            <span className="orbit-label orbit-label-two">PROMPT</span>
            <span className="orbit-label orbit-label-three">RAG</span>
            <span className="orbit-center">AI</span>
          </div>
        </section>

        <section className="workspace-section" id="topics">
          <div className="workspace-section-heading">
            <div>
              <p className="workspace-kicker">START EXPLORING</p>
              <h2>Generative AI topics</h2>
            </div>
            <span className="workspace-preview-tag">Learning content preview</span>
          </div>
          <div className="learner-topic-grid">
            {learnerTopics.map((topic) => (
              <article className="learner-topic-card" key={topic.title}>
                <span className="learner-topic-label">{topic.label}</span>
                <h3>{topic.title}</h3>
                <p>{topic.description}</p>
                <span className="topic-coming-soon">Course content will be connected later</span>
              </article>
            ))}
          </div>
        </section>

        <section className="learner-progress" id="progress">
          <span className="progress-mark" aria-hidden="true">↗</span>
          <div>
            <p className="workspace-kicker">YOUR PROGRESS</p>
            <h2>Your learning activity will appear here.</h2>
            <p>Progress tracking is not connected in this frontend preview.</p>
          </div>
        </section>
    </main>
  )
}

function LearnerProfile() {
  return (
    <main className="workspace-page">
      <section className="simple-workspace-heading">
        <p className="workspace-kicker">LEARNER PROFILE</p>
        <h1>Your profile</h1>
        <p>Profile details are not saved or carried between pages in this frontend preview.</p>
      </section>
      <section className="profile-preview-card">
        <div className="profile-preview-heading">
          <span className="profile-preview-avatar"><UiIcon name="user" size={25} /></span>
          <div>
            <h2>Learner profile</h2>
            <p>Account information will appear here after authentication is connected.</p>
          </div>
        </div>
        <dl className="profile-preview-details">
          <div><dt>Full name</dt><dd>Not connected</dd></div>
          <div><dt>Username</dt><dd>Not connected</dd></div>
          <div><dt>Email address</dt><dd>Not connected</dd></div>
          <div><dt>Learning role</dt><dd>Student or working professional</dd></div>
          <div><dt>Location</dt><dd>Not connected</dd></div>
        </dl>
      </section>
    </main>
  )
}

function LearnerTopics() {
  return (
    <main className="workspace-page">
      <section className="simple-workspace-heading">
        <p className="workspace-kicker">GENAI LEARNING PATH</p>
        <h1>Explore GenAI</h1>
        <p>Browse the core ideas and applications in generative AI.</p>
      </section>
      <section className="learner-topic-grid learner-topics-page">
        {learnerTopics.map((topic) => (
          <article className="learner-topic-card" key={topic.title}>
            <span className="learner-topic-label">{topic.label}</span>
            <h3>{topic.title}</h3>
            <p>{topic.description}</p>
            <span className="topic-coming-soon">Course content will be connected later</span>
          </article>
        ))}
      </section>
    </main>
  )
}

function LearnerProgress() {
  return (
    <main className="workspace-page">
      <section className="simple-workspace-heading">
        <p className="workspace-kicker">LEARNING PROGRESS</p>
        <h1>Your progress</h1>
        <p>Track learning activity and milestones in one place.</p>
      </section>
      <section className="empty-progress-card">
        <span className="progress-mark"><UiIcon name="chart" size={22} /></span>
        <h2>Progress tracking is not connected yet.</h2>
        <p>Your lessons, milestones, and activity will appear here once the learning backend is added.</p>
      </section>
    </main>
  )
}

function LearnerDashboard({ page = 'home' }) {
  const content = {
    home: <LearnerHome />,
    profile: <LearnerProfile />,
    topics: <LearnerTopics />,
    progress: <LearnerProgress />,
  }[page] || <LearnerHome />

  return (
    <>
      <LearnerNavbar activePage={page} />
      {content}
    </>
  )
}

export default LearnerDashboard
