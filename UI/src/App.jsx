import { useEffect, useState } from 'react'
import './App.css'

const iconPaths = {
  overview: (
    <>
      <rect x="3" y="3" width="7" height="7" rx="1.5" />
      <rect x="14" y="3" width="7" height="7" rx="1.5" />
      <rect x="14" y="14" width="7" height="7" rx="1.5" />
      <rect x="3" y="14" width="7" height="7" rx="1.5" />
    </>
  ),
  predict: (
    <>
      <path d="M12 3 4.5 6v5.3c0 4.7 3.2 8.1 7.5 9.7 4.3-1.6 7.5-5 7.5-9.7V6L12 3Z" />
      <path d="m9 12 2 2 4-4" />
    </>
  ),
  model: (
    <>
      <path d="M3 3v18h18" />
      <path d="m7 14 4-4 3 3 6-7" />
      <path d="M16 6h4v4" />
    </>
  ),
  users: (
    <>
      <path d="M16 21v-2a4 4 0 0 0-4-4H8a4 4 0 0 0-4 4v2" />
      <circle cx="10" cy="7" r="4" />
      <path d="M20 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8" />
    </>
  ),
  arrow: <path d="M7 17 17 7M7 7h10v10" />,
  clock: (
    <>
      <circle cx="12" cy="12" r="9" />
      <path d="M12 7v5l3 2" />
    </>
  ),
  spark: (
    <>
      <path d="m12 3 1.8 5.2L19 10l-5.2 1.8L12 17l-1.8-5.2L5 10l5.2-1.8L12 3Z" />
      <path d="m19 14 .9 2.1L22 17l-2.1.9L19 20l-.9-2.1L16 17l2.1-.9L19 14Z" />
    </>
  ),
}

function Icon({ name, size = 18 }) {
  return (
    <svg
      aria-hidden="true"
      width={size}
      height={size}
      viewBox="0 0 24 24"
      fill="none"
      stroke="currentColor"
      strokeWidth="1.8"
      strokeLinecap="round"
      strokeLinejoin="round"
    >
      {iconPaths[name]}
    </svg>
  )
}

const navigation = [
  { id: 'overview', label: 'Overview', icon: 'overview' },
  { id: 'predict', label: 'New prediction', icon: 'predict' },
  { id: 'model', label: 'Model performance', icon: 'model' },
]

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? ''

const startingForm = {
  senior_citizen: '0',
  partner: 'No',
  dependents: 'No',
  tenure: '12',
  multiple_lines: 'No',
  internet_service: 'Fiber optic',
  online_security: 'No',
  online_backup: 'No',
  device_protection: 'No',
  tech_support: 'No',
  streaming_tv: 'No',
  streaming_movies: 'No',
  contract: 'Month-to-month',
  paperless_billing: 'Yes',
  payment_method: 'Electronic check',
  monthly_charges: '75',
  total_charges: '900',
}

function MetricCard({ label, value, detail, icon, tone }) {
  return (
    <article className="metric-card">
      <div className={`metric-icon ${tone}`}>
        <Icon name={icon} size={19} />
      </div>
      <p className="metric-label">{label}</p>
      <p className="metric-value">{value}</p>
      <p className="metric-detail">{detail}</p>
    </article>
  )
}

