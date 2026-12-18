import './App.css'
import { BrowserRouter, Route, Routes, useLocation, useSearchParams } from 'react-router-dom'
import AdminDashboard from './pages/admin/AdminDashboard.jsx'
import LoginPage from './pages/public/LoginPage.jsx'
import HomePage from './pages/public/HomePage.jsx'
import RegistrationPage from './pages/public/RegistrationPage.jsx'
import LearnerDashboard from './pages/learner/LearnerDashboard.jsx'

function DashboardRoute({ role }) {
  const { pathname } = useLocation()
  const path = pathname.replace(/\/+$/, '')
  const page = path.split('/')[2] || 'home'

  return role === 'admin'
    ? <AdminDashboard page={page} />
    : <LearnerDashboard page={page} />
}

function LoginRoute({ admin = false }) {
  const [searchParams] = useSearchParams()
  const initialRole = admin || searchParams.get('role') === 'admin' ? 'admin' : 'learner'

  return <LoginPage initialRole={initialRole} showRoleSwitch={!admin} />
}

function App() {
  return (
    <BrowserRouter>
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/register" element={<RegistrationPage />} />
        <Route path="/login" element={<LoginRoute />} />
        <Route path="/admin/login" element={<LoginRoute admin />} />
        <Route path="/learner/*" element={<DashboardRoute role="learner" />} />
        <Route path="/admin/*" element={<DashboardRoute role="admin" />} />
        <Route path="*" element={<HomePage />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App
