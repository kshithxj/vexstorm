import React from 'react'

export default function CompetitiveInsightsCard({ positioning }) {
    if (!positioning || !positioning.competitors_detected || positioning.competitors_detected.length === 0) {
        return null
    }

    return (
        <div className="competitive-card glass-card">
            <h3 className="card-title">🔍 Competitive Positioning</h3>
            <p className="card-subtitle">Real-time dynamic analysis of immediate market competitors.</p>

            <div className="competitors-list">
                <span className="section-label">Discovered Competitors</span>
                <div className="competitor-tags">
                    {positioning.competitors_detected.map((c, i) => (
                        <a
                            key={i}
                            href={`https://${c.domain}`}
                            target="_blank"
                            rel="noreferrer"
                            className="competitor-badge"
                        >
                            {c.name}
                        </a>
                    ))}
                </div>
            </div>

            <div className="gaps-section">
                <div className="gap-box">
                    <span className="section-label text-warning">⚠️ Capability Gaps Detected</span>
                    <ul className="gap-list">
                        {positioning.capability_gaps.map((gap, i) => (
                            <li key={i}>{gap}</li>
                        ))}
                        {positioning.capability_gaps.length === 0 && (
                            <li className="text-muted">No major capability gaps detected against immediate competitors.</li>
                        )}
                    </ul>
                </div>

                <div className="gap-box">
                    <span className="section-label text-success">💡 Strategic Opportunities</span>
                    <ul className="gap-list">
                        {positioning.strategic_opportunities.map((opp, i) => (
                            <li key={i}>{opp}</li>
                        ))}
                    </ul>
                </div>
            </div>

            <style>{`
                .competitive-card { padding: 1.5rem; }
                .card-title { font-size: 1.15rem; font-weight: 600; color: var(--text-primary); margin-bottom: 0.2rem; }
                .card-subtitle { font-size: 0.85rem; color: var(--text-muted); margin-bottom: 1.5rem; }

                .section-label { display: block; font-size: 0.85rem; font-weight: 600; text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.8rem; color: var(--text-secondary); }
                .text-warning { color: #fbbf24; }
                .text-success { color: #34d399; }

                .competitors-list { margin-bottom: 1.5rem; padding-bottom: 1.5rem; border-bottom: 1px solid var(--glass-border); }
                .competitor-tags { display: flex; flex-wrap: wrap; gap: 0.5rem; }
                .competitor-badge { 
                    background: rgba(255,255,255,0.05); border: 1px solid var(--glass-border); 
                    padding: 0.4rem 0.8rem; border-radius: 6px; font-size: 0.9rem; 
                    color: var(--accent-secondary); text-decoration: none; transition: all 0.2s;
                }
                .competitor-badge:hover { background: rgba(255,255,255,0.1); border-color: var(--accent-secondary); }

                .gaps-section { display: grid; grid-template-columns: 1fr 1fr; gap: 1.5rem; }
                .gap-box { background: rgba(0,0,0,0.2); padding: 1rem; border-radius: 8px; border: 1px solid rgba(255,255,255,0.03); }
                
                .gap-list { margin: 0; padding-left: 1.2rem; display: flex; flex-direction: column; gap: 0.5rem; }
                .gap-list li { font-size: 0.9rem; color: var(--text-primary); line-height: 1.4; }

                @media (max-width: 600px) {
                    .gaps-section { grid-template-columns: 1fr; }
                }
            `}</style>
        </div>
    )
}
