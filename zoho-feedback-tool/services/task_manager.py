"""
Task Management Service
Creates and manages tasks in project management systems (ClickUp, Jira, etc.)
"""

import aiohttp
import json
from typing import Dict, List, Any, Optional
from datetime import datetime
import logging

from utils.config import Config

logger = logging.getLogger(__name__)

class TaskManager:
    """Manages task creation and updates in project management systems"""
    
    def __init__(self):
        self.config = Config()
        self.clickup_token = self.config.clickup_token
        self.clickup_list_id = self.config.clickup_list_id
        self.base_url = "https://api.clickup.com/api/v2"
    
    async def create_task(self, issue: Dict[str, Any]) -> Dict[str, Any]:
        """Create a task from consolidated issue"""
        try:
            task_data = self._prepare_task_data(issue)
            
            if self.config.task_system == 'clickup':
                return await self._create_clickup_task(task_data)
            elif self.config.task_system == 'jira':
                return await self._create_jira_task(task_data)
            else:
                # Default to local task storage
                return await self._create_local_task(task_data)
                
        except Exception as e:
            logger.error(f"Failed to create task for issue {issue.get('id')}: {str(e)}")
            raise
    
    def _prepare_task_data(self, issue: Dict[str, Any]) -> Dict[str, Any]:
        """Prepare task data from issue"""
        
        # Determine task type based on issue
        task_type = self._determine_task_type(issue)
        
        # Set priority mapping
        priority_mapping = {
            'critical': 1,  # Urgent
            'high': 2,      # High
            'medium': 3,    # Normal
            'low': 4        # Low
        }
        
        # Generate tags
        tags = [
            issue['issue_type'],
            f"frequency-{issue['frequency']}",
            f"affected-{issue['affected_count']}"
        ]
        
        # Add source tags
        for source in issue.get('sources', []):
            tags.append(f"source-{source}")
        
        return {
            'name': issue['title'],
            'description': issue['description'],
            'priority': priority_mapping.get(issue['priority'], 3),
            'tags': tags,
            'custom_fields': {
                'issue_type': issue['issue_type'],
                'frequency': issue['frequency'],
                'affected_count': issue['affected_count'],
                'first_occurrence': issue.get('first_occurrence'),
                'latest_occurrence': issue.get('latest_occurrence'),
                'priority_score': issue.get('priority_score', 0)
            },
            'assignees': self._determine_assignees(issue),
            'due_date': self._calculate_due_date(issue),
            'task_type': task_type
        }
    
    def _determine_task_type(self, issue: Dict[str, Any]) -> str:
        """Determine task type based on issue characteristics"""
        issue_type = issue['issue_type']
        priority = issue['priority']
        
        # Critical issues are bugs
        if priority == 'critical':
            return 'bug'
        
        # Technical issues are usually bugs
        if issue_type in ['platform_bugs', 'connectivity_issues', 'audio_issues', 'video_issues']:
            return 'bug'
        
        # Content and process issues are improvements
        if issue_type in ['content_issues', 'student_engagement', 'assessment_issues']:
            return 'improvement'
        
        # Support and training needs are tasks
        if issue_type in ['instructor_support', 'scheduling_issues']:
            return 'task'
        
        return 'task'  # Default
    
    def _determine_assignees(self, issue: Dict[str, Any]) -> List[str]:
        """Determine who should be assigned to the task"""
        issue_type = issue['issue_type']
        
        # Map issue types to team members (configure in config.py)
        assignment_map = {
            'platform_bugs': self.config.tech_team_ids,
            'connectivity_issues': self.config.tech_team_ids,
            'audio_issues': self.config.tech_team_ids,
            'video_issues': self.config.tech_team_ids,
            'content_issues': self.config.content_team_ids,
            'instructor_support': self.config.support_team_ids,
            'student_engagement': self.config.education_team_ids,
            'assessment_issues': self.config.education_team_ids,
            'scheduling_issues': self.config.operations_team_ids,
            'accessibility_issues': self.config.accessibility_team_ids
        }
        
        return assignment_map.get(issue_type, self.config.default_assignees)
    
    def _calculate_due_date(self, issue: Dict[str, Any]) -> Optional[int]:
        """Calculate due date based on priority"""
        priority = issue['priority']
        
        # Calculate due date in milliseconds from now
        now = datetime.now()
        
        if priority == 'critical':
            # 1 day for critical
            due_date = now.replace(hour=23, minute=59, second=59) 
        elif priority == 'high':
            # 3 days for high
            due_date = now.replace(hour=23, minute=59, second=59)
            due_date = due_date.replace(day=due_date.day + 3)
        elif priority == 'medium':
            # 1 week for medium
            due_date = now.replace(hour=23, minute=59, second=59)
            due_date = due_date.replace(day=due_date.day + 7)
        else:
            # 2 weeks for low
            due_date = now.replace(hour=23, minute=59, second=59)
            due_date = due_date.replace(day=due_date.day + 14)
        
        return int(due_date.timestamp() * 1000)
    
    async def _create_clickup_task(self, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create task in ClickUp"""
        url = f"{self.base_url}/list/{self.clickup_list_id}/task"
        
        headers = {
            'Authorization': self.clickup_token,
            'Content-Type': 'application/json'
        }
        
        # Prepare ClickUp-specific payload
        payload = {
            'name': task_data['name'],
            'description': task_data['description'],
            'priority': task_data['priority'],
            'assignees': task_data['assignees'],
            'tags': task_data['tags'],
            'due_date': task_data['due_date'],
            'custom_fields': []
        }
        
        # Add custom fields if configured
        for field_name, field_value in task_data['custom_fields'].items():
            if field_name in self.config.clickup_custom_field_ids:
                payload['custom_fields'].append({
                    'id': self.config.clickup_custom_field_ids[field_name],
                    'value': field_value
                })
        
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, json=payload) as response:
                if response.status == 200:
                    result = await response.json()
                    logger.info(f"Created ClickUp task: {result.get('id')}")
                    return {
                        'success': True,
                        'task_id': result.get('id'),
                        'task_url': result.get('url'),
                        'system': 'clickup'
                    }
                else:
                    error_text = await response.text()
                    raise Exception(f"ClickUp API error: {response.status} - {error_text}")
    
    async def _create_jira_task(self, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create task in Jira"""
        # Implement Jira task creation
        # This is a placeholder - implement based on your Jira setup
        
        url = f"{self.config.jira_base_url}/rest/api/2/issue"
        
        auth = aiohttp.BasicAuth(self.config.jira_username, self.config.jira_token)
        
        headers = {
            'Content-Type': 'application/json'
        }
        
        # Map task type to Jira issue type
        issue_type_map = {
            'bug': 'Bug',
            'improvement': 'Improvement', 
            'task': 'Task'
        }
        
        payload = {
            'fields': {
                'project': {'key': self.config.jira_project_key},
                'summary': task_data['name'],
                'description': task_data['description'],
                'issuetype': {'name': issue_type_map.get(task_data['task_type'], 'Task')},
                'priority': {'id': str(task_data['priority'])},
                'labels': task_data['tags']
            }
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(url, headers=headers, json=payload, auth=auth) as response:
                if response.status == 201:
                    result = await response.json()
                    logger.info(f"Created Jira issue: {result.get('key')}")
                    return {
                        'success': True,
                        'task_id': result.get('key'),
                        'task_url': f"{self.config.jira_base_url}/browse/{result.get('key')}",
                        'system': 'jira'
                    }
                else:
                    error_text = await response.text()
                    raise Exception(f"Jira API error: {response.status} - {error_text}")
    
    async def _create_local_task(self, task_data: Dict[str, Any]) -> Dict[str, Any]:
        """Create task in local storage (fallback)"""
        task_id = f"task_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        
        task_record = {
            'id': task_id,
            'created_at': datetime.now().isoformat(),
            'system': 'local',
            **task_data
        }
        
        # Save to local file (you might want to use a database instead)
        try:
            with open('tasks.json', 'r') as f:
                tasks = json.load(f)
        except FileNotFoundError:
            tasks = []
        
        tasks.append(task_record)
        
        with open('tasks.json', 'w') as f:
            json.dump(tasks, f, indent=2)
        
        logger.info(f"Created local task: {task_id}")
        return {
            'success': True,
            'task_id': task_id,
            'system': 'local'
        }