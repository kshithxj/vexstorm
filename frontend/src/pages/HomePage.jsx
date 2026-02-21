import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import DomainInput from '../components/DomainInput'
import { startAnalysis } from '../api/analysisApi'
import { useAnalysisStore } from '../store/analysisStore'

const SERVICE_OPTIONS = [
    'AI/ML', 'Cloud Migration', 'DevOps', 'Consulting',
    'Data Engineering', 'Cybersecurity', 'Product Development',
    'Platform Engineering', 'Staff Augmentation', 'Digital Transformation',
]

export default function HomePage() {
    const [domain, setDomain] = useState('')
    const [selectedServices, setSelectedServices] = useState([])
    const [loading, setLoading] = useState(false)
    const [error, setError] = useState('')
    const navigate = useNavigate()
    const { setCurrentAnalysis } = useAnalysisStore()

    const toggleService = (service) => {
        setSelectedServices(prev =>
            prev.includes(service)
                ? prev.filter(s => s !== service)
                : [...prev, service]
        )
    }

    const handleAnalyze = async () => {
        if (!domain.trim()) {
            setError('Please enter a company domain')
            return
        }
        setError('')
        setLoading(true)
        try {
            const result = await startAnalysis(domain.trim(), selectedServices)
            setCurrentAnalysis(result)
            navigate('/dashboard')
        } catch (err) {
            setError(err.message || 'Failed to start analysis')
        } finally {
            setLoading(false)
        }
    }

    return (
        <div className="home-page">
            <div className="hero-section slide-up">
                <div className="hero-badge">🚀 AI-Powered Intelligence</div>
                <h1 className="hero-title">
                    Enterprise Intelligence
                    <span className="hero-highlight"> Engine</span>
                </h1>
                <p className="hero-description">
                    Analyze any company domain — surface growth signals, tech stack insights,
                    hiring trends, and generate actionable outreach strategies in seconds.
                </p>
            </div>

            <div className="analysis-form glass-card slide-up" style={{ animationDelay: '0.15s' }}>
                <div className="form-section">
                    <label className="form-label">Company Domain</label>
                    <DomainInput value={domain} onChange={setDomain} onSubmit={handleAnalyze} />
                </div>

                <div className="form-section">
                    <label className="form-label">Service Catalog</label>
                    <p className="form-hint">Select the services you offer to tailor the analysis</p>
                    <div className="service-grid">
                        {SERVICE_OPTIONS.map(service => (
                            <button
                                key={service}
                                className={`service-chip ${selectedServices.includes(service) ? 'active' : ''}`}
                                onClick={() => toggleService(service)}
                            >
                                {service}
                            </button>
                        ))}
                    </div>
                </div>

                {error && <div className="error-msg">{error}</div>}

                <button
                    className="btn-primary analyze-btn"
                    onClick={handleAnalyze}
                    disabled={loading}
                >
                    {loading ? (
                        <>
                            <span className="spinner"></span>
                            Analyzing...
                        </>
                    ) : (
                        <>👉 Run Analysis</>
                    )}
                </button>
            </div>

            <div className="features-grid slide-up" style={{ animationDelay: '0.3s' }}>
                {[
                    { icon: '🌐', title: 'Website Intelligence', desc: 'Extract growth signals & tech stack from company websites' },
                    { icon: '📰', title: 'News Monitoring', desc: 'Classify recent news for funding, expansion & partnerships' },
                    { icon: '💼', title: 'Hiring Analysis', desc: 'Detect hiring velocity, tech investments & infra maturity' },
                    { icon: '🎯', title: 'Smart Scoring', desc: 'AI-powered lead scoring with full explainability' },
                ].map(f => (
                    <div key={f.title} className="feature-card glass-card">
                        <div className="feature-icon">{f.icon}</div>
                        <h3 className="feature-title">{f.title}</h3>
                        <p className="feature-desc">{f.desc}</p>
                    </div>
                ))}
            </div>

            <style>{`
        .home-page { max-width: 900px; margin: 0 auto; }

        .hero-section {
          text-align: center;
          padding: 3rem 0 2rem;
        }
        .hero-badge {
          display: inline-block;
          padding: 0.4rem 1rem;
          border-radius: 20px;
          font-size: 0.8rem;
          font-weight: 600;
          background: var(--accent-glow);
          color: var(--accent-secondary);
          border: 1px solid var(--glass-border);
          margin-bottom: 1.5rem;
        }
        .hero-title {
          font-size: 3rem;
          font-weight: 800;
          line-height: 1.1;
          color: var(--text-primary);
          margin-bottom: 1rem;
        }
        .hero-highlight {
          background: var(--gradient-accent);
          -webkit-background-clip: text;
          -webkit-text-fill-color: transparent;
          background-clip: text;
        }
        .hero-description {
          font-size: 1.1rem;
          color: var(--text-secondary);
          max-width: 600px;
          margin: 0 auto;
          line-height: 1.7;
        }

        .analysis-form {
          margin: 2rem 0;
          padding: 2rem;
        }
        .form-section { margin-bottom: 1.5rem; }
        .form-label {
          display: block;
          font-weight: 600;
          font-size: 0.95rem;
          margin-bottom: 0.5rem;
          color: var(--text-primary);
        }
        .form-hint {
          font-size: 0.85rem;
          color: var(--text-muted);
          margin-bottom: 0.75rem;
        }

        .service-grid {
          display: flex;
          flex-wrap: wrap;
          gap: 0.5rem;
        }
        .service-chip {
          padding: 0.5rem 1rem;
          border-radius: 20px;
          border: 1px solid var(--glass-border);
          background: transparent;
          color: var(--text-secondary);
          font-size: 0.85rem;
          font-family: inherit;
          cursor: pointer;
          transition: all 0.3s ease;
        }
        .service-chip:hover {
          border-color: var(--accent-primary);
          color: var(--accent-secondary);
        }
        .service-chip.active {
          background: var(--accent-glow);
          border-color: var(--accent-primary);
          color: var(--accent-secondary);
          font-weight: 600;
        }

        .error-msg {
          color: var(--danger);
          font-size: 0.9rem;
          margin-bottom: 1rem;
          padding: 0.5rem 1rem;
          background: var(--danger-bg);
          border-radius: 8px;
        }

        .analyze-btn {
          width: 100%;
          padding: 1rem;
          font-size: 1.1rem;
          justify-content: center;
        }

        .spinner {
          width: 18px;
          height: 18px;
          border: 2px solid rgba(255,255,255,0.3);
          border-top-color: #fff;
          border-radius: 50%;
          animation: spin 0.6s linear infinite;
        }
        @keyframes spin { to { transform: rotate(360deg); } }

        .features-grid {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
          gap: 1rem;
          margin: 2rem 0 3rem;
        }
        .feature-card {
          text-align: center;
          padding: 1.5rem 1rem;
        }
        .feature-icon { font-size: 2rem; margin-bottom: 0.75rem; }
        .feature-title {
          font-size: 1rem;
          font-weight: 600;
          margin-bottom: 0.5rem;
          color: var(--text-primary);
        }
        .feature-desc {
          font-size: 0.85rem;
          color: var(--text-secondary);
          line-height: 1.5;
        }

        @media (max-width: 768px) {
          .hero-title { font-size: 2rem; }
          .features-grid { grid-template-columns: 1fr 1fr; }
        }
      `}</style>
        </div>
    )
}
