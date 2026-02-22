import React, { useEffect, useState } from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import SignalCard from '../components/SignalCard'
import ScoreCard from '../components/ScoreCard'
import OutreachPreview from '../components/OutreachPreview'
import TimelineEvents from '../components/TimelineEvents'
import CompetitiveInsightsCard from '../components/CompetitiveInsightsCard'
import { getAnalysisResult } from '../api/analysisApi'

export default function ReportView() {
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
                <p>Loading report...</p>
            </div>
        )
    }

    if (!report) {
        return (
            <div className="glass-card" style={{ textAlign: 'center', padding: '3rem' }}>
                <h2>Report not found</h2>
                <button className="btn-primary" onClick={() => navigate('/')} style={{ marginTop: '1rem' }}>
                    Go Home
                </button>
            </div>
        )
    }

    const overview = report.company_overview || {}

    return (
        <div className="report-page">
            {/* Header */}
            <div className="report-header slide-up">
                <div className="report-header-top">
                    <button className="btn-secondary" onClick={() => navigate('/dashboard')}>
                        ← Back
                    </button>
                    <button
                        className="btn-secondary"
                        onClick={() => navigate(`/reasoning/${id}`)}
                    >
                        🧠 Reasoning Trace
                    </button>
                </div>
                <h1 className="section-title">Intelligence Report</h1>
                <p className="section-subtitle">
                    {report.domain} — Completed in {report.elapsed_seconds}s
                </p>
            </div>

            {/* Company Overview */}
            <section className="report-section glass-card slide-up" style={{ animationDelay: '0.1s' }}>
                <h2 className="card-title">🏢 Company Overview</h2>
                <div className="overview-grid">
                    <div className="overview-item">
                        <span className="overview-label">Company</span>
                        <span className="overview-value">{overview.name || report.domain}</span>
                    </div>
                    <div className="overview-item">
                        <span className="overview-label">Industry</span>
                        <span className="overview-value">{overview.industry || 'N/A'}</span>
                    </div>
                    <div className="overview-item">
                        <span className="overview-label">Stage</span>
                        <span className="overview-value">{overview.stage || 'N/A'}</span>
                    </div>
                </div>
                {overview.description && (
                    <p className="overview-desc">{overview.description}</p>
                )}
            </section>

            {/* Lead Score */}
            {report.lead_score && (
                <section className="report-section glass-card slide-up" style={{ animationDelay: '0.15s' }}>
                    <h2 className="card-title">🎯 Lead Score</h2>
                    <ScoreCard score={report.lead_score} />
                    {report.score_explanation && (
                        <p className="score-explanation">{report.score_explanation}</p>
                    )}
                </section>
            )}

            {/* Growth Signals */}
            {report.growth_signals?.length > 0 && (
                <section className="report-section slide-up" style={{ animationDelay: '0.2s' }}>
                    <h2 className="section-title">📈 Growth Signals</h2>
                    <div className="signals-grid">
                        {report.growth_signals.map((s, i) => (
                            <SignalCard key={i} signal={s} type="growth" />
                        ))}
                    </div>
                </section>
            )}

            {/* Tech Signals */}
            {report.tech_signals?.length > 0 && (
                <section className="report-section slide-up" style={{ animationDelay: '0.25s' }}>
                    <h2 className="section-title">⚙️ Tech Signals</h2>
                    <div className="signals-grid">
                        {report.tech_signals.map((s, i) => (
                            <SignalCard key={i} signal={s} type="tech" />
                        ))}
                    </div>
                </section>
            )}

            {/* Market Signals */}
            {report.market_signals?.length > 0 && (
                <section className="report-section slide-up" style={{ animationDelay: '0.3s' }}>
                    <h2 className="section-title">🌍 Market Signals</h2>
                    <div className="signals-grid">
                        {report.market_signals.map((s, i) => (
                            <SignalCard key={i} signal={s} type="market" />
                        ))}
                    </div>
                </section>
            )}

            {/* Competitive Positioning */}
            {report.competitive_positioning && report.competitive_positioning.competitors_detected?.length > 0 && (
                <section className="report-section slide-up" style={{ animationDelay: '0.32s' }}>
                    <h2 className="section-title">⚔️ Competitive Strategy</h2>
                    <CompetitiveInsightsCard positioning={report.competitive_positioning} />
                </section>
            )}

            {/* Why Now */}
            {report.why_now && (
                <section className="report-section glass-card slide-up" style={{ animationDelay: '0.35s' }}>
                    <h2 className="card-title">⏰ Why Now</h2>
                    <p className="why-now-text">{report.why_now}</p>
                </section>
            )}

            {/* Outreach Plan */}
            {report.outreach_plan && (
                <section className="report-section slide-up" style={{ animationDelay: '0.4s' }}>
                    <h2 className="section-title">📤 Outreach Plan</h2>
                    <OutreachPreview plan={report.outreach_plan} />
                </section>
            )}

            <style>{`
        .report-page { max-width: 900px; margin: 0 auto; }

        .report-header { margin-bottom: 2rem; }
        .report-header-top {
          display: flex;
          justify-content: space-between;
          margin-bottom: 1.5rem;
        }

        .report-section { margin-bottom: 1.5rem; }

        .card-title {
          font-size: 1.1rem;
          font-weight: 600;
          margin-bottom: 1rem;
          color: var(--text-primary);
        }

        .overview-grid {
          display: grid;
          grid-template-columns: repeat(3, 1fr);
          gap: 1rem;
          margin-bottom: 1rem;
        }
        .overview-item { display: flex; flex-direction: column; gap: 0.25rem; }
        .overview-label {
          font-size: 0.8rem;
          font-weight: 500;
          color: var(--text-muted);
          text-transform: uppercase;
          letter-spacing: 0.05em;
        }
        .overview-value {
          font-size: 1.05rem;
          font-weight: 600;
          color: var(--text-primary);
        }
        .overview-desc {
          font-size: 0.95rem;
          color: var(--text-secondary);
          line-height: 1.6;
          padding-top: 0.5rem;
          border-top: 1px solid var(--glass-border);
        }

        .score-explanation {
          margin-top: 1rem;
          padding-top: 1rem;
          border-top: 1px solid var(--glass-border);
          font-size: 0.9rem;
          color: var(--text-secondary);
          line-height: 1.6;
        }

        .signals-grid {
          display: grid;
          grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
          gap: 1rem;
        }

        .why-now-text {
          font-size: 1rem;
          color: var(--text-secondary);
          line-height: 1.7;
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

        @media (max-width: 768px) {
          .overview-grid { grid-template-columns: 1fr; }
          .signals-grid { grid-template-columns: 1fr; }
        }
      `}</style>
        </div>
    )
}
