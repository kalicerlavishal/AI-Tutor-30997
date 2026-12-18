import { Link, useNavigate } from 'react-router-dom'
import AuthLayout from './AuthLayout.jsx'

function RegistrationPage() {
  const navigate = useNavigate()

  function handleSubmit(event) {
    event.preventDefault()
    navigate('/login?registered=1')
  }

  return (
    <AuthLayout>
      <div className="form-heading">
        <p className="form-kicker">LEARNER ACCOUNT</p>
        <h2>Create your account</h2>
        <p className="form-subtitle">A few details, then you can sign in to start learning GenAI.</p>
      </div>

      <div className="mode-switch" aria-label="Account action">
        <Link className="mode-option" to="/login">Sign in</Link>
        <Link className="mode-option selected" to="/register" aria-current="page">Create account</Link>
      </div>

      <form className="auth-form" onSubmit={handleSubmit}>
        <div className="registration-grid">
          <label className="field">
            <span>Full name</span>
            <input autoComplete="name" name="name" placeholder="Your name" required />
          </label>

          <label className="field">
            <span>Gender <small className="field-hint">optional</small></span>
            <select autoComplete="sex" name="gender" defaultValue="">
              <option value="">Select gender</option>
              <option value="female">Female</option>
              <option value="male">Male</option>
              <option value="non-binary">Non-binary</option>
              <option value="self-describe">Prefer to self-describe</option>
              <option value="prefer-not-to-say">Prefer not to say</option>
            </select>
          </label>

          <label className="field">
            <span>Username</span>
            <input
              autoComplete="username"
              minLength={3}
              name="username"
              placeholder="Choose a username"
              required
            />
          </label>

          <label className="field">
            <span>I am a</span>
            <select name="profileType" defaultValue="" required>
              <option value="" disabled>Select your role</option>
              <option value="student">Student</option>
              <option value="working-professional">Working professional</option>
              <option value="other">Other learner</option>
            </select>
          </label>
        </div>

        <label className="field">
          <span>Email address</span>
          <input
            autoComplete="email"
            name="email"
            placeholder="you@example.com"
            required
            type="email"
          />
        </label>

        <label className="field">
          <span>Password</span>
          <input
            autoComplete="new-password"
            minLength={8}
            name="password"
            placeholder="At least 8 characters"
            required
            type="password"
          />
        </label>

        <label className="field">
          <span>Location <small className="field-hint">optional</small></span>
          <input
            autoComplete="address-level2"
            name="location"
            placeholder="City, country"
          />
        </label>

        <p className="auth-preview-note">
          This is a frontend preview. Your details are not saved or sent.
        </p>
        <button className="submit-button" type="submit">
          Create account <span aria-hidden="true">→</span>
        </button>
      </form>

      <p className="form-footnote">For learning purposes, all profile details stay in this form only.</p>
    </AuthLayout>
  )
}

export default RegistrationPage
