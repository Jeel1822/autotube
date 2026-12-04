
"""
analytics_loop.py
Integrates automated analytics retrieval and self-improvement feedback loops.
"""
from src.agents.analytics_agent import analyze
from src.agents.video_registry import get_all_history

def run_analytics_optimization():
    """Fetches recent performance and feeds recommendations into the system."""
    history = get_all_history()
    if not history:
        print('No history to analyze.')
        return
        
    analysis = analyze(history)
    print('Analytics Optimization Result:', analysis)
    # Logic to store recommendations for topic_agent / orchestrator
    return analysis

if __name__ == '__main__':
    run_analytics_optimization()
