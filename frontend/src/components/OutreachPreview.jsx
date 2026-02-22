import React, { useState } from 'react'

export default function OutreachPreview({ plan }) {
  const [activeEmail, setActiveEmail] = useState(0)

  if (!plan) return null

  if (plan.status === 'rejected') {
    return (
      <div className="outreach-preview">
        <div className="glass-card" style={{ borderLeft: '4px solid #ef4444' }}>
          <h3 className="outreach-subtitle" style={{ color: '#ef4444' }}>⚠️ Outreach Rejected</h3>
          <p style={{ color: 'var(--text-secondary)', lineHeight: '1.6' }}>
            {plan.message || "This lead did not meet the minimum score threshold for outreach strategy generation."}
          </p>
        </div>
      </div>
    )
  }

  const emails = plan.email_drafts || []

  return (
    <div className="outreach-preview">
      <div className="outreach-meta glass-card">
        <div className="meta-grid">
          <div className="meta-item">
            <span className="meta-label">Approach</span>
            <span className="meta-value">{plan.approach || 'N/A'}</span>
          </div>
          <div className="meta-item">
            <span className="meta-label">Timing</span>
            <span className="meta-value">{plan.timing || 'N/A'}</span>
          </div>
          <div className="meta-item">
            <span className="meta-label">Channels</span>
            <div className="channel-tags">
              {(plan.channels || []).map(ch => (
                <span key={ch} className="tag">{ch}</span>
              ))}
            </div>
          </div>
        </div>
      </div>

      {plan.talking_points?.length > 0 && (
        <div className="glass-card" style={{ marginTop: '1rem' }}>
          <h3 className="outreach-subtitle">💬 Talking Points</h3>
          <ul className="talking-points">
            {plan.talking_points.map((tp, i) => (
              <li key={i}>{tp}</li>
            ))}
          </ul>
        </div>
      )}

      {plan.sequence?.length > 0 && (
        <div className="glass-card" style={{ marginTop: '1rem' }}>
          <h3 className="outreach-subtitle">📅 Multi-Channel Sequence</h3>
          <div className="sequence-timeline">
            {plan.sequence.map((step, i) => (
              <div key={i} className="sequence-step">
                <div className="step-day">Day {step.day}</div>
                <div className="step-content">
                  <span className="step-channel tag">{step.channel}</span>
                  <p className="step-action">{step.action}</p>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {emails.length > 0 && (
        <div className="glass-card email-section" style={{ marginTop: '1rem' }}>
          <h3 className="outreach-subtitle">✉️ Email Drafts</h3>
          <div className="email-tabs">
            {emails.map((_, i) => (
              <button
                key={i}
                className={`email-tab ${activeEmail === i ? 'active' : ''}`}
                onClick={() => setActiveEmail(i)}
              >
                {i === 0 ? 'Initial' : `Follow-up ${i}`}
              </button>
            ))}
          </div>
          {emails[activeEmail] && (
            <div className="email-preview">
              <div className="email-header">
                <span className="email-label">Subject:</span>
                <span className="email-subject">{emails[activeEmail].subject}</span>
              </div>
              <pre className="email-body">{emails[activeEmail].body}</pre>
            </div>
          )}
        </div>
      )}

      <style>{`
        .outreach-preview { }

        .meta-grid {
          display: grid;
          grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
          gap: 1rem;
        }
        .meta-item { display: flex; flex-direction: column; gap: 0.25rem; }
        .meta-label {
          font-size: 0.75rem;
          color: var(--text-muted);
          text-transform: uppercase;
          letter-spacing: 0.05em;
        }
        .meta-value {
          font-size: 0.9rem;
          color: var(--text-primary);
          font-weight: 500;
        }
        .channel-tags { display: flex; gap: 0.5rem; flex-wrap: wrap; }

        .outreach-subtitle {
          font-size: 1rem;
          font-weight: 600;
          margin-bottom: 0.75rem;
          color: var(--text-primary);
        }

        .talking-points {
          list-style: none;
          padding: 0;
        }
        .talking-points li {
          padding: 0.5rem 0;
          padding-left: 1.25rem;
          position: relative;
          font-size: 0.9rem;
          color: var(--text-secondary);
          line-height: 1.5;
        }
        .talking-points li::before {
          content: '▸';
          position: absolute;
          left: 0;
          color: var(--accent-primary);
        }

        .sequence-timeline {
            display: flex;
            flex-direction: column;
            gap: 1rem;
            margin-top: 0.5rem;
        }
        .sequence-step {
            display: flex;
            gap: 1rem;
            align-items: flex-start;
            padding-bottom: 1rem;
            border-bottom: 1px solid var(--glass-border);
        }
        .sequence-step:last-child {
            border-bottom: none;
            padding-bottom: 0;
        }
        .step-day {
            min-width: 60px;
            font-size: 0.85rem;
            font-weight: 600;
            color: var(--text-muted);
            padding-top: 0.2rem;
        }
        .step-content {
            display: flex;
            flex-direction: column;
            gap: 0.5rem;
        }
        .step-action {
            font-size: 0.9rem;
            color: var(--text-secondary);
            margin: 0;
            line-height: 1.5;
        }

        .email-tabs {
          display: flex;
          gap: 0.5rem;
          margin-bottom: 1rem;
        }
        .email-tab {
          padding: 0.4rem 1rem;
          border-radius: 8px;
          border: 1px solid var(--glass-border);
          background: transparent;
          color: var(--text-secondary);
          font-size: 0.85rem;
          font-family: inherit;
          cursor: pointer;
          transition: all 0.3s ease;
        }
        .email-tab.active {
          background: var(--accent-glow);
          border-color: var(--accent-primary);
          color: var(--accent-secondary);
        }

        .email-preview {
          background: var(--input-bg);
          border-radius: 10px;
          padding: 1.25rem;
        }
        .email-header {
          display: flex;
          gap: 0.5rem;
          margin-bottom: 1rem;
          padding-bottom: 0.75rem;
          border-bottom: 1px solid var(--glass-border);
        }
        .email-label {
          font-size: 0.8rem;
          color: var(--text-muted);
          font-weight: 600;
        }
        .email-subject {
          font-size: 0.9rem;
          color: var(--text-primary);
          font-weight: 500;
        }
        .email-body {
          font-size: 0.9rem;
          color: var(--text-secondary);
          line-height: 1.7;
          white-space: pre-wrap;
          font-family: inherit;
          margin: 0;
        }
      `}</style>
    </div>
  )
}
