import React, { useState } from 'react'
import { useNavigate } from 'react-router-dom'
import DomainInput from '../components/DomainInput'
import DiscoveryResults from '../components/DiscoveryResults'
import { startAnalysis } from '../api/analysisApi'
import { runDiscovery } from '../api/discoveryApi'
import { useAnalysisStore } from '../store/analysisStore'

const ANALYSIS_SERVICE_OPTIONS = [
  'AI/ML', 'Cloud Migration', 'DevOps', 'Consulting',
  'Data Engineering', 'Cybersecurity', 'Product Development',
  'Platform Engineering', 'Staff Augmentation', 'Digital Transformation',
]

const DISCOVERY_SERVICE_OPTIONS = [
  'Application Development',
  'AI & Data Analytics',
  'Cloud & DevOps',
  'Digital Transformation'
]

export default function HomePage() {
  const [activeTab, setActiveTab] = useState('discovery') // 'discovery' or 'single'

  // Single Analysis State
  const [domain, setDomain] = useState('')
  const [analysisServices, setAnalysisServices] = useState([])
  const [analysisLoading, setAnalysisLoading] = useState(false)
  const [analysisError, setAnalysisError] = useState('')

  // Discovery State
  const [discoveryServices, setDiscoveryServices] = useState([])
  const [discoveryLoading, setDiscoveryLoading] = useState(false)
  const [discoveryError, setDiscoveryError] = useState('')
  const [prospects, setProspects] = useState([])

  const navigate = useNavigate()
  const { setCurrentAnalysis } = useAnalysisStore()

  const toggleAnalysisService = (service) => {
    setAnalysisServices(prev => prev.includes(service) ? prev.filter(s => s !== service) : [...prev, service])
  }

  const toggleDiscoveryService = (service) => {
    setDiscoveryServices(prev => prev.includes(service) ? prev.filter(s => s !== service) : [...prev, service])
  }

  // HANDLERS
  const handleAnalyzeSingleCompany = async (targetDomainUrl = domain) => {
    if (!targetDomainUrl.trim()) {
      setAnalysisError('Please enter a company domain')
      return
    }
    setAnalysisError('')
    setAnalysisLoading(true)
    try {
      const result = await startAnalysis(targetDomainUrl.trim(), analysisServices)
      setCurrentAnalysis(result)
      navigate('/dashboard')
    } catch (err) {
      setAnalysisError(err.message || 'Failed to start analysis')
    } finally {
      setAnalysisLoading(false)
    }
  }

  const handleRunDiscovery = async () => {
    if (discoveryServices.length === 0) {
      setDiscoveryError('Please select at least one service offering to discover prospects.')
      return
    }
    setDiscoveryError('')
    setDiscoveryLoading(true)
    setProspects([])
    try {
      const result = await runDiscovery(discoveryServices)
      setProspects(result.prospects || [])
    } catch (err) {
      setDiscoveryError(err.message || 'Failed to run discovery engine')
    } finally {
      setDiscoveryLoading(false)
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
          Dynamically discover hot prospects scanning the real-time web, or deep-dive analyze a single company domain.
        </p>
      </div>

      <div className="workflow-tabs-container slide-up" style={{ animationDelay: '0.1s' }}>
        <div className="workflow-tabs">
          <button
            className={`tab-btn ${activeTab === 'discovery' ? 'active' : ''}`}
            onClick={() => setActiveTab('discovery')}
          >
            🌐 Discover Prospects (Real-time)
          </button>
          <button
            className={`tab-btn ${activeTab === 'single' ? 'active' : ''}`}
            onClick={() => setActiveTab('single')}
          >
            🎯 Analyze Single Company
          </button>
        </div>
      </div>

      <div className="workflow-content glass-card slide-up" style={{ animationDelay: '0.15s' }}>
        {activeTab === 'discovery' && (
          <div className="discovery-workflow">
            <div className="form-section">
              <label className="form-label">DataVex Core Services</label>
              <p className="form-hint">Select your firm's offerings. The Discovery Engine will autonomously scan live news, job boards, and the web to find right-fit target companies.</p>
              <div className="service-grid">
                {DISCOVERY_SERVICE_OPTIONS.map(service => (
                  <button
                    key={service}
                    className={`service-chip ${discoveryServices.includes(service) ? 'active' : ''}`}
                    onClick={() => toggleDiscoveryService(service)}
                  >
                    {service}
                  </button>
                ))}
              </div>
            </div>

            {discoveryError && <div className="error-msg">{discoveryError}</div>}

            <button
              className="btn-primary analyze-btn"
              onClick={handleRunDiscovery}
              disabled={discoveryLoading}
            >
              {discoveryLoading ? (
                <>
                  <span className="spinner"></span>
                  Scanning the Internet for Leads...
                </>
              ) : (
                <>🔍 Run Live Discovery Engine</>
              )}
            </button>

            {prospects.length > 0 && (
              <DiscoveryResults
                prospects={prospects}
                onAnalyzeCompany={handleAnalyzeSingleCompany}
              />
            )}
          </div>
        )}

        {activeTab === 'single' && (
          <div className="single-analysis-workflow">
            <div className="form-section">
              <label className="form-label">Target Company Domain</label>
              <p className="form-hint">Run a deep 360° intelligence analysis on a specific account.</p>
              <DomainInput value={domain} onChange={setDomain} onSubmit={() => handleAnalyzeSingleCompany(domain)} />
            </div>

            <div className="form-section">
              <label className="form-label">Service Focus Array (Optional)</label>
              <div className="service-grid">
                {ANALYSIS_SERVICE_OPTIONS.map(service => (
                  <button
                    key={service}
                    className={`service-chip ${analysisServices.includes(service) ? 'active' : ''}`}
                    onClick={() => toggleAnalysisService(service)}
                  >
                    {service}
                  </button>
                ))}
              </div>
            </div>

            {analysisError && <div className="error-msg">{analysisError}</div>}

            <button
              className="btn-primary analyze-btn"
              onClick={() => handleAnalyzeSingleCompany(domain)}
              disabled={analysisLoading}
            >
              {analysisLoading ? (
                <>
                  <span className="spinner"></span>
                  Analyzing Deep Intel...
                </>
              ) : (
                <>👉 Generate Intelligence Dossier</>
              )}
            </button>
          </div>
        )}
      </div>

      <div className="features-grid slide-up" style={{ animationDelay: '0.3s' }}>
        {[
          { icon: '🌐', title: 'Real-time Web Discovery', desc: 'Finds companies instantly via Live News & Signals' },
          { icon: '📰', title: 'News Monitoring', desc: 'Classifies recent news for funding, expansion & partnerships' },
          { icon: '💼', title: 'Hiring Analysis', desc: 'Detects hiring velocity, tech investments & infra maturity' },
          { icon: '🎯', title: 'Smart Scoring', desc: 'AI-powered match scoring with explicit urgency reasoning' },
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
          padding: 2.5rem 0 1.5rem;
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

        .workflow-tabs-container {
            display: flex;
            justify-content: center;
            margin-bottom: -1rem;
            position: relative;
            z-index: 10;
        }
        .workflow-tabs {
            display: flex;
            background: rgba(15, 23, 42, 0.8);
            border: 1px solid var(--glass-border);
            border-bottom: none;
            border-radius: 12px 12px 0 0;
            overflow: hidden;
            backdrop-filter: blur(10px);
        }
        .tab-btn {
            background: transparent;
            border: none;
            padding: 1rem 2rem;
            color: var(--text-secondary);
            font-size: 1rem;
            font-weight: 600;
            font-family: inherit;
            cursor: pointer;
            transition: all 0.3s ease;
            position: relative;
        }
        .tab-btn:hover { color: var(--text-primary); background: rgba(255,255,255,0.05); }
        .tab-btn.active { color: var(--accent-secondary); background: rgba(59, 130, 246, 0.1); }
        .tab-btn.active::after {
            content: ''; position: absolute; bottom: 0; left: 0; right: 0;
            height: 3px; background: var(--gradient-accent);
        }

        .workflow-content { padding: 2.5rem 2rem; }
        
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
          line-height: 1.4;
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
          .workflow-tabs { flex-direction: column; width: 100%; border-radius: 12px; margin-bottom: 1rem; }
          .tab-btn.active::after { display: none; }
          .tab-btn.active { border-left: 3px solid var(--accent-primary); }
        }
      `}</style>
    </div>
  )
}
