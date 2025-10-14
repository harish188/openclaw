import requests
import logging
from typing import Optional
from models import ClickUpTask, CategorizedTicket
from config import CLICKUP_CONFIG, TEAM_CLICKUP_MAPPING

class ClickUpClient:
    def __init__(self):
        self.config = CLICKUP_CONFIG
        self.logger = logging.getLogger(__name__)
        
    def _make_request(self, method: str, endpoint: str, data: dict = None, max_retries: int = 3) -> Optional[dict]:
        """Make authenticated request to ClickUp API with retry logic"""
        url = f"{self.config['base_url']}/{endpoint}"
        headers = {
            'Authorization': self.config['api_token'],
            'Content-Type': 'application/json'
        }
        
        for attempt in range(max_retries):
            try:
                if method.upper() == 'POST':
                    response = requests.post(url, headers=headers, json=data)
                elif method.upper() == 'GET':
                    response = requests.get(url, headers=headers, params=data)
                else:
                    raise ValueError(f"Unsupported HTTP method: {method}")
                
                response.raise_for_status()
                return response.json()
                
            except requests.exceptions.RequestException as e:
                self.logger.warning(f"ClickUp API attempt {attempt + 1} failed: {e}")
                if attempt == max_retries - 1:
                    self.logger.error(f"All retry attempts failed for ClickUp {method} {endpoint}")
                    return None
                    
        return None
    
    def create_task(self, categorized_ticket: CategorizedTicket) -> Optional[ClickUpTask]:
        """Create a new task in ClickUp for the categorized ticket"""
        try:
            list_id = TEAM_CLICKUP_MAPPING.get(categorized_ticket.team)
            if not list_id:
                self.logger.error(f"No ClickUp list ID configured for team: {categorized_ticket.team}")
                return None
            
            # Prepare task data
            task_data = {
                'name': f"[{categorized_ticket.category.value}] {categorized_ticket.ticket.subject}",
                'description': self._format_task_description(categorized_ticket),
                'status': 'to do',
                'priority': self._map_priority(categorized_ticket.ticket.priority),
                'tags': [
                    categorized_ticket.category.value,
                    categorized_ticket.team.value,
                    'zoho-import'
                ],
                'custom_fields': [
                    {
                        'id': 'zoho_ticket_id',
                        'value': categorized_ticket.ticket.id
                    }
                ] if self._has_custom_fields(list_id) else []
            }
            
            # Create the task
            response_data = self._make_request('POST', f'list/{list_id}/task', task_data)
            
            if response_data and 'id' in response_data:
                task = ClickUpTask(
                    id=response_data['id'],
                    name=response_data['name'],
                    description=response_data.get('description', ''),
                    list_id=list_id,
                    status=response_data.get('status', {}).get('status', ''),
                    url=response_data.get('url', '')
                )
                
                self.logger.info(f"Created ClickUp task {task.id} for Zoho ticket {categorized_ticket.ticket.id}")
                return task
            else:
                self.logger.error(f"Failed to create ClickUp task for ticket {categorized_ticket.ticket.id}")
                return None
                
        except Exception as e:
            self.logger.error(f"Error creating ClickUp task: {e}")
            return None
    
    def _format_task_description(self, categorized_ticket: CategorizedTicket) -> str:
        """Format the task description with ticket details"""
        ticket = categorized_ticket.ticket
        
        description = f"""
**Zoho Ticket Details:**
- **Ticket ID:** {ticket.id}
- **Contact:** {ticket.contact_email or 'N/A'}
- **Priority:** {ticket.priority}
- **Status:** {ticket.status}
- **Created:** {ticket.created_time.strftime('%Y-%m-%d %H:%M:%S')}
- **Modified:** {ticket.modified_time.strftime('%Y-%m-%d %H:%M:%S')}

**Categorization:**
- **Category:** {categorized_ticket.category.value}
- **Team:** {categorized_ticket.team.value}
- **Confidence:** {categorized_ticket.confidence_score:.2f}
- **Matched Keywords:** {', '.join(categorized_ticket.matched_keywords)}

**Original Description:**
{ticket.description}
        """.strip()
        
        return description
    
    def _map_priority(self, zoho_priority: str) -> int:
        """Map Zoho priority to ClickUp priority"""
        priority_mapping = {
            'Low': 4,
            'Medium': 3,
            'High': 2,
            'Urgent': 1
        }
        return priority_mapping.get(zoho_priority, 3)  # Default to Medium
    
    def _has_custom_fields(self, list_id: str) -> bool:
        """Check if the list has custom fields configured"""
        try:
            response_data = self._make_request('GET', f'list/{list_id}/field')
            return response_data and 'fields' in response_data and len(response_data['fields']) > 0
        except:
            return False
    
    def check_existing_task(self, zoho_ticket_id: str, list_id: str) -> Optional[str]:
        """Check if a task already exists for this Zoho ticket"""
        try:
            # Search for tasks with the Zoho ticket ID in the name or custom field
            params = {
                'archived': False,
                'subtasks': True,
                'include_closed': False
            }
            
            response_data = self._make_request('GET', f'list/{list_id}/task', params)
            
            if response_data and 'tasks' in response_data:
                for task in response_data['tasks']:
                    # Check if task name contains the Zoho ticket ID
                    if zoho_ticket_id in task.get('name', ''):
                        return task['id']
                    
                    # Check custom fields if available
                    custom_fields = task.get('custom_fields', [])
                    for field in custom_fields:
                        if field.get('name') == 'zoho_ticket_id' and field.get('value') == zoho_ticket_id:
                            return task['id']
            
            return None
            
        except Exception as e:
            self.logger.warning(f"Error checking for existing task: {e}")
            return None