function Overview({ onNewPrediction }) {
  return (
    <>
      <section className="page-intro">
        <div>
          <p className="eyebrow">CUSTOMER INTELLIGENCE</p>
          <h1>Churn overview</h1>
          <p className="intro-copy">
            A clear view of how your churn model performs on unseen customers.
          </p>
        </div>
        <button className="button button-primary" onClick={onNewPrediction}>
          <span aria-hidden="true">＋</span> New prediction
        </button>
      </section>

      <div className="snapshot-banner">
        <div className="snapshot-icon"><Icon name="spark" size={18} /></div>
        <div>
          <strong>Evaluation snapshot</strong>
          <span>Held-out test set · 1,409 customers · validation-selected threshold 0.33</span>
        </div>
        <span className="snapshot-badge"><span /> Test results</span>
      </div>

      <section className="metrics-grid" aria-label="Model performance metrics">
        <MetricCard
          label="ROC AUC"
          value="0.846"
          detail="Strong ranking ability"
          icon="model"
          tone="violet"
        />
        <MetricCard
          label="Churn recall"
          value="73.8%"
          detail="276 of 374 churners caught"
          icon="users"
          tone="blue"
        />
        <MetricCard
          label="Churn precision"
          value="54.9%"
          detail="276 of 503 flagged customers"
          icon="predict"
          tone="green"
        />
        <MetricCard
          label="F1 score"
          value="0.629"
          detail="Precision and recall balance"
          icon="spark"
          tone="orange"
        />
      </section>

      <section className="content-grid">
        <article className="panel confusion-panel">
          <div className="panel-heading">
            <div>
              <h2>Prediction breakdown</h2>
              <p>How predictions compared with actual outcomes</p>
            </div>
            <span className="quiet-tag">Threshold 0.33</span>
          </div>
          <div className="matrix-wrap">
            <div className="matrix-axis-label">PREDICTED</div>
            <div className="matrix">
              <div className="matrix-spacer" />
              <div className="matrix-col-label">No churn</div>
              <div className="matrix-col-label">Churn</div>
              <div className="matrix-row-label">Actual<br />no churn</div>
              <div className="matrix-cell correct">
                <strong>808</strong><span>Correctly retained</span>
              </div>
              <div className="matrix-cell missed">
                <strong>227</strong><span>False alarms</span>
              </div>
              <div className="matrix-row-label">Actual<br />churn</div>
              <div className="matrix-cell missed">
                <strong>98</strong><span>Missed churners</span>
              </div>
              <div className="matrix-cell caught">
                <strong>276</strong><span>Churners caught</span>
              </div>
            </div>
          </div>
          <div className="panel-footnote">
            <Icon name="clock" size={15} />
            Compared with 0.50, threshold 0.33 catches more churners but flags more non-churners.
          </div>
        </article>

        <article className="panel insight-panel">
          <div className="panel-heading">
            <div>
              <h2>At a glance</h2>
              <p>What the current results tell you</p>
            </div>
            <div className="insight-spark"><Icon name="spark" size={18} /></div>
          </div>
          <div className="insight-score">
            <div className="score-ring"><span>0.846</span></div>
            <div>
              <strong>Good separation</strong>
              <p>The model can distinguish higher-risk customers from lower-risk ones.</p>
            </div>
          </div>
          <div className="insight-divider" />
          <div className="focus-row">
            <div className="focus-icon"><Icon name="users" size={17} /></div>
            <div>
              <strong>Room to improve churn detection</strong>
              <p>98 of 374 churners were missed; 227 non-churners were flagged.</p>
            </div>
          </div>
          <button className="text-button" onClick={onNewPrediction}>
            Try a customer prediction <span aria-hidden="true">→</span>
          </button>
        </article>
      </section>

      <div className="prototype-note">
        <span className="note-dot" />
        These metrics are from the notebook’s held-out test-set evaluation. Predictions use the live model API.
      </div>
    </>
  )
}

function SelectField({ label, name, value, options, onChange }) {
  return (
    <label className="field">
      <span>{label}</span>
      <select name={name} value={value} onChange={onChange}>
        {options.map((option) => {
          const item = typeof option === 'string' ? { label: option, value: option } : option
          return <option key={item.value} value={item.value}>{item.label}</option>
        })}
      </select>
    </label>
  )
}

