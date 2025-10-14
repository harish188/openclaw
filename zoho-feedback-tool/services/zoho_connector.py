"""
Zoho API Connector
Handles all interactions with Zoho Creator APIs
"""

import asyncio
import aiohttp
import json
from typing import Dict, List, Any, Optional
from datetime import datetime, timedelta
import logging

from utils.config import Config

logger = logging.getLogger(__name__)

class ZohoConnector:
    """Handles Zoho API connections and data retrieval"""
    
    def __init__(self):
        self.config = Config()
        self.base_url = self.config.zoho_base_url
        self.client_id = self.config.zoho_client_id
        self.client_secret = self.config.zoho_client_secret
        self.refresh_token = self.config.zoho_refresh_token
        self.access_token = None
        self.token_expires_at = None
    
    async def _get_access_token(self) -> str:
        """Get or refresh Zoho access token"""
        if self.access_token and self.token_expires_at and datetime.now() < self.token_expires_at:
            return self.access_token
        
        token_url = "https://accounts.zoho.com/oauth/v2/token"
        
        data = {
            'refresh_token': self.refresh_token,
            'client_id': self.client_id,
            'client_secret': self.client_secret,
            'grant_type': 'refresh_token'
        }
        
        async with aiohttp.ClientSession() as session:
            async with session.post(token_url, data=data) as response:
                if response.status == 200:
                    token_data = await response.json()
                    self.access_token = token_data['access_token']
                    # Set expiry time (usually 1 hour, but we'll refresh earlier)
                    self.token_expires_at = datetime.now() + timedelta(minutes=50)
                    logger.info("Successfully refreshed Zoho access token")
                    return self.access_token
                else:
                    error_text = await response.text()
                    raise Exception(f"Failed to get Zoho access token: {response.status} - {error_text}")
    
    async def _make_zoho_request(self, endpoint: str, params: Optional[Dict] = None) -> Dict:
        """Make authenticated request to Zoho API"""
        token = await self._get_access_token()
        
        headers = {
            'Authorization': f'Zoho-oauthtoken {token}',
            'Content-Type': 'application/json'
        }
        
        url = f"{self.base_url}{endpoint}"
        
        async with aiohttp.ClientSession() as session:
            async with session.get(url, headers=headers, params=params) as response:
                if response.status == 200:
                    return await response.json()
                elif response.status == 401:
                    # Token might be expired, reset and retry once
                    self.access_token = None
                    token = await self._get_access_token()
                    headers['Authorization'] = f'Zoho-oauthtoken {token}'
                    
                    async with session.get(url, headers=headers, params=params) as retry_response:
                        if retry_response.status == 200:
                            return await retry_response.json()
                        else:
                            error_text = await retry_response.text()
                            raise Exception(f"Zoho API request failed after retry: {retry_response.status} - {error_text}")
                else:
                    error_text = await response.text()
                    raise Exception(f"Zoho API request failed: {response.status} - {error_text}")
    
    async def get_student_feedback(self) -> List[Dict[str, Any]]:
        """Get feedback from students"""
        try:
            endpoint = f"/applications/{self.config.zoho_app_name}/forms/student_feedback/records"
            data = await self._make_zoho_request(endpoint)
            
            return [self._normalize_student_record(record) for record in data.get('data', [])]
        except Exception as e:
            logger.error(f"Error fetching student feedback: {str(e)}")
            return []
    
    async def get_instructor_feedback(self) -> List[Dict[str, Any]]:
        """Get feedback from instructors"""
        try:
            endpoint = f"/applications/{self.config.zoho_app_name}/forms/instructor_feedback/records"
            data = await self._make_zoho_request(endpoint)
            
            return [self._normalize_instructor_record(record) for record in data.get('data', [])]
        except Exception as e:
            logger.error(f"Error fetching instructor feedback: {str(e)}")
            return []
    
    async def get_other_feedback(self) -> List[Dict[str, Any]]:
        """Get feedback from other sources"""
        try:
            endpoint = f"/applications/{self.config.zoho_app_name}/forms/other_feedback/records"
            data = await self._make_zoho_request(endpoint)
            
            return [self._normalize_other_record(record) for record in data.get('data', [])]
        except Exception as e:
            logger.error(f"Error fetching other feedback: {str(e)}")
            return []
    
    async def get_post_session_forms(self) -> List[Dict[str, Any]]:
        """Get post-session feedback forms"""
        try:
            endpoint = f"/applications/{self.config.zoho_app_name}/forms/post_session_form/records"
            data = await self._make_zoho_request(endpoint)
            
            return [self._normalize_post_session_record(record) for record in data.get('data', [])]
        except Exception as e:
            logger.error(f"Error fetching post session forms: {str(e)}")
            return []
    
    async def get_queries(self) -> List[Dict[str, Any]]:
        """Get queries and issues"""
        try:
            endpoint = f"/applications/{self.config.zoho_app_name}/forms/queries_form/records"
            data = await self._make_zoho_request(endpoint)
            
            return [self._normalize_query_record(record) for record in data.get('data', [])]
        except Exception as e:
            logger.error(f"Error fetching queries: {str(e)}")
            return []
    
    def _normalize_student_record(self, record: Dict) -> Dict[str, Any]:
        """Normalize student feedback record"""
        return {
            'id': record.get('ID'),
            'type': 'student_feedback',
            'student_name': record.get('Student_Name'),
            'instructor_name': record.get('Instructor_Name'),
            'session_date': record.get('Session_Date'),
            'rating': record.get('Rating'),
            'feedback': record.get('Feedback'),
            'issues': record.get('Issues'),
            'suggestions': record.get('Suggestions'),
            'timestamp': record.get('Added_Time'),
            'raw_data': record
        }
    
    def _normalize_instructor_record(self, record: Dict) -> Dict[str, Any]:
        """Normalize instructor feedback record"""
        return {
            'id': record.get('ID'),
            'type': 'instructor_feedback',
            'instructor_name': record.get('Instructor_Name'),
            'session_date': record.get('Session_Date'),
            'student_engagement': record.get('Student_Engagement'),
            'technical_issues': record.get('Technical_Issues'),
            'content_feedback': record.get('Content_Feedback'),
            'platform_issues': record.get('Platform_Issues'),
            'timestamp': record.get('Added_Time'),
            'raw_data': record
        }
    
    def _normalize_other_record(self, record: Dict) -> Dict[str, Any]:
        """Normalize other feedback record"""
        return {
            'id': record.get('ID'),
            'type': 'other_feedback',
            'source_type': record.get('Source_Type'),
            'reporter_name': record.get('Reporter_Name'),
            'category': record.get('Category'),
            'description': record.get('Description'),
            'priority': record.get('Priority'),
            'timestamp': record.get('Added_Time'),
            'raw_data': record
        }
    
    def _normalize_post_session_record(self, record: Dict) -> Dict[str, Any]:
        """Normalize post-session record"""
        return {
            'id': record.get('ID'),
            'type': 'post_session',
            'instructor_name': record.get('Instructor_Name'),
            'session_date': record.get('Session_Date'),
            'session_type': record.get('Session_Type'),
            'feedback': record.get('Feedback'),
            'issues_encountered': record.get('Issues_Encountered'),
            'student_participation': record.get('Student_Participation'),
            'timestamp': record.get('Added_Time'),
            'raw_data': record
        }
    
    def _normalize_query_record(self, record: Dict) -> Dict[str, Any]:
        """Normalize query record"""
        return {
            'id': record.get('ID'),
            'type': 'query',
            'reporter_name': record.get('Reporter_Name'),
            'query_type': record.get('Query_Type'),
            'description': record.get('Description'),
            'priority': record.get('Priority'),
            'status': record.get('Status'),
            'assigned_to': record.get('Assigned_To'),
            'timestamp': record.get('Added_Time'),
            'raw_data': record
        }