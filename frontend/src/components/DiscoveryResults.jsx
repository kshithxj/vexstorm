import React from 'react'

export default function DiscoveryResults({ prospects, onAnalyzeCompany }) {
    if (!prospects || prospects.length === 0) return null

    return (
        <div className="discovery-results slide-up" style={{ animationDelay: '0.2s' }}>
            <h3 className="results-title">🎯 Top Target Accounts Discovered</h3>
            <p className="results-subtitle">Ranked by real-time buying signals and service fit.</p>

            <div className="prospect-list">
                {prospects.map((p, idx) => (
                    <div key={p.domain} className="prospect-card glass-card">
                        <div className="prospect-header">
                            <div className="prospect-title-group">
                                <span className="prospect-rank">#{idx + 1}</span>
                                <div>
                                    <h4 className="prospect-name">{p.company_name}</h4>
                                    <span className="prospect-domain">{p.domain}</span>
                                </div>
                            </div>
                            <div className="prospect-score-group">
                                <span className="score-label">Priority Match</span>
                                <span className="score-value">{Math.round(p.overall_priority_score)}/100</span>
                            </div>
                        </div>

                        <div className="prospect-body">
                            <div className="prospect-section">
                                <span className="section-label">Matched Services:</span>
                                <div className="service-tags">
                                    {p.matched_services.map(s => (
                                        <span key={s} className="tag tag-blue">{s}</span>
                                    ))}
                                </div>
                            </div>

                            <div className="prospect-section urgency-section">
                                <span className="section-label">Why Now? (Urgency):</span>
                                <p className="urgency-text">{p.urgency_reason}</p>
                            </div>

                            <div className="prospect-section">
                                <span className="section-label">Detected Signals ({p.signals.length}):</span>
                                <ul className="signal-list">
                                    {p.signals.slice(0, 3).map((sig, i) => (
                                        <li key={i}>
                                            <span className="sig-source">[{sig.category}]</span> {sig.signal_text}
                                        </li>
                                    ))}
                                    {p.signals.length > 3 && (
                                        <li className="sig-more">+{p.signals.length - 3} more signals...</li>
                                    )}
                                </ul>
                            </div>
                        </div>

                        <div className="prospect-footer">
                            <button
                                className="btn-primary analyze-btn-small"
                                onClick={() => onAnalyzeCompany(p.domain)}
                            >
                                ⚡ Generate Deep Intelligence Report
                            </button>
                        </div>
                    </div>
                ))}
            </div>

            <style>{`
                .discovery-results { margin-top: 2rem; }
                .results-title { color: var(--text-primary); font-size: 1.5rem; margin-bottom: 0.25rem; }
                .results-subtitle { color: var(--text-secondary); font-size: 0.95rem; margin-bottom: 1.5rem; }

                .prospect-list { display: flex; flex-direction: column; gap: 1.5rem; }
                .prospect-card { padding: 1.5rem; transition: transform 0.2s ease; }
                .prospect-card:hover { transform: translateY(-2px); border-color: var(--accent-primary); }

                .prospect-header {
                    display: flex; justify-content: space-between; align-items: flex-start;
                    border-bottom: 1px solid var(--glass-border); padding-bottom: 1rem; margin-bottom: 1rem;
                }
                .prospect-title-group { display: flex; align-items: center; gap: 1rem; }
                .prospect-rank {
                    background: var(--accent-glow); color: var(--accent-secondary); 
                    font-weight: 800; font-size: 1.2rem; padding: 0.5rem 0.8rem; border-radius: 8px;
                }
                .prospect-name { font-size: 1.3rem; font-weight: 700; color: var(--text-primary); margin: 0; }
                .prospect-domain { font-size: 0.85rem; color: var(--text-muted); }

                .prospect-score-group { text-align: right; }
                .score-label { display: block; font-size: 0.75rem; color: var(--text-muted); text-transform: uppercase; letter-spacing: 0.05em; margin-bottom: 0.2rem; }
                .score-value { font-size: 1.5rem; font-weight: 800; color: var(--success); }

                .prospect-body { display: flex; flex-direction: column; gap: 1rem; margin-bottom: 1.5rem; }
                .prospect-section { font-size: 0.9rem; }
                .section-label { font-weight: 600; color: var(--text-secondary); display: block; margin-bottom: 0.4rem; }
                
                .service-tags { display: flex; flex-wrap: wrap; gap: 0.5rem; }
                .tag { padding: 0.2rem 0.6rem; border-radius: 12px; font-size: 0.8rem; font-weight: 500; }
                .tag-blue { background: rgba(59, 130, 246, 0.15); color: #60a5fa; border: 1px solid rgba(59, 130, 246, 0.3); }

                .urgency-section { background: rgba(255,165,0,0.05); padding: 0.75rem; border-left: 3px solid orange; border-radius: 0 4px 4px 0; }
                .urgency-text { margin: 0; color: var(--text-primary); line-height: 1.4; }

                .signal-list { list-style: none; padding: 0; margin: 0; color: var(--text-primary); }
                .signal-list li { margin-bottom: 0.3rem; line-height: 1.3; }
                .sig-source { color: var(--accent-secondary); font-size: 0.8rem; font-weight: 600; text-transform: uppercase; }
                .sig-more { color: var(--text-muted); font-style: italic; font-size: 0.85rem; }

                .prospect-footer { border-top: 1px solid var(--glass-border); padding-top: 1rem; text-align: right; }
                .analyze-btn-small { padding: 0.6rem 1.2rem; font-size: 0.95rem; }
            `}</style>
        </div>
    )
}
