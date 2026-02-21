import React, { useEffect, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import LoadingStepper from '../components/LoadingStepper'
import ScoreCard from '../components/ScoreCard'
import { getAnalysisResult } from '../api/analysisApi'
import { useAnalysisStore } from '../store/analysisStore'

const POLL_INTERVAL = 2000

export default function AnalysisDashboard() {
    const { currentAnalysis, setAnalysisResult } = useAnalysisStore()
    const [status, setStatus] = useState(null)
    const [error, setError] = useState('')
    const navigate = useNavigate()

    useEffect(() => {
        if (!currentAnalysis?.analysis_id) {
            navigate('/')
            return
        }

        const poll = async () => {
            try {
                const result = await getAnalysisResult(currentAnalysis.analysis_id)
                setStatus(result)

                if (result.status === 'completed') {
                    setAnalysisResult(result)
                    return
                }
                if (result.status === 'failed') {
                    setError(result.error || 'Analysis failed')
                    return
                }

                setTimeout(poll, POLL_INTERVAL)
            } catch (err) {
                setError(err.message)
            }
        }

        poll()
    }, [currentAnalysis])

    const isComplete = status?.status === 'completed'

    return (
        <div className="dashboard-page">
            <div className="dashboard-header slide-up">
                <h1 className="section-title">Analysis Dashboard</h1>
                <p className="section-subtitle">
                    {currentAnalysis?.domain
                        ? `Analyzing ${currentAnalysis.domain}`
                        : 'No active analysis'}
                </p>
            </div>

            {error && (
                <div className="error-banner glass-card fade-in">
                    <span className="error-icon">⚠️</span>
                    <span>{error}</span>
                    <button className="btn-secondary" onClick={() => navigate('/')}>
                        Try Again
                    </button>
                </div>
            )}

            <div className="dashboard-grid">
                <div className="glass-card progress-card slide-up" style={{ animationDelay: '0.1s' }}>
                    <h2 className="card-title">📊 Analysis Progress</h2>
                    <LoadingStepper
                        currentPhase={status?.phase || 'initializing'}
                        progress={status?.progress || 0}
                        isComplete={isComplete}
                    />
                </div>

                {isComplete && status?.lead_score && (
                    <div className="glass-card score-section slide-up" style={{ animationDelay: '0.2s' }}>
                        <h2 className="card-title">🎯 Lead Score</h2>
                        <ScoreCard score={status.lead_score} />
                    </div>
                )}

                {isComplete && (
                    <div className="dashboard-actions slide-up" style={{ animationDelay: '0.3s' }}>
                        <button
                            className="btn-primary"
                            onClick={() => navigate(`/report/${currentAnalysis.analysis_id}`)}
                        >
                            📄 View Full Report
                        </button>
                        <button
                            className="btn-secondary"
                            onClick={() => navigate(`/reasoning/${currentAnalysis.analysis_id}`)}
                        >
                            🧠 View Reasoning Trace
                        </button>
                        <button className="btn-secondary" onClick={() => navigate('/')}>
                            🔄 New Analysis
                        </button>
                    </div>
                )}
            </div>

            <style>{`
        .dashboard-page { max-width: 900px; margin: 0 auto; }

        .dashboard-header { margin-bottom: 2rem; }

        .error-banner {
          display: flex;
          align-items: center;
          gap: 1rem;
          padding: 1rem 1.5rem;
          margin-bottom: 1.5rem;
          background: var(--danger-bg);
          border-color: rgba(239, 68, 68, 0.3);
        }
        .error-icon { font-size: 1.2rem; }

        .dashboard-grid { display: flex; flex-direction: column; gap: 1.5rem; }

        .card-title {
          font-size: 1.1rem;
          font-weight: 600;
          margin-bottom: 1.25rem;
          color: var(--text-primary);
        }

        .progress-card { padding: 2rem; }

        .score-section { padding: 2rem; }

        .dashboard-actions {
          display: flex;
          gap: 1rem;
          flex-wrap: wrap;
        }

        @media (max-width: 768px) {
          .dashboard-actions { flex-direction: column; }
          .dashboard-actions .btn-primary,
          .dashboard-actions .btn-secondary { width: 100%; justify-content: center; }
        }
      `}</style>
        </div>
    )
}
