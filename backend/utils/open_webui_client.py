import requests
import logging
from typing import Dict, Any, Optional
from flask import current_app

logger = logging.getLogger(__name__)


class OpenWebUIClient:
    """Client for communicating with Open WebUI chat API."""
    
    def __init__(self, base_url: str) -> None:
        """Initialize the Open WebUI client.
        
        Args:
            base_url: Base URL for Open WebUI API
        """
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update({
            'Content-Type': 'application/json',
            'Accept': 'application/json'
        })
    
    def send_chat_message(self, message: str, model: str = "default") -> Optional[Dict[str, Any]]:
        """Send a chat message to Open WebUI.
        
        Args:
            message: User's message
            model: Model to use for response
            
        Returns:
            Response from Open WebUI or None if error
        """
        try:
            payload = {
                "model": model,
                "messages": [
                    {
                        "role": "user",
                        "content": message
                    }
                ],
                "stream": False
            }
            
            response = self.session.post(
                f"{self.base_url}/v1/chat/completions",
                json=payload,
                timeout=30
            )
            
            if response.status_code == 200:
                return response.json()
            else:
                logger.error(f"Open WebUI API error: {response.status_code} - {response.text}")
                return None
                
        except requests.exceptions.RequestException as e:
            logger.error(f"Request to Open WebUI failed: {str(e)}")
            return None
        except Exception as e:
            logger.error(f"Unexpected error in Open WebUI client: {str(e)}")
            return None
    
    def extract_response_text(self, api_response: Dict[str, Any]) -> str:
        """Extract the response text from Open WebUI API response.
        
        Args:
            api_response: Response from Open WebUI API
            
        Returns:
            Extracted response text or error message
        """
        try:
            if 'choices' in api_response and len(api_response['choices']) > 0:
                choice = api_response['choices'][0]
                if 'message' in choice and 'content' in choice['message']:
                    return choice['message']['content']
            
            logger.warning("Could not extract response text from API response")
            return "Sorry, I couldn't generate a response at this time."
            
        except Exception as e:
            logger.error(f"Error extracting response text: {str(e)}")
            return "Sorry, there was an error processing the response."
    
    def health_check(self) -> bool:
        """Check if Open WebUI API is accessible.
        
        Returns:
            True if API is accessible, False otherwise
        """
        try:
            response = self.session.get(f"{self.base_url}/v1/models", timeout=5)
            return response.status_code == 200
        except Exception:
            return False
