import { Link } from 'react-router-dom'
import Brand from '../../components/Brand.jsx'
import './PublicNavbar.css'

function PublicNavbar() {
  return (
    <header className="public-header">
      <nav className="public-navbar" aria-label="Public navigation">
        <Brand />
        <div className="public-nav-links">
          <Link to="/#topics">GenAI topics</Link>
          <Link to="/#about">About</Link>
        </div>
        <div className="public-nav-actions">
          <Link className="public-admin-link" to="/admin/login">Admin</Link>
          <Link className="public-login-link" to="/login">Sign in</Link>
          <Link className="public-cta" to="/register">Create account <span aria-hidden="true">→</span></Link>
        </div>
      </nav>
    </header>
  )
}

export default PublicNavbar
