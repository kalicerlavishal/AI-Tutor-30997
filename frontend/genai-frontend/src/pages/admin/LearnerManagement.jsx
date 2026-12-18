import { useState } from 'react'
import UiIcon from '../../components/UiIcon.jsx'

const initialLearners = [
  {
    id: 'learner-1',
    name: 'Alex Morgan',
    username: 'alex.morgan',
    email: 'alex.morgan@example.test',
    profileType: 'Student',
    gender: 'Prefer not to say',
    location: 'Sample City',
  },
  {
    id: 'learner-2',
    name: 'Jordan Taylor',
    username: 'jordan.taylor',
    email: 'jordan.taylor@example.test',
    profileType: 'Working professional',
    gender: 'Not specified',
    location: 'Sample City',
  },
  {
    id: 'learner-3',
    name: 'Casey Lee',
    username: 'casey.lee',
    email: 'casey.lee@example.test',
    profileType: 'Student',
    gender: 'Not specified',
    location: 'Not provided',
  },
]

const emptyLearner = {
  name: '',
  username: '',
  email: '',
  profileType: 'student',
  gender: '',
  location: '',
}

function LearnerManagement() {
  const [learners, setLearners] = useState(initialLearners)
  const [search, setSearch] = useState('')
  const [formMode, setFormMode] = useState('')
  const [formData, setFormData] = useState(emptyLearner)
  const [editingId, setEditingId] = useState('')
  const [viewingLearner, setViewingLearner] = useState(null)
  const [deletingLearner, setDeletingLearner] = useState(null)
  const [nextId, setNextId] = useState(initialLearners.length + 1)
  const [notice, setNotice] = useState('')

  const normalizedSearch = search.trim().toLowerCase()
  const visibleLearners = learners.filter((learner) =>
    [learner.name, learner.username, learner.email, learner.profileType]
      .some((value) => value.toLowerCase().includes(normalizedSearch)),
  )

  function openCreateForm() {
    setFormData(emptyLearner)
    setEditingId('')
    setFormMode('create')
    setNotice('')
  }

  function openEditForm(learner) {
    const savedProfileType = learner.profileType.toLowerCase()
    setFormData({
      ...learner,
      profileType: savedProfileType === 'student'
        ? 'student'
        : savedProfileType.includes('working')
          ? 'working-professional'
          : 'other',
      gender: learner.gender === 'Not specified' ? '' : learner.gender,
      location: learner.location === 'Not provided' ? '' : learner.location,
    })
    setEditingId(learner.id)
    setFormMode('edit')
    setNotice('')
  }

  function handleFormChange(event) {
    const { name, value } = event.target
    setFormData((current) => ({ ...current, [name]: value }))
  }

  function handleSave(event) {
    event.preventDefault()
    const learner = {
      ...formData,
      profileType: formData.profileType
        .split('-')
        .map((word) => word.charAt(0).toUpperCase() + word.slice(1))
        .join(' '),
      gender: formData.gender || 'Not specified',
      location: formData.location || 'Not provided',
    }

    if (formMode === 'edit') {
      setLearners((current) =>
        current.map((item) => (item.id === editingId ? { ...learner, id: editingId } : item)),
      )
      setNotice('Learner updated in this preview.')
    } else {
      setLearners((current) => [...current, { ...learner, id: `learner-${nextId}` }])
      setNextId((current) => current + 1)
      setNotice('Learner added to this preview.')
    }

    setFormMode('')
  }

  function confirmDelete() {
    if (!deletingLearner) return
    setLearners((current) => current.filter((learner) => learner.id !== deletingLearner.id))
    setNotice('Learner removed from this preview.')
    setDeletingLearner(null)
  }

  return (
    <main className="workspace-page admin-learners-page">
      <section className="management-heading">
        <div>
          <p className="workspace-kicker">ADMINISTRATION</p>
          <h1>Learner accounts</h1>
          <p>Create, view, update, and remove learner records in this frontend preview.</p>
        </div>
        <button className="public-cta" type="button" onClick={openCreateForm}>
          <UiIcon name="plus" size={16} /> Add learner
        </button>
      </section>

      <div className="crud-preview-note" role="note">
        Sample data only. Changes stay in memory and reset on refresh; no backend is connected.
      </div>

      <section className="learner-table-card" aria-label="Learner records">
        <div className="learner-table-toolbar">
          <div>
            <h2>All learners <span>{learners.length}</span></h2>
            <p>Manage learner profile details.</p>
          </div>
          <label className="learner-search">
            <UiIcon name="search" size={16} />
            <span className="sr-only">Search learners</span>
            <input
              onChange={(event) => setSearch(event.target.value)}
              placeholder="Search learners..."
              type="search"
              value={search}
            />
          </label>
        </div>

        {notice && <p className="crud-notice" role="status">{notice}</p>}

        {visibleLearners.length ? (
          <div className="learner-table-scroll">
            <table className="learner-table">
              <thead>
                <tr>
                  <th scope="col">Learner</th>
                  <th scope="col">Email</th>
                  <th scope="col">Account type</th>
                  <th scope="col">Location</th>
                  <th scope="col"><span className="sr-only">Actions</span></th>
                </tr>
              </thead>
              <tbody>
                {visibleLearners.map((learner) => (
                  <tr key={learner.id}>
                    <td>
                      <span className="table-person">
                        <span className="table-avatar">{learner.name.charAt(0).toUpperCase()}</span>
                        <span>
                          <strong>{learner.name}</strong>
                          <small>@{learner.username}</small>
                        </span>
                      </span>
                    </td>
                    <td>{learner.email}</td>
                    <td><span className="account-type-chip">{learner.profileType}</span></td>
                    <td>{learner.location}</td>
                    <td>
                      <div className="row-actions">
                        <button
                          aria-label={`View ${learner.name}`}
                          className="icon-action"
                          onClick={() => setViewingLearner(learner)}
                          title="View learner"
                          type="button"
                        >
                          <UiIcon name="eye" />
                        </button>
                        <button
                          aria-label={`Edit ${learner.name}`}
                          className="icon-action"
                          onClick={() => openEditForm(learner)}
                          title="Edit learner"
                          type="button"
                        >
                          <UiIcon name="edit" />
                        </button>
                        <button
                          aria-label={`Delete ${learner.name}`}
                          className="icon-action delete-action"
                          onClick={() => setDeletingLearner(learner)}
                          title="Delete learner"
                          type="button"
                        >
                          <UiIcon name="trash" />
                        </button>
                      </div>
                    </td>
                  </tr>
                ))}
              </tbody>
            </table>
          </div>
        ) : (
          <div className="learner-empty-state">
            <UiIcon name="search" size={23} />
            <h3>No matching learners</h3>
            <p>Try a different search or add a learner record.</p>
          </div>
        )}
      </section>

      {formMode && (
        <div className="crud-dialog-backdrop">
          <section
            aria-labelledby="learner-form-title"
            aria-modal="true"
            className="crud-dialog"
            role="dialog"
          >
            <div className="crud-dialog-heading">
              <div>
                <p className="workspace-kicker">{formMode === 'create' ? 'NEW RECORD' : 'EDIT RECORD'}</p>
                <h2 id="learner-form-title">{formMode === 'create' ? 'Add learner' : 'Edit learner'}</h2>
              </div>
              <button
                aria-label="Close learner form"
                className="dialog-close"
                onClick={() => setFormMode('')}
                type="button"
              >
                <UiIcon name="close" />
              </button>
            </div>
            <form className="crud-form" onSubmit={handleSave}>
              <label className="field">
                <span>Full name</span>
                <input name="name" onChange={handleFormChange} required value={formData.name} />
              </label>
              <label className="field">
                <span>Username</span>
                <input minLength={3} name="username" onChange={handleFormChange} required value={formData.username} />
              </label>
              <label className="field">
                <span>Email address</span>
                <input name="email" onChange={handleFormChange} required type="email" value={formData.email} />
              </label>
              <label className="field">
                <span>Account type</span>
                <select name="profileType" onChange={handleFormChange} required value={formData.profileType}>
                  <option value="student">Student</option>
                  <option value="working-professional">Working professional</option>
                  <option value="other">Other learner</option>
                </select>
              </label>
              <label className="field">
                <span>Gender <small className="field-hint">optional</small></span>
                <select name="gender" onChange={handleFormChange} value={formData.gender}>
                  <option value="">Not specified</option>
                  <option value="Female">Female</option>
                  <option value="Male">Male</option>
                  <option value="Non-binary">Non-binary</option>
                  <option value="Prefer not to say">Prefer not to say</option>
                </select>
              </label>
              <label className="field">
                <span>Location <small className="field-hint">optional</small></span>
                <input name="location" onChange={handleFormChange} value={formData.location} />
              </label>
              <div className="crud-dialog-actions">
                <button className="secondary-button" onClick={() => setFormMode('')} type="button">Cancel</button>
                <button className="submit-button" type="submit">
                  {formMode === 'create' ? 'Add learner' : 'Save changes'}
                </button>
              </div>
            </form>
          </section>
        </div>
      )}

      {viewingLearner && (
        <div className="crud-dialog-backdrop">
          <section
            aria-labelledby="learner-details-title"
            aria-modal="true"
            className="crud-dialog"
            role="dialog"
          >
            <div className="crud-dialog-heading">
              <div>
                <p className="workspace-kicker">LEARNER DETAILS</p>
                <h2 id="learner-details-title">{viewingLearner.name}</h2>
              </div>
              <button
                aria-label="Close learner details"
                className="dialog-close"
                onClick={() => setViewingLearner(null)}
                type="button"
              >
                <UiIcon name="close" />
              </button>
            </div>
            <dl className="learner-detail-list">
              <div><dt>Username</dt><dd>{viewingLearner.username}</dd></div>
              <div><dt>Email address</dt><dd>{viewingLearner.email}</dd></div>
              <div><dt>Account type</dt><dd>{viewingLearner.profileType}</dd></div>
              <div><dt>Gender</dt><dd>{viewingLearner.gender}</dd></div>
              <div><dt>Location</dt><dd>{viewingLearner.location}</dd></div>
            </dl>
            <div className="crud-dialog-actions">
              <button className="secondary-button" onClick={() => setViewingLearner(null)} type="button">Close</button>
              <button
                className="submit-button"
                onClick={() => {
                  openEditForm(viewingLearner)
                  setViewingLearner(null)
                }}
                type="button"
              >
                Edit learner
              </button>
            </div>
          </section>
        </div>
      )}

      {deletingLearner && (
        <div className="crud-dialog-backdrop">
          <section
            aria-labelledby="delete-learner-title"
            aria-modal="true"
            className="crud-dialog delete-dialog"
            role="alertdialog"
          >
            <div className="crud-dialog-heading">
              <div>
                <p className="workspace-kicker">CONFIRM ACTION</p>
                <h2 id="delete-learner-title">Remove learner?</h2>
              </div>
              <button
                aria-label="Cancel delete"
                className="dialog-close"
                onClick={() => setDeletingLearner(null)}
                type="button"
              >
                <UiIcon name="close" />
              </button>
            </div>
            <p className="delete-confirmation-copy">
              Remove <strong>{deletingLearner.name}</strong> from this in-memory preview list?
            </p>
            <div className="crud-dialog-actions">
              <button className="secondary-button" onClick={() => setDeletingLearner(null)} type="button">
                Cancel
              </button>
              <button className="danger-button" onClick={confirmDelete} type="button">
                <UiIcon name="trash" size={15} /> Remove learner
              </button>
            </div>
          </section>
        </div>
      )}
    </main>
  )
}

export default LearnerManagement
