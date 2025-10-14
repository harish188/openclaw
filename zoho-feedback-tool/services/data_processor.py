"""
Data Processing Service
Consolidates and analyzes feedback data from multiple sources
"""

import re
from typing import Dict, List, Any, Set
from collections import defaultdict, Counter
from datetime import datetime, timedelta
import logging

logger = logging.getLogger(__name__)

class DataProcessor:
    """Processes and consolidates feedback data"""
    
    def __init__(self):
        self.consolidation_threshold = 2  # Minimum occurrences to create consolidated issue
        self.priority_weights = {
            'urgent': 10,
            'high': 5,
            'medium': 3,
            'low': 1
        }
    
    def process_feedback_data(self, raw_data: List[Dict[str, Any]]) -> List[Dict[str, Any]]:
        """Process raw feedback data into consolidated issues"""
        logger.info(f"Processing {len(raw_data)} feedback records")
        
        # Group similar issues
        issue_groups = self._group_similar_issues(raw_data)
        
        # Create consolidated issues
        consolidated_issues = []
        for issue_key, items in issue_groups.items():
            if len(items) >= self.consolidation_threshold:
                consolidated_issue = self._create_consolidated_issue(issue_key, items)
                consolidated_issues.append(consolidated_issue)
        
        # Sort by priority and frequency
        consolidated_issues.sort(key=lambda x: (x['priority_score'], x['frequency']), reverse=True)
        
        logger.info(f"Created {len(consolidated_issues)} consolidated issues")
        return consolidated_issues
    
    def _group_similar_issues(self, data: List[Dict[str, Any]]) -> Dict[str, List[Dict]]:
        """Group similar issues together"""
        issue_groups = defaultdict(list)
        
        for item in data:
            issue_keys = self._extract_issue_keys(item)
            
            for issue_key in issue_keys:
                issue_groups[issue_key].append(item)
        
        return dict(issue_groups)
    
    def _extract_issue_keys(self, item: Dict[str, Any]) -> Set[str]:
        """Extract issue classification keys from feedback item"""
        text_fields = [
            item.get('feedback', ''),
            item.get('issues', ''),
            item.get('description', ''),
            item.get('technical_issues', ''),
            item.get('platform_issues', ''),
            item.get('issues_encountered', '')
        ]
        
        combined_text = ' '.join(filter(None, text_fields)).lower()
        
        issue_keys = set()
        
        # Define issue patterns with keywords
        issue_patterns = {
            'audio_issues': [
                'audio', 'sound', 'microphone', 'mic', 'hearing', 'volume', 
                'mute', 'unmute', 'speaker', 'headset'
            ],
            'video_issues': [
                'video', 'camera', 'webcam', 'screen', 'display', 'visual',
                'face not visible', 'screen not capturing', 'grooming check'
            ],
            'connectivity_issues': [
                'connection', 'network', 'internet', 'lag', 'disconnected',
                'slow', 'timeout', 'offline', 'bandwidth'
            ],
            'platform_bugs': [
                'bug', 'error', 'crash', 'freeze', 'not working', 'broken',
                'glitch', 'malfunction', 'system error'
            ],
            'content_issues': [
                'content', 'material', 'slides', 'presentation', 'curriculum',
                'lesson', 'outdated', 'incorrect'
            ],
            'scheduling_issues': [
                'schedule', 'time', 'timing', 'late', 'early', 'reschedule',
                'calendar', 'appointment'
            ],
            'student_engagement': [
                'engagement', 'participation', 'attention', 'distracted',
                'unresponsive', 'inactive', 'disengaged'
            ],
            'instructor_support': [
                'support', 'help', 'assistance', 'guidance', 'training',
                'unclear', 'confused', 'need help'
            ],
            'assessment_issues': [
                'assessment', 'test', 'quiz', 'grade', 'scoring', 'evaluation',
                'feedback delay', 'results'
            ],
            'accessibility_issues': [
                'accessibility', 'disability', 'accommodation', 'special needs',
                'screen reader', 'keyboard navigation'
            ]
        }
        
        # Check for pattern matches
        for issue_type, keywords in issue_patterns.items():
            if any(keyword in combined_text for keyword in keywords):
                issue_keys.add(issue_type)
        
        # If no specific patterns found, categorize as general
        if not issue_keys:
            if item.get('type') == 'query':
                issue_keys.add('general_query')
            else:
                issue_keys.add('general_feedback')
        
        return issue_keys
    
    def _create_consolidated_issue(self, issue_key: str, items: List[Dict]) -> Dict[str, Any]:
        """Create a consolidated issue from grouped items"""
        
        # Calculate metrics
        frequency = len(items)
        affected_people = self._get_affected_people(items)
        priority_score = self._calculate_priority_score(items)
        
        # Determine priority level
        if priority_score >= 20 or frequency >= 10:
            priority = 'critical'
        elif priority_score >= 10 or frequency >= 5:
            priority = 'high'
        elif priority_score >= 5 or frequency >= 3:
            priority = 'medium'
        else:
            priority = 'low'
        
        # Generate description
        description = self._generate_issue_description(issue_key, items)
        
        # Determine if action is required
        requires_action = priority in ['critical', 'high'] or frequency >= 5
        
        # Get time range
        timestamps = [item.get('timestamp') for item in items if item.get('timestamp')]
        first_occurrence = min(timestamps) if timestamps else None
        latest_occurrence = max(timestamps) if timestamps else None
        
        return {
            'id': f"{issue_key}_{datetime.now().strftime('%Y%m%d_%H%M%S')}",
            'issue_type': issue_key,
            'title': self._generate_issue_title(issue_key, frequency),
            'description': description,
            'frequency': frequency,
            'priority': priority,
            'priority_score': priority_score,
            'affected_people': list(affected_people),
            'affected_count': len(affected_people),
            'requires_action': requires_action,
            'first_occurrence': first_occurrence,
            'latest_occurrence': latest_occurrence,
            'sources': list(set(item.get('type', 'unknown') for item in items)),
            'raw_items': items,
            'created_at': datetime.now().isoformat()
        }
    
    def _get_affected_people(self, items: List[Dict]) -> Set[str]:
        """Get unique list of affected people"""
        people = set()
        
        for item in items:
            # Add various name fields
            for field in ['student_name', 'instructor_name', 'reporter_name']:
                if item.get(field):
                    people.add(item[field])
        
        return people
    
    def _calculate_priority_score(self, items: List[Dict]) -> int:
        """Calculate priority score based on various factors"""
        score = 0
        
        # Base score from frequency
        score += len(items)
        
        # Add weight based on explicit priority
        for item in items:
            priority = item.get('priority', '').lower()
            score += self.priority_weights.get(priority, 0)
        
        # Add weight for recent items (last 7 days)
        recent_cutoff = datetime.now() - timedelta(days=7)
        recent_items = 0
        
        for item in items:
            timestamp_str = item.get('timestamp')
            if timestamp_str:
                try:
                    timestamp = datetime.fromisoformat(timestamp_str.replace('Z', '+00:00'))
                    if timestamp > recent_cutoff:
                        recent_items += 1
                except:
                    pass
        
        score += recent_items * 2  # Double weight for recent items
        
        return score
    
    def _generate_issue_title(self, issue_key: str, frequency: int) -> str:
        """Generate a descriptive title for the issue"""
        issue_titles = {
            'audio_issues': 'Audio and Sound Problems',
            'video_issues': 'Video and Camera Issues',
            'connectivity_issues': 'Network and Connectivity Problems',
            'platform_bugs': 'Platform Bugs and Errors',
            'content_issues': 'Content and Material Issues',
            'scheduling_issues': 'Scheduling and Timing Problems',
            'student_engagement': 'Student Engagement Concerns',
            'instructor_support': 'Instructor Support Needs',
            'assessment_issues': 'Assessment and Grading Issues',
            'accessibility_issues': 'Accessibility and Accommodation Needs',
            'general_query': 'General Queries and Questions',
            'general_feedback': 'General Feedback and Comments'
        }
        
        base_title = issue_titles.get(issue_key, issue_key.replace('_', ' ').title())
        return f"{base_title} ({frequency} reports)"
    
    def _generate_issue_description(self, issue_key: str, items: List[Dict]) -> str:
        """Generate detailed description for the consolidated issue"""
        frequency = len(items)
        affected_people = self._get_affected_people(items)
        
        description = f"**Issue Summary:** {issue_key.replace('_', ' ').title()}\n\n"
        description += f"**Frequency:** Reported {frequency} times\n"
        description += f"**Affected People:** {len(affected_people)} individuals\n"
        description += f"**People:** {', '.join(list(affected_people)[:10])}"
        
        if len(affected_people) > 10:
            description += f" and {len(affected_people) - 10} others"
        
        description += "\n\n**Sample Reports:**\n"
        
        # Add sample feedback (up to 3 examples)
        sample_count = 0
        for item in items[:5]:  # Check first 5 items
            if sample_count >= 3:
                break
                
            feedback_text = (
                item.get('feedback') or 
                item.get('description') or 
                item.get('issues') or 
                item.get('technical_issues') or
                'No details provided'
            )
            
            if feedback_text and feedback_text != 'No details provided':
                sample_count += 1
                reporter = (
                    item.get('student_name') or 
                    item.get('instructor_name') or 
                    item.get('reporter_name') or 
                    'Anonymous'
                )
                description += f"{sample_count}. **{reporter}:** {feedback_text[:200]}"
                if len(feedback_text) > 200:
                    description += "..."
                description += "\n"
        
        if frequency > sample_count:
            description += f"\n*...and {frequency - sample_count} more similar reports*"
        
        return description