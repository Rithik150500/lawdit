"""
lawdit - Legal Risk Analysis System using Deep Agents

A comprehensive legal due diligence system for analyzing data rooms.
"""

__version__ = "0.1.0"

from .legal_risk_analysis_agent import (
    legal_risk_agent,
    run_legal_risk_analysis,
    get_document,
    get_document_pages,
    internet_search,
    web_fetch,
)

__all__ = [
    "legal_risk_agent",
    "run_legal_risk_analysis",
    "get_document",
    "get_document_pages",
    "internet_search",
    "web_fetch",
]
