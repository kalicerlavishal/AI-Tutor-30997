import { Link } from 'react-router-dom'
import Brand from '../../components/Brand.jsx'
import UiIcon from '../../components/UiIcon.jsx'
import '../../components/RoleNavbar.css'

const learnerLinks = [
  { label: 'Home', path: '/learner', page: 'home', icon: 'home' },
  { label: 'Profile', path: '/learner/profile', page: 'profile', icon: 'user' },
  { label: 'GenAI', path: '/learner/topics', page: 'topics', icon: 'sparkles' },
  { label: 'Progress', path: '/learner/progress', page: 'progress', icon: 'chart' },
]

function LearnerNavbar({ activePage }) {
  return (
    <header className="role-header learner-header">
      <nav className="role-navbar" aria-label="Learner navigation">
        <Brand />
        <div className="role-nav-links">
          {learnerLinks.map((link) => (
            <Link
              aria-current={activePage === link.page ? 'page' : undefined}
              className={activePage === link.page ? 'active' : ''}
              to={link.path}
              key={link.page}
            >
              <UiIcon name={link.icon} />
              <span>{link.label}</span>
            </Link>
          ))}
        </div>
        <div className="role-nav-actions">
          <span className="role-identity"><span className="identity-dot"><UiIcon name="user" size={15} /></span> Learner</span>
          <Link className="role-signout" to="/" aria-label="Sign out">
            <UiIcon name="logout" size={16} /><span>Sign out</span>
          </Link>
        </div>
      </nav>
    </header>
  )
}

export default LearnerNavbar
