import React from 'react'
import { Routes, Route } from 'react-router-dom'
import HomePage from './pages/HomePage'
import AnalysisDashboard from './pages/AnalysisDashboard'
import ReportView from './pages/ReportView'
import ReasoningTraceView from './pages/ReasoningTraceView'

export default function App() {
    return (
        <div className="app">
            <nav className="app-nav">
                <a href="/" className="nav-logo">
                    <span className="logo-icon">🧠</span>
                    <span className="logo-text">Enterprise Intelligence</span>
                </a>
                <div className="nav-links">
                    <a href="/" className="nav-link">Home</a>
                    <a href="/dashboard" className="nav-link">Dashboard</a>
                </div>
            </nav>
            <main className="app-main">
                <Routes>
                    <Route path="/" element={<HomePage />} />
                    <Route path="/dashboard" element={<AnalysisDashboard />} />
                    <Route path="/report/:id" element={<ReportView />} />
                    <Route path="/reasoning/:id" element={<ReasoningTraceView />} />
                </Routes>
            </main>
        </div>
    )
}
