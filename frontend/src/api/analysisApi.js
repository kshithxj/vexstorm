import { API_BASE_URL } from '../config/apiConfig'

/**
 * Start a company analysis.
 * @param {string} domain - Company domain to analyze
 * @param {string[]} services - Selected service categories
 * @returns {Promise<object>} Analysis status response
 */
export async function startAnalysis(domain, services = []) {
    const response = await fetch(`${API_BASE_URL}/api/analyze-company`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ domain, services }),
    })

    if (!response.ok) {
        const error = await response.json().catch(() => ({}))
        throw new Error(error.detail || `Analysis failed (${response.status})`)
    }

    return response.json()
}

/**
 * Get analysis result by ID.
 * @param {string} analysisId - Analysis ID
 * @returns {Promise<object>} Analysis result or status
 */
export async function getAnalysisResult(analysisId) {
    const response = await fetch(`${API_BASE_URL}/api/analysis/${analysisId}`)

    if (!response.ok) {
        const error = await response.json().catch(() => ({}))
        throw new Error(error.detail || `Failed to fetch analysis (${response.status})`)
    }

    return response.json()
}
