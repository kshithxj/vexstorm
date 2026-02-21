import React from 'react'

const TYPE_CONFIG = {
    growth: { icon: '📈', color: '#10b981', bgColor: 'rgba(16, 185, 129, 0.1)' },
    tech: { icon: '⚙️', color: '#6366f1', bgColor: 'rgba(99, 102, 241, 0.1)' },
    market: { icon: '🌍', color: '#f59e0b', bgColor: 'rgba(245, 158, 11, 0.1)' },
    default: { icon: '📌', color: '#818cf8', bgColor: 'rgba(129, 140, 248, 0.1)' },
}

export default function SignalCard({ signal, type = 'default' }) {
    const config = TYPE_CONFIG[type] || TYPE_CONFIG.default
    const strength = signal.strength || signal.confidence || 'medium'

    return (
        <div className="signal-card glass-card">
            <div className="signal-header">
                <span className="signal-icon" style={{ background: config.bgColor }}>
                    {config.icon}
                </span>
                <span className={`tag tag-${strength}`}>{strength}</span>
            </div>
            <h3 className="signal-title">{signal.signal || signal.title || 'Signal'}</h3>
            {signal.evidence && (
                <p className="signal-evidence">{signal.evidence}</p>
            )}
            {signal.source && (
                <span className="signal-source">Source: {signal.source}</span>
            )}

            <style>{`
        .signal-card { padding: 1.25rem; }
        .signal-header {
          display: flex;
          align-items: center;
          justify-content: space-between;
          margin-bottom: 0.75rem;
        }
        .signal-icon {
          width: 36px;
          height: 36px;
          border-radius: 10px;
          display: flex;
          align-items: center;
          justify-content: center;
          font-size: 1.1rem;
        }
        .signal-title {
          font-size: 0.95rem;
          font-weight: 600;
          color: var(--text-primary);
          margin-bottom: 0.5rem;
          line-height: 1.4;
        }
        .signal-evidence {
          font-size: 0.85rem;
          color: var(--text-secondary);
          line-height: 1.5;
          margin-bottom: 0.5rem;
        }
        .signal-source {
          font-size: 0.75rem;
          color: var(--text-muted);
        }
      `}</style>
        </div>
    )
}
