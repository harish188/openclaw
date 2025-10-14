"""
Configuration Management
Handles all configuration settings for the Zoho Feedback Tool
"""

import os
from typing import List, Dict, Any
from dataclasses import dataclass

@dataclass
class Config:
    """Configuration settings for the feedback processing tool"""
    
    def __init__(self):
        # Zoho Configuration
        self.zoho_base_url = os.getenv('ZOHO_BASE_URL', 'https://creator.zoho.com/api/v2')
        self.zoho_client_id = os.getenv('ZOHO_CLIENT_ID')
        self.zoho_client_secret = os.getenv('ZOHO_CLIENT_SECRET')
        self.zoho_refresh_token = os.getenv('ZOHO_REFRESH_TOKEN')
        self.zoho_app_name = os.getenv('ZOHO_APP_NAME', 'feedback-management')
        
        # Task Management Configuration
        self.task_system = os.getenv('TASK_SYSTEM', 'local')  # 'clickup', 'jira', 'local'
        
        # ClickUp Configuration
        self.clickup_token = os.getenv('CLICKUP_TOKEN')
        self.clickup_list_id = os.getenv('CLICKUP_LIST_ID')
        self.clickup_custom_field_ids = self._parse_json_env('CLICKUP_CUSTOM_FIELDS', {})
        
        # Jira Configuration
        self.jira_base_url = os.getenv('JIRA_BASE_URL')
        self.jira_username = os.getenv('JIRA_USERNAME')
        self.jira_token = os.getenv('JIRA_TOKEN')
        self.jira_project_key = os.getenv('JIRA_PROJECT_KEY')
        
        # Team Assignment Configuration
        self.tech_team_ids = self._parse_list_env('TECH_TEAM_IDS', [])
        self.content_team_ids = self._parse_list_env('CONTENT_TEAM_IDS', [])
        self.support_team_ids = self._parse_list_env('SUPPORT_TEAM_IDS', [])
        self.education_team_ids = self._parse_list_env('EDUCATION_TEAM_IDS', [])
        self.operations_team_ids = self._parse_list_env('OPERATIONS_TEAM_IDS', [])
        self.accessibility_team_ids = self._parse_list_env('ACCESSIBILITY_TEAM_IDS', [])
        self.default_assignees = self._parse_list_env('DEFAULT_ASSIGNEES', [])
        
        # Notification Configuration
        self.notification_method = os.getenv('NOTIFICATION_METHOD', 'email')  # 'email', 'slack', 'both'
        self.notification_recipients = self._parse_list_env('NOTIFICATION_RECIPIENTS', [])
        
        # Email Configuration
        self.smtp_server = os.getenv('SMTP_SERVER', 'smtp.gmail.com')
        self.smtp_port = int(os.getenv('SMTP_PORT', '587'))
        self.email_username = os.getenv('EMAIL_USERNAME')
        self.email_password = os.getenv('EMAIL_PASSWORD')
        self.email_from = os.getenv('EMAIL_FROM', self.email_username)
        
        # Slack Configuration
        self.slack_webhook_url = os.getenv('SLACK_WEBHOOK_URL')
        
        # Processing Configuration
        self.consolidation_threshold = int(os.getenv('CONSOLIDATION_THRESHOLD', '2'))
        self.processing_schedule = os.getenv('PROCESSING_SCHEDULE', 'manual')  # 'manual', 'hourly', 'daily'
        
        # Validate required settings
        self._validate_config()
    
    def _parse_list_env(self, env_var: str, default: List[str]) -> List[str]:
        """Parse comma-separated environment variable into list"""
        value = os.getenv(env_var)
        if value:
            return [item.strip() for item in value.split(',') if item.strip()]
        return default
    
    def _parse_json_env(self, env_var: str, default: Dict[str, Any]) -> Dict[str, Any]:
        """Parse JSON environment variable"""
        import json
        value = os.getenv(env_var)
        if value:
            try:
                return json.loads(value)
            except json.JSONDecodeError:
                print(f"Warning: Invalid JSON in {env_var}, using default")
        return default
    
    def _validate_config(self):
        """Validate required configuration settings"""
        required_zoho_settings = [
            'zoho_client_id',
            'zoho_client_secret', 
            'zoho_refresh_token'
        ]
        
        missing_settings = []
        
        for setting in required_zoho_settings:
            if not getattr(self, setting):
                missing_settings.append(setting.upper())
        
        # Validate task system specific settings
        if self.task_system == 'clickup':
            if not self.clickup_token or not self.clickup_list_id:
                missing_settings.extend(['CLICKUP_TOKEN', 'CLICKUP_LIST_ID'])
        
        elif self.task_system == 'jira':
            if not all([self.jira_base_url, self.jira_username, self.jira_token, self.jira_project_key]):
                missing_settings.extend(['JIRA_BASE_URL', 'JIRA_USERNAME', 'JIRA_TOKEN', 'JIRA_PROJECT_KEY'])
        
        # Validate notification settings
        if self.notification_method in ['email', 'both']:
            if not all([self.email_username, self.email_password]):
                missing_settings.extend(['EMAIL_USERNAME', 'EMAIL_PASSWORD'])
        
        if self.notification_method in ['slack', 'both']:
            if not self.slack_webhook_url:
                missing_settings.append('SLACK_WEBHOOK_URL')
        
        if missing_settings:
            print("Warning: Missing required configuration settings:")
            for setting in missing_settings:
                print(f"  - {setting}")
            print("Please set these environment variables or update your .env file")
    
    def get_summary(self) -> Dict[str, Any]:
        """Get configuration summary for logging"""
        return {
            'zoho_app_name': self.zoho_app_name,
            'task_system': self.task_system,
            'notification_method': self.notification_method,
            'consolidation_threshold': self.consolidation_threshold,
            'processing_schedule': self.processing_schedule,
            'team_assignments_configured': bool(self.tech_team_ids or self.default_assignees),
            'notifications_configured': bool(self.notification_recipients)
        }