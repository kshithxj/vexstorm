import React from 'react'

export default function DomainInput({ value, onChange, onSubmit }) {
    const handleKeyDown = (e) => {
        if (e.key === 'Enter') onSubmit?.()
    }

    return (
        <div className="domain-input-wrapper">
            <span className="domain-prefix">🌐</span>
            <input
                id="domain-input"
                type="text"
                className="input-field domain-input"
                placeholder="Enter company domain (e.g., stripe.com)"
                value={value}
                onChange={(e) => onChange(e.target.value)}
                onKeyDown={handleKeyDown}
                autoComplete="off"
                autoFocus
            />
            <style>{`
        .domain-input-wrapper {
          position: relative;
          display: flex;
          align-items: center;
        }
        .domain-prefix {
          position: absolute;
          left: 1rem;
          font-size: 1.1rem;
          z-index: 1;
        }
        .domain-input {
          padding-left: 2.75rem;
          font-size: 1.05rem;
        }
      `}</style>
        </div>
    )
}
