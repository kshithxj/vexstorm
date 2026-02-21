import React from 'react'

export default function ScoreCard({ score }) {
    if (!score) return null

    const total = score.total_score || 0
    const grade = score.grade || 'C'
    const breakdown = score.breakdown || {}

    const getGradeClass = (g) => {
        if (g.startsWith('A')) return 'grade-A'
        if (g.startsWith('B')) return 'grade-B'
        if (g.startsWith('C')) return 'grade-C'
        if (g.startsWith('D')) return 'grade-D'
        return 'grade-F'
    }

    const circumference = 2 * Math.PI * 54
    const offset = circumference - (total / 100) * circumference

    return (
        <div className="score-card">
            <div className="score-visual">
                <svg className="score-ring" viewBox="0 0 120 120">
                    <circle cx="60" cy="60" r="54" fill="none" stroke="rgba(99,102,241,0.1)" strokeWidth="8" />
                    <circle
                        cx="60" cy="60" r="54"
                        fill="none"
                        stroke="url(#scoreGradient)"
                        strokeWidth="8"
                        strokeLinecap="round"
                        strokeDasharray={circumference}
                        strokeDashoffset={offset}
                        transform="rotate(-90 60 60)"
                        style={{ transition: 'stroke-dashoffset 1.5s ease-out' }}
                    />
                    <defs>
                        <linearGradient id="scoreGradient" x1="0%" y1="0%" x2="100%" y2="100%">
                            <stop offset="0%" stopColor="#6366f1" />
                            <stop offset="100%" stopColor="#10b981" />
                        </linearGradient>
                    </defs>
                </svg>
                <div className="score-center">
                    <span className="score-number">{Math.round(total)}</span>
                    <span className="score-max">/100</span>
                </div>
            </div>

            <div className="score-details">
                <div className={`grade-badge ${getGradeClass(grade)}`}>{grade}</div>
                <div className="breakdown-list">
                    {Object.entries(breakdown)
                        .filter(([k]) => k !== 'synthesis_bonus')
                        .map(([key, value]) => (
                            <div key={key} className="breakdown-item">
                                <span className="breakdown-label">{key.replace(/_/g, ' ')}</span>
                                <div className="breakdown-bar-bg">
                                    <div
                                        className="breakdown-bar"
                                        style={{ width: `${Math.min(value, 100)}%` }}
                                    ></div>
                                </div>
                                <span className="breakdown-value">{Math.round(value)}</span>
                            </div>
                        ))}
                </div>
            </div>

            <style>{`
        .score-card {
          display: flex;
          align-items: center;
          gap: 2rem;
          flex-wrap: wrap;
        }

        .score-visual {
          position: relative;
          width: 130px;
          height: 130px;
          flex-shrink: 0;
        }
        .score-ring { width: 100%; height: 100%; }
        .score-center {
          position: absolute;
          inset: 0;
          display: flex;
          flex-direction: column;
          align-items: center;
          justify-content: center;
        }
        .score-number {
          font-size: 2rem;
          font-weight: 800;
          color: var(--text-primary);
          line-height: 1;
        }
        .score-max {
          font-size: 0.8rem;
          color: var(--text-muted);
        }

        .score-details {
          flex: 1;
          display: flex;
          flex-direction: column;
          gap: 1rem;
          min-width: 200px;
        }

        .breakdown-list { display: flex; flex-direction: column; gap: 0.6rem; }
        .breakdown-item {
          display: flex;
          align-items: center;
          gap: 0.75rem;
        }
        .breakdown-label {
          font-size: 0.8rem;
          color: var(--text-secondary);
          text-transform: capitalize;
          width: 110px;
          flex-shrink: 0;
        }
        .breakdown-bar-bg {
          flex: 1;
          height: 6px;
          background: var(--glass-border);
          border-radius: 3px;
          overflow: hidden;
        }
        .breakdown-bar {
          height: 100%;
          background: var(--gradient-accent);
          border-radius: 3px;
          transition: width 1s ease-out;
        }
        .breakdown-value {
          font-size: 0.85rem;
          font-weight: 600;
          color: var(--text-primary);
          width: 30px;
          text-align: right;
        }
      `}</style>
        </div>
    )
}
