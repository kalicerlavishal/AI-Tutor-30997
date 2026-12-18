import { useState } from 'react'
import { Link, useNavigate, useSearchParams } from 'react-router-dom'
import AuthLayout from './AuthLayout.jsx'

function LoginPage({ initialRole = 'learner', showRoleSwitch = true }) {
  const [role, setRole] = useState(initialRole)
  const [notice, setNotice] = useState('')
  const navigate = useNavigate()
  const [searchParams] = useSearchParams()
  const isAdmin = role === 'admin'
  const registrationComplete = searchParams.has('registered')

  function handleSubmit(event) {
    event.preventDefault()
    navigate(isAdmin ? '/admin' : '/learner')
  }

  return (
    <AuthLayout>
      {showRoleSwitch && (
        <div className="role-switch" aria-label="Choose sign-in role">
          <button
            className={!isAdmin ? 'role-option active' : 'role-option'}
            type="button"
            aria-pressed={!isAdmin}
            onClick={() => {
              setRole('learner')
              setNotice('')
            }}
          >
            Learner
          </button>
          <button
            className={isAdmin ? 'role-option active' : 'role-option'}
            type="button"
            aria-pressed={isAdmin}
            onClick={() => {
              setRole('admin')
              setNotice('')
            }}
          >
            Administrator
          </button>
        </div>
      )}

      <div className="form-heading">
        <p className="form-kicker">{isAdmin ? 'ADMIN PORTAL' : 'GENERATIVE AI LEARNING'}</p>
        <h2>{isAdmin ? 'Administrator sign in' : 'Welcome back'}</h2>
        <p className="form-subtitle">
          {isAdmin
            ? 'Continue to the administrator workspace preview.'
            : 'Sign in to continue your Generative AI learning journey.'}
        </p>
      </div>

      <div className="mode-switch" aria-label="Account action">
        <Link className="mode-option selected" to="/login" aria-current="page">Sign in</Link>
        {!isAdmin && <Link className="mode-option" to="/register">Create account</Link>}
      </div>

      {registrationComplete && !isAdmin && (
        <p className="form-notice registration-success" role="status">
          Registration complete. Sign in to continue. No account data was saved.
        </p>
      )}

      <form className="auth-form login-form" onSubmit={handleSubmit}>
        <label className="field">
          <span>{isAdmin ? 'Administrator email' : 'Email address'}</span>
          <input
            autoComplete="email"
            name="email"
            placeholder={isAdmin ? 'admin@school.edu' : 'you@example.com'}
            required
            type="email"
          />
        </label>
        <label className="field">
          <span>Password</span>
          <input
            autoComplete="current-password"
            minLength={8}
            name="password"
            placeholder="At least 8 characters"
            required
            type="password"
          />
        </label>

        {!isAdmin && (
          <div className="form-options">
            <label className="remember-option">
              <input type="checkbox" name="remember" />
              <span>Remember me</span>
            </label>
            <button
              className="text-button"
              type="button"
              onClick={() => setNotice('Password reset will be available when authentication is connected.')}
            >
              Forgot password?
            </button>
          </div>
        )}

        {notice && <p className="form-notice" role="status">{notice}</p>}
        <p className="auth-preview-note">
          Preview only: credentials are not checked, sent, or stored.
        </p>
        <button className="submit-button" type="submit">
          {isAdmin ? 'Continue to admin' : 'Continue to learner space'}
          <span aria-hidden="true">→</span>
        </button>
      </form>
      <p className="form-footnote">
        {isAdmin
          ? 'This preview routes to the administrator workspace.'
          : 'Student and working professional accounts use the learner workspace.'}
      </p>
    </AuthLayout>
  )
}

export default LoginPage
