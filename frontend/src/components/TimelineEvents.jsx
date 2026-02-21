import React from 'react'

export default function TimelineEvents({ events = [] }) {
    if (events.length === 0) return null

    return (
        <div className="timeline">
            {events.map((event, i) => (
                <div key={i} className="timeline-item fade-in" style={{ animationDelay: `${i * 0.1}s` }}>
                    <div className="timeline-dot"></div>
                    <div className="timeline-content glass-card">
                        <span className="timeline-date">{event.date || 'Recent'}</span>
                        <p className="timeline-event">{event.event || event.title}</p>
                        {event.category && (
                            <span className="tag">{event.category}</span>
                        )}
                    </div>
                </div>
            ))}

            <style>{`
        .timeline {
          position: relative;
          padding-left: 2rem;
        }
        .timeline::before {
          content: '';
          position: absolute;
          left: 7px;
          top: 0;
          bottom: 0;
          width: 2px;
          background: var(--glass-border);
        }

        .timeline-item {
          position: relative;
          margin-bottom: 1rem;
        }
        .timeline-dot {
          width: 14px;
          height: 14px;
          border-radius: 50%;
          background: var(--gradient-accent);
          position: absolute;
          left: -2rem;
          top: 1rem;
          border: 2px solid var(--bg-primary);
          z-index: 1;
        }
        .timeline-content { padding: 1rem 1.25rem; }
        .timeline-date {
          font-size: 0.75rem;
          color: var(--text-muted);
          display: block;
          margin-bottom: 0.25rem;
        }
        .timeline-event {
          font-size: 0.9rem;
          color: var(--text-primary);
          line-height: 1.5;
          margin-bottom: 0.5rem;
        }
      `}</style>
        </div>
    )
}
