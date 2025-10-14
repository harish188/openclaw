#!/usr/bin/env python3
"""
Test script to validate Zoho Feedback Tool setup
"""

import asyncio
import sys
from datetime import datetime
import json

def test_imports():
    """Test if all required modules can be imported"""
    print("🧪 Testing imports...")
    
    try:
        from utils.config import Config
        print("  ✅ Config module")
        
        from services.zoho_connector import ZohoConnector
        print("  ✅ Zoho Connector")
        
        from services.data_processor import DataProcessor
        print("  ✅ Data Processor")
        
        from services.task_manager import TaskManager
        print("  ✅ Task Manager")
        
        from services.notification_service import NotificationService
        print("  ✅ Notification Service")
        
        from main import FeedbackProcessor
        print("  ✅ Main Processor")
        
        return True
        
    except ImportError as e:
        print(f"  ❌ Import error: {e}")
        return False

def test_config():
    """Test configuration loading"""
    print("\n🧪 Testing configuration...")
    
    try:
        from utils.config import Config
        config = Config()
        
        # Check if basic config loads
        summary = config.get_summary()
        print(f"  ✅ Configuration loaded")
        print(f"  📋 App Name: {config.zoho_app_name}")
        print(f"  📋 Task System: {config.task_system}")
        print(f"  📋 Notification Method: {config.notification_method}")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Configuration error: {e}")
        return False

def test_data_processor():
    """Test data processing with sample data"""
    print("\n🧪 Testing data processor...")
    
    try:
        from services.data_processor import DataProcessor
        
        processor = DataProcessor()
        
        # Create sample data
        sample_data = [
            {
                'id': '1',
                'type': 'student_feedback',
                'student_name': 'John Doe',
                'instructor_name': 'Jane Smith',
                'feedback': 'Audio was not working properly during the session',
                'timestamp': datetime.now().isoformat()
            },
            {
                'id': '2', 
                'type': 'instructor_feedback',
                'instructor_name': 'Jane Smith',
                'technical_issues': 'Students had microphone problems',
                'timestamp': datetime.now().isoformat()
            },
            {
                'id': '3',
                'type': 'query',
                'reporter_name': 'Bob Wilson',
                'description': 'Audio issues during online class',
                'priority': 'high',
                'timestamp': datetime.now().isoformat()
            }
        ]
        
        # Process sample data
        results = processor.process_feedback_data(sample_data)
        
        print(f"  ✅ Processed {len(sample_data)} sample records")
        print(f"  📊 Generated {len(results)} consolidated issues")
        
        if results:
            print(f"  📋 Sample issue: {results[0]['title']}")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Data processor error: {e}")
        return False

async def test_zoho_connector():
    """Test Zoho connector (without making actual API calls)"""
    print("\n🧪 Testing Zoho connector...")
    
    try:
        from services.zoho_connector import ZohoConnector
        
        connector = ZohoConnector()
        
        # Test initialization
        print(f"  ✅ Connector initialized")
        print(f"  📋 Base URL: {connector.base_url}")
        
        # Note: We don't test actual API calls to avoid authentication issues
        print("  ℹ️  Skipping API calls (requires valid credentials)")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Zoho connector error: {e}")
        return False

def test_task_manager():
    """Test task manager initialization"""
    print("\n🧪 Testing task manager...")
    
    try:
        from services.task_manager import TaskManager
        
        manager = TaskManager()
        
        # Test sample task data preparation
        sample_issue = {
            'id': 'test_issue',
            'title': 'Test Audio Issue',
            'description': 'Sample audio problem for testing',
            'priority': 'high',
            'issue_type': 'audio_issues',
            'frequency': 3,
            'affected_count': 2
        }
        
        task_data = manager._prepare_task_data(sample_issue)
        
        print(f"  ✅ Task manager initialized")
        print(f"  📋 Sample task: {task_data['name']}")
        print(f"  📋 Priority: {task_data['priority']}")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Task manager error: {e}")
        return False

def test_notification_service():
    """Test notification service initialization"""
    print("\n🧪 Testing notification service...")
    
    try:
        from services.notification_service import NotificationService
        
        service = NotificationService()
        
        # Test message generation
        sample_issues = [{
            'title': 'Test Audio Issues (3 reports)',
            'priority': 'high',
            'frequency': 3,
            'affected_count': 2,
            'issue_type': 'audio_issues',
            'description': 'Sample description for testing'
        }]
        
        # Test email content generation
        html_content = service._generate_email_html(sample_issues)
        text_content = service._generate_email_text(sample_issues)
        slack_message = service._generate_slack_message(sample_issues)
        
        print(f"  ✅ Notification service initialized")
        print(f"  📧 Email content generated ({len(html_content)} chars)")
        print(f"  📱 Slack message generated")
        
        return True
        
    except Exception as e:
        print(f"  ❌ Notification service error: {e}")
        return False

async def run_all_tests():
    """Run all tests"""
    print("🚀 Running Zoho Feedback Tool Tests")
    print("=" * 50)
    
    tests = [
        ("Imports", test_imports),
        ("Configuration", test_config),
        ("Data Processor", test_data_processor),
        ("Zoho Connector", test_zoho_connector),
        ("Task Manager", test_task_manager),
        ("Notification Service", test_notification_service)
    ]
    
    passed = 0
    total = len(tests)
    
    for test_name, test_func in tests:
        try:
            if asyncio.iscoroutinefunction(test_func):
                result = await test_func()
            else:
                result = test_func()
            
            if result:
                passed += 1
        except Exception as e:
            print(f"  ❌ {test_name} test failed: {e}")
    
    print("\n" + "=" * 50)
    print(f"📊 Test Results: {passed}/{total} tests passed")
    
    if passed == total:
        print("✅ All tests passed! The tool is ready to use.")
        print("\nNext steps:")
        print("1. Configure your .env file with actual credentials")
        print("2. Run: python run_tool.py --config-check")
        print("3. Run: python run_tool.py")
        return 0
    else:
        print("❌ Some tests failed. Please check the errors above.")
        return 1

def main():
    """Main test function"""
    return asyncio.run(run_all_tests())

if __name__ == "__main__":
    sys.exit(main())