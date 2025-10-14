#!/usr/bin/env python3
"""
Zoho Feedback Processing Tool
Processes feedback data from multiple sources and creates actionable insights
"""

import asyncio
import json
from datetime import datetime
from typing import Dict, List, Any
from dataclasses import dataclass, asdict
import logging

from services.zoho_connector import ZohoConnector
from services.data_processor import DataProcessor
from services.task_manager import TaskManager
from services.notification_service import NotificationService
from utils.config import Config

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

@dataclass
class ProcessingResult:
    """Result of feedback processing"""
    total_records: int
    consolidated_issues: int
    tasks_created: int
    notifications_sent: int
    processing_time: float
    timestamp: str

class FeedbackProcessor:
    """Main feedback processing orchestrator"""
    
    def __init__(self):
        self.config = Config()
        self.zoho = ZohoConnector()
        self.processor = DataProcessor()
        self.task_manager = TaskManager()
        self.notifier = NotificationService()
    
    async def process_all_feedback(self) -> ProcessingResult:
        """Process all feedback sources according to workflow"""
        start_time = datetime.now()
        logger.info("Starting feedback processing workflow...")
        
        try:
            # Step 1: Collect data from all sources
            raw_data = await self._collect_all_data()
            logger.info(f"Collected {len(raw_data)} total records")
            
            # Step 2: Process and consolidate data
            processed_data = self.processor.process_feedback_data(raw_data)
            logger.info(f"Processed into {len(processed_data)} consolidated issues")
            
            # Step 3: Create tasks for significant issues
            tasks_created = await self._create_tasks(processed_data)
            logger.info(f"Created {tasks_created} tasks")
            
            # Step 4: Send notifications
            notifications_sent = await self._send_notifications(processed_data)
            logger.info(f"Sent {notifications_sent} notifications")
            
            # Calculate processing time
            processing_time = (datetime.now() - start_time).total_seconds()
            
            result = ProcessingResult(
                total_records=len(raw_data),
                consolidated_issues=len(processed_data),
                tasks_created=tasks_created,
                notifications_sent=notifications_sent,
                processing_time=processing_time,
                timestamp=datetime.now().isoformat()
            )
            
            logger.info(f"Processing completed in {processing_time:.2f} seconds")
            return result
            
        except Exception as e:
            logger.error(f"Error during processing: {str(e)}")
            raise
    
    async def _collect_all_data(self) -> List[Dict[str, Any]]:
        """Collect data from all Zoho sources"""
        all_data = []
        
        # Collect from different sources as shown in workflow
        sources = [
            ('students', self.zoho.get_student_feedback),
            ('instructors', self.zoho.get_instructor_feedback), 
            ('others', self.zoho.get_other_feedback),
            ('post_session', self.zoho.get_post_session_forms),
            ('queries', self.zoho.get_queries)
        ]
        
        for source_name, fetch_method in sources:
            try:
                data = await fetch_method()
                for item in data:
                    item['source'] = source_name
                all_data.extend(data)
                logger.info(f"Collected {len(data)} records from {source_name}")
            except Exception as e:
                logger.warning(f"Failed to collect from {source_name}: {str(e)}")
        
        return all_data
    
    async def _create_tasks(self, processed_data: List[Dict]) -> int:
        """Create tasks for consolidated issues"""
        tasks_created = 0
        
        for issue in processed_data:
            if issue.get('requires_action', False):
                try:
                    await self.task_manager.create_task(issue)
                    tasks_created += 1
                except Exception as e:
                    logger.error(f"Failed to create task for issue {issue.get('id')}: {str(e)}")
        
        return tasks_created
    
    async def _send_notifications(self, processed_data: List[Dict]) -> int:
        """Send notifications for high-priority issues"""
        notifications_sent = 0
        
        high_priority_issues = [
            issue for issue in processed_data 
            if issue.get('priority') == 'high'
        ]
        
        if high_priority_issues:
            try:
                await self.notifier.send_summary_notification(high_priority_issues)
                notifications_sent = len(high_priority_issues)
            except Exception as e:
                logger.error(f"Failed to send notifications: {str(e)}")
        
        return notifications_sent

async def main():
    """Main entry point"""
    processor = FeedbackProcessor()
    
    try:
        result = await processor.process_all_feedback()
        
        # Print results
        print("\n" + "="*50)
        print("FEEDBACK PROCESSING COMPLETE")
        print("="*50)
        print(f"Total Records Processed: {result.total_records}")
        print(f"Consolidated Issues: {result.consolidated_issues}")
        print(f"Tasks Created: {result.tasks_created}")
        print(f"Notifications Sent: {result.notifications_sent}")
        print(f"Processing Time: {result.processing_time:.2f} seconds")
        print(f"Completed At: {result.timestamp}")
        print("="*50)
        
        # Save results to file
        with open(f"processing_results_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json", 'w') as f:
            json.dump(asdict(result), f, indent=2)
        
    except Exception as e:
        logger.error(f"Processing failed: {str(e)}")
        return 1
    
    return 0

if __name__ == "__main__":
    exit_code = asyncio.run(main())
    exit(exit_code)