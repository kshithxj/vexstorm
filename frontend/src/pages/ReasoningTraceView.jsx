import React, { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { getAnalysisResult } from '../api/analysisApi'

export default function ReasoningTraceView() {
    const { id } = useParams()
    const navigate = useNavigate()
    const [report, setReport] = useState(null)
    const [loading, setLoading] = useState(true)

    useEffect(() => {
        const fetchReport = async () => {
            try {
                const result = await getAnalysisResult(id)
                setReport(result)
            } catch (err) {
                console.error('Failed to load report:', err)
            } finally {
                setLoading(false)
            }
        }
        fetchReport()
    }, [id])

    if (loading) {
        return (
            <div className="loading-screen">
                <div className="spinner-lg"></div>
                <p>Loading reasoning trace...</p>
            </div>
        )
    }

    const trace = report?.reasoning_trace || []

    const getConfidenceClass = (conf) => {
        if (!conf) return 'tag-medium'
        const c = conf.toLowerCase()
        if (c === 'high') return 'tag-high'
        if (c === 'low') return 'tag-low'
        return 'tag-medium'
    }

    const getImpactColor = (impact) => {
        if (impact > 0) return '#10b981'
        if (impact < 0) return '#ef4444'
        return '#6b6b8a'
    }

    return (
        <div className="reasoning-page">
            <div className="reasoning-header slide-up">
                <button className="btn-secondary" onClick={() => navigate(`/report/${id}`)}>
                    ← Back to Report
                </button>
                <h1 className="section-title" style={{ marginTop: '1rem' }}>🧠 Reasoning Trace</h1>
                <p className="section-subtitle">
                    Signal → Source → Confidence → Score Impact — Full audit trail of the analysis
                </p>
            </div>

            {trace.length === 0 ? (
                <div className="glass-card" style={{ textAlign: 'center', padding: '3rem' }}>
                    <p className="no-trace-text">No reasoning trace available for this analysis.</p>
                    <p style={{ fontSize: '0.85rem', color: 'var(--text-muted)', marginTop: '0.5rem' }}>
                        Configure OPENAI_API_KEY in your .env to enable AI reasoning.
                    </p>
                </div>
            ) : (
                <div className="trace-list">
                    {trace.map((step, i) => (
                        <div
                            key={i}
                            className="trace-card glass-card slide-up"
                            style={{ animationDelay: `${i * 0.08}s` }}
                        >
                            <div className="trace-header">
                                <div className="trace-index">{i + 1}</div>
                                <div className="trace-signal">
                                    <h3 className="trace-signal-title">{step.signal}</h3>
                                    <span className="trace-source">{step.source}</span>
                                </div>
                                <span className={`tag ${getConfidenceClass(step.confidence)}`}>
                                    {step.confidence}
                                </span>
                            </div>

                            <div className="trace-body">
                                <p className="trace-reasoning">{step.reasoning}</p>
                            </div>

                            <div className="trace-footer">
                                <div className="trace-impact">
                                    <span className="impact-label">Score Impact</span>
                                    <span
                                        className="impact-value"
                                        style={{ color: getImpactColor(step.score_impact) }}
                                    >
                                        {step.score_impact > 0 ? '+' : ''}
                                        {step.score_impact?.toFixed(1) || '0.0'}
                                    </span>
                                </div>
                                <div className="impact-bar-wrapper">
                                    <div
                                        className="impact-bar"
                                        style={{
                                            width: `${Math.min(Math.abs(step.score_impact || 0) * 10, 100)}%`,
                                            backgroundColor: getImpactColor(step.score_impact),
                                        }}
                                    ></div>
                                </div>
                            </div>
                        </div>
                    ))}
                </div>
            )}

            <style>{`
        .reasoning-page { max-width: 800px; margin: 0 auto; }

        .reasoning-header { margin-bottom: 2rem; }

        .trace-list { display: flex; flex-direction: column; gap: 1rem; }

        .trace-card {
          padding: 1.5rem;
          transition: all 0.3s ease;
        }
        .trace-card:hover {
          border-color: var(--accent-primary);
        }

        .trace-header {
          display: flex;
          align-items: flex-start;
          gap: 1rem;
          margin-bottom: 1rem;
        }
        .trace-index {
          width: 32px;
          height: 32px;
          border-radius: 8px;
          background: var(--gradient-accent);
          color: #fff;
          display: flex;
          align-items: center;
          justify-content: center;
          font-weight: 700;
          font-size: 0.85rem;
          flex-shrink: 0;
        }
        .trace-signal { flex: 1; }
        .trace-signal-title {
          font-size: 1rem;
          font-weight: 600;
          color: var(--text-primary);
          margin-bottom: 0.25rem;
        }
        .trace-source {
          font-size: 0.8rem;
          color: var(--text-muted);
        }

        .trace-body { margin-bottom: 1rem; }
        .trace-reasoning {
          font-size: 0.9rem;
          color: var(--text-secondary);
          line-height: 1.6;
          padding-left: 2.75rem;
        }

        .trace-footer {
          display: flex;
          align-items: center;
          gap: 1rem;
          padding-left: 2.75rem;
        }
        .trace-impact {
          display: flex;
          flex-direction: column;
          gap: 0.15rem;
          min-width: 90px;
        }
        .impact-label {
          font-size: 0.7rem;
          color: var(--text-muted);
          text-transform: uppercase;
          letter-spacing: 0.05em;
        }
        .impact-value {
          font-size: 1.1rem;
          font-weight: 700;
        }

        .impact-bar-wrapper {
          flex: 1;
          height: 6px;
          background: var(--glass-border);
          border-radius: 3px;
          overflow: hidden;
        }
        .impact-bar {
          height: 100%;
          border-radius: 3px;
          transition: width 0.8s ease-out;
        }

        .no-trace-text {
          font-size: 1.1rem;
          color: var(--text-secondary);
        }

        .loading-screen {
          display: flex;
          flex-direction: column;
          align-items: center;
          justify-content: center;
          height: 60vh;
          gap: 1rem;
          color: var(--text-secondary);
        }
        .spinner-lg {
          width: 40px;
          height: 40px;
          border: 3px solid var(--glass-border);
          border-top-color: var(--accent-primary);
          border-radius: 50%;
          animation: spin 0.8s linear infinite;
        }
        @keyframes spin { to { transform: rotate(360deg); } }
      `}</style>
        </div>
    )
}
