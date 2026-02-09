"""
Plugins for JARVIS Agent
Each plugin provides specific functionality
"""

from .mcq_solver import MCQSolver
from .pdf_reader import PDFReader
from .email_bot import EmailBot

__all__ = ['MCQSolver', 'PDFReader', 'EmailBot']