function Prediction({ form, setForm, apiStatus }) {
  const [result, setResult] = useState(null)
  const [error, setError] = useState('')
  const [isSubmitting, setIsSubmitting] = useState(false)

  function updateField(event) {
    setForm((current) => ({ ...current, [event.target.name]: event.target.value }))
    setResult(null)
    setError('')
  }

  async function handleSubmit(event) {
    event.preventDefault()
    setIsSubmitting(true)
    setResult(null)
    setError('')

    const payload = {
      ...form,
      senior_citizen: Number(form.senior_citizen),
      tenure: Number(form.tenure),
      monthly_charges: Number(form.monthly_charges),
      total_charges: Number(form.total_charges),
    }

    try {
      const response = await fetch(`${API_BASE_URL}/api/predict`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify(payload),
      })
      const body = await response.json()

      if (!response.ok) {
        const detail = Array.isArray(body.detail)
          ? body.detail.map((item) => item.msg).join(', ')
          : body.detail
        throw new Error(detail || `Request failed (${response.status})`)
      }

      setResult(body)
    } catch (requestError) {
      const message = requestError instanceof Error ? requestError.message : String(requestError)
      setError(`Could not get a prediction: ${message}`)
    } finally {
      setIsSubmitting(false)
    }
  }

  const isChurn = result?.prediction === 'Churn'
  const probabilityPercent = result ? result.churn_probability * 100 : 0

  return (
    <>
      <section className="page-intro">
        <div>
          <p className="eyebrow">CUSTOMER INTELLIGENCE</p>
          <h1>New prediction</h1>
          <p className="intro-copy">
            Enter the customer attributes used to train the churn model.
          </p>
        </div>
        <span className={`preview-pill ${apiStatus === 'online' ? 'api-online' : ''}`}>
          <span /> {apiStatus === 'online' ? 'FastAPI connected' : 'Waiting for FastAPI'}
        </span>
      </section>

      <div className="api-banner">
        <div className="api-banner-icon"><Icon name="spark" size={18} /></div>
        <p><strong>Model-backed prediction.</strong> Customer details are sent to the local FastAPI service, which preprocesses them and runs the saved Logistic Regression model.</p>
      </div>

      <section className="prediction-layout">
        <form className="panel prediction-form" onSubmit={handleSubmit}>
          <div className="panel-heading form-heading">
            <div>
              <h2>Customer profile</h2>
              <p>Provide the account details for one customer.</p>
            </div>
            <span className="step-count">17 <span>attributes</span></span>
          </div>

          <div className="form-section-title">ACCOUNT DETAILS</div>
          <div className="form-grid">
            <label className="field">
              <span>Tenure <span className="field-unit">(months)</span></span>
              <input
                type="number"
                name="tenure"
                min="0"
                max="120"
                value={form.tenure}
                onChange={updateField}
                required
              />
            </label>
            <label className="field">
              <span>Monthly charges <span className="field-unit">($)</span></span>
              <input
                type="number"
                name="monthly_charges"
                min="0"
                max="1000"
                step="0.01"
                value={form.monthly_charges}
                onChange={updateField}
                required
              />
            </label>
            <label className="field">
              <span>Total charges <span className="field-unit">($)</span></span>
              <input
                type="number"
                name="total_charges"
                min="0"
                max="100000"
                step="0.01"
                value={form.total_charges}
                onChange={updateField}
                required
              />
            </label>
            <SelectField
              label="Contract"
              name="contract"
              value={form.contract}
              options={['Month-to-month', 'One year', 'Two year']}
              onChange={updateField}
            />
            <SelectField
              label="Payment method"
              name="payment_method"
              value={form.payment_method}
              options={[
                'Electronic check',
                'Mailed check',
                'Bank transfer (automatic)',
                'Credit card (automatic)',
              ]}
              onChange={updateField}
            />
            <SelectField
              label="Internet service"
              name="internet_service"
              value={form.internet_service}
              options={['Fiber optic', 'DSL', { label: 'No internet service', value: 'No' }]}
              onChange={updateField}
            />
          </div>

          <div className="form-section-title service-title">CUSTOMER & SERVICES</div>
          <div className="form-grid">
            <SelectField
              label="Senior citizen"
              name="senior_citizen"
              value={form.senior_citizen}
              options={[{ label: 'No', value: '0' }, { label: 'Yes', value: '1' }]}
              onChange={updateField}
            />
            <SelectField label="Partner" name="partner" value={form.partner} options={['No', 'Yes']} onChange={updateField} />
            <SelectField label="Dependents" name="dependents" value={form.dependents} options={['No', 'Yes']} onChange={updateField} />
            <SelectField label="Multiple lines" name="multiple_lines" value={form.multiple_lines} options={['No', 'Yes']} onChange={updateField} />
            <SelectField label="Online security" name="online_security" value={form.online_security} options={['No', 'Yes']} onChange={updateField} />
            <SelectField label="Online backup" name="online_backup" value={form.online_backup} options={['No', 'Yes']} onChange={updateField} />
            <SelectField label="Device protection" name="device_protection" value={form.device_protection} options={['No', 'Yes']} onChange={updateField} />
            <SelectField label="Tech support" name="tech_support" value={form.tech_support} options={['No', 'Yes']} onChange={updateField} />
            <SelectField label="Streaming TV" name="streaming_tv" value={form.streaming_tv} options={['No', 'Yes']} onChange={updateField} />
            <SelectField label="Streaming movies" name="streaming_movies" value={form.streaming_movies} options={['No', 'Yes']} onChange={updateField} />
            <SelectField label="Paperless billing" name="paperless_billing" value={form.paperless_billing} options={['No', 'Yes']} onChange={updateField} />
          </div>
          <div className="form-actions">
            <button
              type="button"
              className="button button-quiet"
              onClick={() => { setForm(startingForm); setResult(null); setError('') }}
            >
              Reset fields
            </button>
            <button type="submit" className="button button-primary" disabled={isSubmitting}>
              {isSubmitting ? 'Predicting…' : 'Run prediction'} <span aria-hidden="true">→</span>
            </button>
          </div>
          {error && <p className="api-error" role="alert">{error}</p>}
        </form>

        <aside className="panel result-panel">
          <div className="panel-heading">
            <div>
              <h2>Prediction result</h2>
              <p>{result ? result.model_name : 'Powered by Logistic Regression'}</p>
            </div>
            <div className="result-icon"><Icon name="predict" size={18} /></div>
          </div>
          {result === null ? (
            <div className="empty-result">
              <div className="empty-graphic">
                <span className="empty-orbit orbit-one" />
                <span className="empty-orbit orbit-two" />
                <span className="empty-center"><Icon name="spark" size={23} /></span>
              </div>
              <strong>Your prediction will appear here</strong>
              <p>Enter the customer profile and run the trained model to see the predicted class and churn probability.</p>
            </div>
          ) : (
            <div className={`result-content ${isChurn ? 'high' : 'low'}`}>
              <p className="result-overline">CHURN PROBABILITY</p>
              <div className="result-number">{probabilityPercent.toFixed(1)}<span>%</span></div>
              <div className={`risk-label ${isChurn ? 'high' : 'low'}`}>
                {result.prediction === 'Churn' ? 'Churn predicted' : 'No churn predicted'}
              </div>
              <div className="risk-meter"><span style={{ width: `${probabilityPercent}%` }} /></div>
              <p className="result-explanation">
                Probability is for the churn class. The predicted class uses the model&apos;s {result.threshold.toFixed(2)} threshold.
              </p>
              <div className="result-next-step">
                <Icon name="model" size={16} />
                <span>Prediction returned by {result.model_name} via FastAPI.</span>
              </div>
            </div>
          )}
          <div className="result-foot">
            <span className="mini-lock"><Icon name="spark" size={14} /></span>
            Customer details are processed by your local API.
          </div>
        </aside>
      </section>
    </>
  )
}

