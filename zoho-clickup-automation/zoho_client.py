import requests
import logging
from datetime import datetime, timedelta
from typing import List, Optional
from models import ZohoTicket
from config import ZOHO_CONFIG

class ZohoClient:
    def __init__(self):
        self.config = ZOHO_CONFIG
        self.access_token = None
        self.token_expires_at = None
        self.logger = logging.getLogger(__name__)
        
    def _refresh_access_token(self) -> bool:
        """Refresh the Zoho access token using refresh token"""
        try:
            url = "https://accounts.zoho.com/oauth/v2/token"
            data = {
                'refresh_token': self.config['refresh_token'],
                'client_id': self.config['client_id'],
                'client_secret': self.config['client_secret'],
                'grant_type': 'refresh_token'
            }
            
            response = requests.post(url, data=data)
            response.raise_for_status()
            
            token_data = response.json()
            self.access_token = token_data['access_token']
            expires_in = token_data.get('expires_in', 3600)
            self.token_expires_at = datetime.now() + timedelta(seconds=expires_in - 300)  # 5 min buffer
            
            self.logger.info("Successfully refreshed Zoho access token")
            return True
            
        except Exception as e:
            self.logger.error(f"Failed to refresh Zoho access token: {e}")
            return False
    
    def _ensure_valid_token(self) -> bool:
        """Ensure we have a valid access token"""
        if not self.access_token or (self.token_expires_at and datetime.now() >= self.token_expires_at):
            return self._refresh_access_token()
        return True
    
    def _make_request(self, endpoint: str, params: dict = None, max_retries: int = 3) -> Optional[dict]:
        """Make authenticated request to Zoho API with retry logic"""
        if not self._ensure_valid_token():
            return None
            
        url = f"{self.config['base_url']}/{endpoint}"
        headers = {
            'Authorization': f'Zoho-oauthtoken {self.access_token}',
            'orgId': self.config['org_id']
        }
        
        for attempt in range(max_retries):
            try:
                response = requests.get(url, headers=headers, params=params)
                
                if response.status_code == 401:  # Token expired
                    if self._refresh_access_token():
                        headers['Authorization'] = f'Zoho-oauthtoken {self.access_token}'
                        continue
                    else:
                        return None
                        
                response.raise_for_status()
                return response.json()
                
            except requests.exceptions.RequestException as e:
                self.logger.warning(f"Request attempt {attempt + 1} failed: {e}")
                if attempt == max_retries - 1:
                    self.logger.error(f"All retry attempts failed for {endpoint}")
                    return None
                    
        return None
    
    def fetch_recent_tickets(self, hours_back: int = 24) -> List[ZohoTicket]:
        """Fetch tickets created or modified in the last N hours"""
        try:
            # Calculate the time threshold
            time_threshold = datetime.now() - timedelta(hours=hours_back)
            time_str = time_threshold.strftime('%Y-%m-%dT%H:%M:%S.000Z')
            
            params = {
                'modifiedTime': time_str,
                'sortBy': 'modifiedTime',
                'limit': 100,
                'include': 'contacts'
            }
            
            all_tickets = []
            from_index = 0
            
            while True:
                params['from'] = from_index
                response_data = self._make_request('tickets', params)
                
                if not response_data or 'data' not in response_data:
                    break
                    
                tickets_data = response_data['data']
                if not tickets_data:
                    break
                
                for ticket_data in tickets_data:
                    try:
                        ticket = self._parse_ticket(ticket_data)
                        if ticket:
                            all_tickets.append(ticket)
                    except Exception as e:
                        self.logger.warning(f"Failed to parse ticket {ticket_data.get('id', 'unknown')}: {e}")
                
                # Check if there are more tickets
                if len(tickets_data) < 100:
                    break
                    
                from_index += 100
            
            self.logger.info(f"Fetched {len(all_tickets)} tickets from Zoho")
            return all_tickets
            
        except Exception as e:
            self.logger.error(f"Failed to fetch tickets from Zoho: {e}")
            return []
    
    def _parse_ticket(self, ticket_data: dict) -> Optional[ZohoTicket]:
        """Parse ticket data from Zoho API response"""
        try:
            # Parse datetime strings
            created_time = datetime.fromisoformat(ticket_data['createdTime'].replace('Z', '+00:00'))
            modified_time = datetime.fromisoformat(ticket_data['modifiedTime'].replace('Z', '+00:00'))
            
            # Get contact email if available
            contact_email = None
            if 'contact' in ticket_data and ticket_data['contact']:
                contact_email = ticket_data['contact'].get('email')
            
            return ZohoTicket(
                id=ticket_data['id'],
                subject=ticket_data.get('subject', ''),
                description=ticket_data.get('description', ''),
                status=ticket_data.get('status', ''),
                priority=ticket_data.get('priority', ''),
                created_time=created_time,
                modified_time=modified_time,
                contact_id=ticket_data.get('contactId', ''),
                contact_email=contact_email,
                department_id=ticket_data.get('departmentId')
            )
            
        except Exception as e:
            self.logger.error(f"Error parsing ticket data: {e}")
            return None