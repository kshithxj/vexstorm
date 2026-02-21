import React from 'react'

const PHASES = [
    { key: 'initializing', label: 'Initializing', icon: '🔄' },
    { key: 'data_collection', label: 'Collecting Intelligence', icon: '🌐' },
    { key: 'ai_synthesis', label: 'AI Synthesis', icon: '🤖' },
    { key: 'scoring', label: 'Scoring Analysis', icon: '🎯' },
    { key: 'reasoning_outreach', label: 'Reasoning & Outreach', icon: '🧠' },
    { key: 'completed', label: 'Report Ready', icon: '✅' },
]

export default function LoadingStepper({ currentPhase, progress = 0, isComplete }) {
    const currentIndex = PHASES.findIndex(p => p.key === currentPhase)

    return (
        <div className="loading-stepper">
            <div className="progress-bar-wrapper">
                <div
                    className="progress-bar-fill"
                    style={{ width: `${isComplete ? 100 : progress}%` }}
                ></div>
            </div>
            <span className="progress-percent">{isComplete ? 100 : progress}%</span>

            <div className="stepper-list">
                {PHASES.map((phase, i) => {
                    let status = 'pending'
                    if (isComplete || i < currentIndex) status = 'done'
                    else if (i === currentIndex) status = 'active'

                    return (
                        <div key={phase.key} className={`stepper-item ${status}`}>
                            <div className="stepper-icon">
                                {status === 'done' ? '✓' : phase.icon}
                            </div>
                            <span className="stepper-label">{phase.label}</span>
                            {status === 'active' && (
                                <div className="stepper-pulse"></div>
                            )}
                        </div>
                    )
                })}
            </div>

            <style>{`
        .loading-stepper { }

        .progress-bar-wrapper {
          height: 8px;
          background: var(--glass-border);
          border-radius: 4px;
          overflow: hidden;
          margin-bottom: 0.5rem;
        }
        .progress-bar-fill {
          height: 100%;
          background: var(--gradient-accent);
          border-radius: 4px;
          transition: width 0.8s ease-out;
        }
        .progress-percent {
          font-size: 0.85rem;
          font-weight: 600;
          color: var(--accent-secondary);
          display: block;
          margin-bottom: 1.5rem;
        }

        .stepper-list { display: flex; flex-direction: column; gap: 0.75rem; }

        .stepper-item {
          display: flex;
          align-items: center;
          gap: 0.75rem;
          padding: 0.6rem 0.75rem;
          border-radius: 10px;
          transition: all 0.3s ease;
          position: relative;
        }
        .stepper-item.active {
          background: var(--accent-glow);
        }
        .stepper-item.done { opacity: 0.7; }
        .stepper-item.pending { opacity: 0.35; }

        .stepper-icon {
          width: 32px;
          height: 32px;
          border-radius: 8px;
          display: flex;
          align-items: center;
          justify-content: center;
          font-size: 0.9rem;
          background: var(--glass-bg);
          border: 1px solid var(--glass-border);
          flex-shrink: 0;
        }
        .stepper-item.done .stepper-icon {
          background: var(--gradient-success);
          color: #fff;
          border: none;
          font-weight: 700;
        }
        .stepper-item.active .stepper-icon {
          background: var(--gradient-accent);
          color: #fff;
          border: none;
        }

        .stepper-label {
          font-size: 0.9rem;
          font-weight: 500;
          color: var(--text-primary);
        }
        .stepper-item.pending .stepper-label { color: var(--text-muted); }

        .stepper-pulse {
          width: 8px;
          height: 8px;
          border-radius: 50%;
          background: var(--accent-primary);
          animation: blink 1.2s ease-in-out infinite;
          margin-left: auto;
        }
        @keyframes blink {
          0%, 100% { opacity: 0.3; }
          50% { opacity: 1; }
        }
      `}</style>
        </div>
    )
}