function ModelPerformance() {
  return (
    <>
      <section className="page-intro">
        <div>
          <p className="eyebrow">MODEL DETAILS</p>
          <h1>Model performance</h1>
          <p className="intro-copy">A closer look at the Logistic Regression evaluation.</p>
        </div>
        <span className="quiet-tag">Held-out test set</span>
      </section>
      <section className="metrics-grid performance-metrics">
        <MetricCard label="Accuracy" value="76.9%" detail="1,084 correct predictions" icon="overview" tone="blue" />
        <MetricCard label="Precision · churn" value="54.9%" detail="503 predicted churners" icon="predict" tone="green" />
        <MetricCard label="Recall · churn" value="73.8%" detail="276 of 374 actual churners caught" icon="users" tone="orange" />
        <MetricCard label="F1 · churn" value="0.629" detail="Harmonic mean of precision and recall" icon="spark" tone="violet" />
      </section>
      <section className="panel performance-detail">
        <div className="panel-heading">
          <div>
            <h2>Classification report</h2>
            <p>Threshold 0.33 · 1,409 test customers</p>
          </div>
          <span className="quiet-tag">Logistic Regression</span>
        </div>
        <div className="report-table-wrap">
          <table className="report-table">
            <thead>
              <tr><th>Class</th><th>Precision</th><th>Recall</th><th>F1 score</th><th>Support</th></tr>
            </thead>
            <tbody>
              <tr><th>No churn</th><td>0.89</td><td>0.78</td><td>0.83</td><td>1,035</td></tr>
              <tr><th>Churn</th><td>0.55</td><td>0.74</td><td>0.63</td><td>374</td></tr>
              <tr className="summary-row"><th>Macro average</th><td>0.72</td><td>0.76</td><td>0.73</td><td>1,409</td></tr>
              <tr className="summary-row"><th>Weighted average</th><td>0.80</td><td>0.77</td><td>0.78</td><td>1,409</td></tr>
            </tbody>
          </table>
        </div>
        <p className="report-note">The test set was used for final evaluation. Tune thresholds and model settings with training/validation data, not this test set.</p>
      </section>
      <div className="prototype-note">
        <span className="note-dot" />
        Metrics are copied from the notebook output; this page does not run inference.
      </div>
    </>
  )
}

