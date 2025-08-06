import urllib.request
import urllib.error
import json
from logging import getLogger

logging = getLogger(__name__)

def send_teams_message_via_webhook(message: str, webhook_url: str) -> bool:
    """
    Send a message to Teams using a webhook.
    
    Args:
        message (str): The message text to send
        webhook_url (str): The Teams webhook URL
    Returns:
        bool: True if message sent successfully, False otherwise
    """
    payload = {
        "text": message
    }
    
    headers = {
        "Content-Type": "application/json"
    }
    
    try:
        # Prepare request data
        data = json.dumps(payload).encode('utf-8')
        
        # Create request object
        req = urllib.request.Request(
            webhook_url,
            data=data,
            headers=headers
        )

        # Send request
        logging.info("sending a message to Teams")
        with urllib.request.urlopen(req, timeout=10) as response:
            status_code = response.getcode()
        
        if status_code in [200, 202]:
            logging.info("Message sent successfully")
            return True
        else:
            logging.error(f"Failed to send a message. Status code: {status_code}")
            return False
            
    except (urllib.error.URLError, urllib.error.HTTPError) as e:
        if hasattr(e, 'code'):
            logging.error(f"HTTP Error {e.code}: {e.reason}")
        else:
            logging.error(f"URL Error: {e.reason}")
        return False
    except Exception as e:
        logging.error(f"Error sending message to Teams: {e}")
        return False
