import AdminNavbar from './AdminNavbar.jsx'
import LearnerManagement from './LearnerManagement.jsx'
import UiIcon from '../../components/UiIcon.jsx'

const adminSections = [
  {
    icon: 'users',
    title: 'Learner accounts',
    description: 'Create, view, update, and remove learner profiles.',
    path: '/admin/learners',
    action: 'Manage learners',
  },
  {
    icon: 'sparkles',
    title: 'GenAI topics',
    description: 'Review the learning topics planned for the platform.',
    path: '/admin/topics',
    action: 'View topics',
  },
  {
    icon: 'chart',
    title: 'Learning progress',
    description: 'Progress reporting will be available when connected.',
    path: '/admin/progress',
    action: 'View progress',
  },
]

const genAITopics = [
  'Large language models',
  'Prompt design',
  'Retrieval-augmented generation',
  'AI agents',
]

function AdminHome() {
  return (
    <main className="workspace-page admin-workspace">
      <section className="admin-welcome">
        <div>
          <p className="workspace-kicker">ADMINISTRATOR WORKSPACE</p>
          <h1>Manage the learning experience.</h1>
          <p>
            Organize GenAI learning content and support your learner
            community from one workspace.
          </p>
        </div>
        <div className="admin-preview-badge">
          <span className="admin-preview-icon">A</span>
          <span>
            <strong>Admin preview</strong>
            <small>Frontend-only workspace</small>
          </span>
        </div>
      </section>

      <div className="admin-connection-note" role="status">
        Backend connection is disabled. Changes are temporary and stay in this browser session.
      </div>

      <section className="admin-section-grid">
        {adminSections.map((section, index) => (
          <article className="admin-section-card" key={section.title}>
            <div className="admin-section-top">
              <span className="admin-section-icon"><UiIcon name={section.icon} /></span>
              <span className="admin-section-number">{String(index + 1).padStart(2, '0')}</span>
            </div>
            <h2>{section.title}</h2>
            <p>{section.description}</p>
            <a href={section.path}>{section.action} <span aria-hidden="true">→</span></a>
          </article>
        ))}
      </section>
    </main>
  )
}

function AdminTopics() {
  return (
    <main className="workspace-page">
      <section className="simple-workspace-heading">
        <p className="workspace-kicker">CURRICULUM</p>
        <h1>GenAI topics</h1>
        <p>Topic editing will be connected when the content API is added.</p>
      </section>
      <section className="admin-topic-list">
        {genAITopics.map((topic, index) => (
          <article className="admin-topic-row" key={topic}>
            <span className="admin-section-number">{String(index + 1).padStart(2, '0')}</span>
            <h2>{topic}</h2>
            <span className="admin-not-connected">Preview</span>
          </article>
        ))}
      </section>
    </main>
  )
}

function AdminProgress() {
  return (
    <main className="workspace-page">
      <section className="simple-workspace-heading">
        <p className="workspace-kicker">REPORTING</p>
        <h1>Learning progress</h1>
        <p>Progress reporting is not connected in this frontend preview.</p>
      </section>
      <section className="empty-progress-card">
        <h2>No live activity yet</h2>
        <p>Learner activity and course completion data will appear here after backend integration.</p>
      </section>
    </main>
  )
}

function AdminProfile() {
  return (
    <main className="workspace-page">
      <section className="simple-workspace-heading">
        <p className="workspace-kicker">ADMIN PROFILE</p>
        <h1>Administrator profile</h1>
        <p>Profile details are not loaded or stored in this frontend preview.</p>
      </section>
      <section className="profile-preview-card">
        <div className="profile-preview-heading">
          <span className="profile-preview-avatar">A</span>
          <div>
            <h2>Admin preview</h2>
            <p>Connect an authentication service to show administrator account details.</p>
          </div>
        </div>
      </section>
    </main>
  )
}

function AdminDashboard({ page = 'home' }) {
  const content = {
    home: <AdminHome />,
    learners: <LearnerManagement />,
    topics: <AdminTopics />,
    progress: <AdminProgress />,
    profile: <AdminProfile />,
  }[page] || <AdminHome />

  return (
    <>
      <AdminNavbar activePage={page} />
      {content}
    </>
  )
}

export default AdminDashboard