function App() {
  const [activeView, setActiveView] = useState('overview')
  const [form, setForm] = useState(startingForm)
  const [apiStatus, setApiStatus] = useState('checking')

  useEffect(() => {
    let isMounted = true

    async function checkApi() {
      try {
        const response = await fetch(`${API_BASE_URL}/api/health`)
        if (!response.ok) throw new Error(`Health check failed (${response.status})`)
        const health = await response.json()
        if (health.status !== 'ok') throw new Error('Model service is not ready')
        if (isMounted) setApiStatus('online')
      } catch {
        if (isMounted) setApiStatus('offline')
      }
    }

    checkApi()
    const intervalId = window.setInterval(checkApi, 15000)

    return () => {
      isMounted = false
      window.clearInterval(intervalId)
    }
  }, [])

  const pageTitles = {
    overview: 'Overview',
    predict: 'New prediction',
    model: 'Model performance',
  }

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <a className="brand" href="#" onClick={(event) => { event.preventDefault(); setActiveView('overview') }}>
          <span className="brand-mark"><Icon name="spark" size={19} /></span>
          <span className="brand-copy"><strong>Pulse</strong><small>RETENTION INTELLIGENCE</small></span>
        </a>
        <div className="nav-caption">WORKSPACE</div>
        <nav className="main-nav" aria-label="Main navigation">
          {navigation.map((item) => (
            <button
              key={item.id}
              className={`nav-item ${activeView === item.id ? 'active' : ''}`}
              onClick={() => setActiveView(item.id)}
              aria-current={activeView === item.id ? 'page' : undefined}
            >
              <Icon name={item.icon} size={18} />
              <span>{item.label}</span>
              {item.id === 'predict' && <span className="nav-plus">+</span>}
            </button>
          ))}
        </nav>
        <div className="sidebar-bottom">
          <div className="sidebar-note">
            <div className="sidebar-note-icon"><Icon name="spark" size={17} /></div>
            <strong>Make every signal count.</strong>
            <p>Understand risk, then turn insight into action.</p>
          </div>
          <div className="profile">
            <div className="avatar">A</div>
            <div className="profile-copy"><strong>Analyst workspace</strong><span>Local preview</span></div>
            <span className="profile-menu" aria-hidden="true">···</span>
          </div>
        </div>
      </aside>

      <main className="main-area">
        <header className="topbar">
          <div className="breadcrumb"><span>Workspace</span><span className="breadcrumb-slash">/</span><strong>{pageTitles[activeView]}</strong></div>
          <div className="topbar-right">
            <span className={`connection-status ${apiStatus}`}>
              <span />
              {apiStatus === 'online' ? 'Model API connected' : apiStatus === 'checking' ? 'Checking model API' : 'Backend unavailable'}
            </span>
            <div className="top-avatar" title="Analyst workspace">A</div>
          </div>
        </header>
        <div className="page-content">
          {activeView === 'overview' && <Overview onNewPrediction={() => setActiveView('predict')} />}
          {activeView === 'predict' && <Prediction form={form} setForm={setForm} apiStatus={apiStatus} />}
          {activeView === 'model' && <ModelPerformance />}
          <footer className="page-footer">
            <span>Pulse <span className="footer-dot">·</span> Churn intelligence</span>
            <span>FastAPI · scikit-learn</span>
          </footer>
        </div>
      </main>
    </div>
  )
}

export default App
