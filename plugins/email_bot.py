"""
Email Bot Plugin - Phase 2
Handles email composition and sending
"""

import logging
from typing import Dict, Any, Optional, List
from datetime import datetime

logger = logging.getLogger(__name__)


class EmailBot:
    """
    Composes and sends emails
    """
    
    def __init__(self, config: Optional[Dict] = None):
        """Initialize Email Bot"""
        self.config = config or {}
        self.name = "email_bot"
        self.drafts = []
        logger.info("Email Bot initialized")
    
    def compose_email(
        self, 
        to: str, 
        subject: str, 
        body: str,
        cc: Optional[List[str]] = None,
        attachments: Optional[List[str]] = None
    ) -> Dict[str, Any]:
        """
        Compose an email
        
        Args:
            to: Recipient email
            subject: Email subject
            body: Email body
            cc: CC recipients
            attachments: File paths for attachments
            
        Returns:
            Draft email dictionary
        """
        logger.info(f"Composing email to: {to}")
        
        email = {
            'id': len(self.drafts) + 1,
            'to': to,
            'subject': subject,
            'body': body,
            'cc': cc or [],
            'attachments': attachments or [],
            'created_at': datetime.now().isoformat(),
            'status': 'draft'
        }
        
        self.drafts.append(email)
        logger.info(f"Email draft created: #{email['id']}")
        return email
    
    def validate_email(self, email: Dict[str, Any]) -> Dict[str, Any]:
        """
        Validate email before sending
        
        Args:
            email: Email dictionary
            
        Returns:
            Validation result
        """
        logger.info("Validating email")
        
        errors = []
        
        if not email.get('to'):
            errors.append("Missing recipient")
        
        if '@' not in email.get('to', ''):
            errors.append("Invalid recipient email")
        
        if not email.get('subject'):
            errors.append("Missing subject")
        
        if not email.get('body'):
            errors.append("Missing body")
        
        return {
            'valid': len(errors) == 0,
            'errors': errors
        }
    
    def send_email(self, email_id: int) -> bool:
        """
        Send a composed email
        
        Args:
            email_id: ID of email to send
            
        Returns:
            True if sent successfully
        """
        logger.info(f"Sending email #{email_id}")
        
        email = next((e for e in self.drafts if e['id'] == email_id), None)
        
        if not email:
            logger.error(f"Email #{email_id} not found")
            return False
        
        validation = self.validate_email(email)
        if not validation['valid']:
            logger.error(f"Email validation failed: {validation['errors']}")
            return False
        
        # Actual email sending would happen here
        email['status'] = 'sent'
        email['sent_at'] = datetime.now().isoformat()
        
        logger.info(f"Email sent successfully: #{email_id}")
        return True
    
    def get_drafts(self) -> List[Dict[str, Any]]:
        """Get all email drafts"""
        return self.drafts
    
    def delete_draft(self, email_id: int) -> bool:
        """
        Delete an email draft
        
        Args:
            email_id: ID of email to delete
            
        Returns:
            True if deleted
        """
        self.drafts = [e for e in self.drafts if e['id'] != email_id]
        logger.info(f"Email draft #{email_id} deleted")
        return True
