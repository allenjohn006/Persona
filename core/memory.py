"""
Memory Module
Maintains context and history for the agent
"""

import logging
from typing import List, Dict, Any, Optional
from datetime import datetime
from collections import deque

logger = logging.getLogger(__name__)


class Memory:
    """
    Manages agent's short-term and long-term memory
    """
    
    def __init__(self, max_history: int = 100):
        """
        Initialize memory system
        
        Args:
            max_history: Maximum number of items to keep in history
        """
        self.short_term = deque(maxlen=max_history)
        self.long_term = {}
        self.context = {}
        logger.info(f"Memory initialized with max_history={max_history}")
    
    def add_to_history(self, entry: Dict[str, Any]):
        """
        Add entry to history
        
        Args:
            entry: History entry with timestamp
        """
        entry['timestamp'] = datetime.now().isoformat()
        self.short_term.append(entry)
        logger.debug(f"Added to history: {entry.get('action', 'unknown')}")
    
    def get_recent_history(self, count: int = 10) -> List[Dict[str, Any]]:
        """
        Get recent history entries
        
        Args:
            count: Number of entries to retrieve
            
        Returns:
            List of recent history entries
        """
        return list(self.short_term)[-count:]
    
    def store_long_term(self, key: str, value: Any):
        """
        Store information in long-term memory
        
        Args:
            key: Memory key
            value: Value to store
        """
        self.long_term[key] = {
            'value': value,
            'stored_at': datetime.now().isoformat()
        }
        logger.debug(f"Stored in long-term memory: {key}")
    
    def retrieve_long_term(self, key: str) -> Optional[Any]:
        """
        Retrieve from long-term memory
        
        Args:
            key: Memory key
            
        Returns:
            Stored value or None
        """
        entry = self.long_term.get(key)
        return entry['value'] if entry else None
    
    def set_context(self, key: str, value: Any):
        """
        Set context variable
        
        Args:
            key: Context key
            value: Context value
        """
        self.context[key] = value
    
    def get_context(self, key: str = None) -> Any:
        """
        Get context variable or entire context
        
        Args:
            key: Context key (None for all context)
            
        Returns:
            Context value or entire context dict
        """
        if key is None:
            return self.context.copy()
        return self.context.get(key)
    
    def clear_context(self):
        """Clear current context"""
        self.context.clear()
        logger.info("Context cleared")
    
    def get_summary(self) -> Dict[str, Any]:
        """Get memory summary"""
        return {
            "short_term_entries": len(self.short_term),
            "long_term_keys": len(self.long_term),
            "context_keys": len(self.context)
        }
