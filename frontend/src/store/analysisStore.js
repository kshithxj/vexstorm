import { useState, useCallback } from 'react'

// Simple global state store using React hooks pattern
let globalState = {
    currentAnalysis: null,
    analysisResult: null,
}

const listeners = new Set()

function notifyListeners() {
    listeners.forEach(fn => fn({ ...globalState }))
}

/**
 * Custom hook for analysis state management.
 */
export function useAnalysisStore() {
    const [state, setState] = useState(globalState)

    // Subscribe to global state changes
    useState(() => {
        const listener = (newState) => setState(newState)
        listeners.add(listener)
        return () => listeners.delete(listener)
    })

    const setCurrentAnalysis = useCallback((analysis) => {
        globalState = { ...globalState, currentAnalysis: analysis }
        notifyListeners()
    }, [])

    const setAnalysisResult = useCallback((result) => {
        globalState = { ...globalState, analysisResult: result }
        notifyListeners()
    }, [])

    const clearAnalysis = useCallback(() => {
        globalState = { currentAnalysis: null, analysisResult: null }
        notifyListeners()
    }, [])

    return {
        currentAnalysis: state.currentAnalysis,
        analysisResult: state.analysisResult,
        setCurrentAnalysis,
        setAnalysisResult,
        clearAnalysis,
    }
}
