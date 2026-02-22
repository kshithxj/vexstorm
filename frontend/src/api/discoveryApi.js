import { API_BASE_URL } from '../config/apiConfig'

/**
 * Start a real-time prospect discovery.
 * @param {string[]} services - Selected service categories
 * @returns {Promise<object>} Discovery response with ranked prospects
 */
export async function runDiscovery(services = []) {
    const response = await fetch(`${API_BASE_URL}/api/discover`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ services, max_results: 5 }),
    })

    if (!response.ok) {
        const error = await response.json().catch(() => ({}))
        throw new Error(error.detail || `Discovery failed (${response.status})`)
    }

    return response.json()
}
