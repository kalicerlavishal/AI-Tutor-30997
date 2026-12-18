import { Link } from 'react-router-dom'

function Brand() {
  return (
    <Link className="brand" to="/" aria-label="AI Tutor home">
      <span className="brand-icon" aria-hidden="true">
        <svg viewBox="0 0 32 32" fill="none">
          <path
            d="M5 8.5c4.2-.8 7.8.2 11 2.8v14c-3.2-2.6-6.8-3.6-11-2.8v-14Z"
            fill="currentColor"
            opacity=".7"
          />
          <path
            d="M27 8.5c-4.2-.8-7.8.2-11 2.8v14c3.2-2.6 6.8-3.6 11-2.8v-14Z"
            fill="currentColor"
          />
          <path d="M16 11.5v13.8" stroke="white" strokeWidth="1.5" />
        </svg>
      </span>
      <span>AI Tutor</span>
    </Link>
  )
}

export default Brand
