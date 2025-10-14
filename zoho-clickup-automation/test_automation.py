#!/usr/bin/env python3
"""
Test script for Zoho to ClickUp Automation Agent

This script tests the automation system with mock data to validate
all components work correctly before using real API keys.
"""

import logging
import os
import sys
from datetime import datetime, timedelta
from unittest.mock import Mock, patch
from models import ZohoTicket, CategorizedTicket, ClickUpTask
from categorizer import TicketCategorizer
from automation_agent import AutomationAgent
from config import TicketCategory, Team

def setup_test_logging():
    """Setup logging for testing"""
    logging.basicConfig(
        level=logging.INFO,
        format='%(levelname)s: %(message)s'
    )
    return logging.getLogger(__name__)

def create_test_tickets():
    """Create sample tickets for testing"""
    now = datetime.now()
    
    test_tickets = [
        ZohoTicket(
            id="T001",
            subject="Quiz not loading properly",
            description="Students are reporting that the quiz assessment is not loading. They get a blank screen when trying to access the quiz module.",
            status="Open",
            priority="High",
            created_time=now - timedelta(hours=2),
            modified_time=now - timedelta(hours=1),
            contact_id="C001",
            contact_email="student@example.com"
        ),
        ZohoTicket(
            id="T002", 
            subject="Cannot access portal login",
            description="User cannot open the learning portal. Getting 'site access denied' error when trying to login.",
            status="Open",
            priority="Medium",
            created_time=now - timedelta(hours=3),
            modified_time=now - timedelta(hours=2),
            contact_id="C002",
            contact_email="teacher@example.com"
        ),
        ZohoTicket(
            id="T003",
            subject="Content bundle missing from curriculum",
            description="The new content set for Module 5 is not appearing in the curriculum bundle. Students cannot access the materials.",
            status="Open", 
            priority="Medium",
            created_time=now - timedelta(hours=4),
            modified_time=now - timedelta(hours=3),
            contact_id="C003",
            contact_email="admin@example.com"
        ),
        ZohoTicket(
            id="T004",
            subject="Need instructor role added for new mentor",
            description="Please add instructor permission and role flag for the new mentor John Doe. He needs access to the instructor categories.",
            status="Open",
            priority="Low", 
            created_time=now - timedelta(hours=5),
            modified_time=now - timedelta(hours=4),
            contact_id="C004",
            contact_email="hr@example.com"
        ),
        ZohoTicket(
            id="T005",
            subject="Unit unlock issue for advanced course",
            description="Students completed prerequisites but the advanced unit is not available. Unit not unlocking automatically.",
            status="Open",
            priority="High",
            created_time=now - timedelta(hours=1),
            modified_time=now - timedelta(hours=1),
            contact_id="C005", 
            contact_email="support@example.com"
        ),
        ZohoTicket(
            id="T006",
            subject="Feedback grooming check needed",
            description="Please review the feedback grooming process for the instructor evaluation system. Need grooming check for quality assurance.",
            status="Open",
            priority="Medium",
            created_time=now - timedelta(hours=6),
            modified_time=now - timedelta(hours=5),
            contact_id="C006",
            contact_email="quality@example.com"
        ),
        # Duplicate ticket for testing consolidation
        ZohoTicket(
            id="T007",
            subject="Quiz not loading properly", 
            description="Same issue as before - quiz assessment blank screen",
            status="Open",
            priority="High",
            created_time=now - timedelta(hours=1),
            modified_time=now - timedelta(minutes=30),
            contact_id="C007",
            contact_email="student2@example.com"
        )
    ]
    
    return test_tickets

def test_categorization():
    """Test the ticket categorization system"""
    logger = logging.getLogger(__name__)
    logger.info("Testing ticket categorization...")
    
    categorizer = TicketCategorizer()
    test_tickets = create_test_tickets()
    
    # Test individual categorization
    expected_categories = {
        "T001": TicketCategory.QUIZ_ISSUES,
        "T002": TicketCategory.PORTAL_ACCESS, 
        "T003": TicketCategory.CONTENT_BUNDLE,
        "T004": TicketCategory.FEATURE_FLAGS,  # This has "role" and "flag" keywords
        "T005": TicketCategory.UNITS_UNLOCK,
        "T006": TicketCategory.GROOMING_CHECK,
        "T007": TicketCategory.QUIZ_ISSUES
    }
    
    results = []
    for ticket in test_tickets:
        categorized = categorizer.categorize_ticket(ticket)
        expected = expected_categories[ticket.id]
        
        success = categorized.category == expected
        results.append(success)
        
        status = "✓" if success else "✗"
        logger.info(f"{status} {ticket.id}: {categorized.category.value} "
                   f"(confidence: {categorized.confidence_score:.2f}, "
                   f"keywords: {categorized.matched_keywords})")
        
        if not success:
            logger.warning(f"  Expected: {expected.value}")
    
    success_rate = sum(results) / len(results) * 100
    logger.info(f"Categorization success rate: {success_rate:.1f}%")
    
    return success_rate >= 80  # 80% success rate threshold

def test_consolidation():
    """Test ticket consolidation (deduplication)"""
    logger = logging.getLogger(__name__)
    logger.info("Testing ticket consolidation...")
    
    categorizer = TicketCategorizer()
    test_tickets = create_test_tickets()
    
    logger.info(f"Original tickets: {len(test_tickets)}")
    consolidated = categorizer.consolidate_tickets(test_tickets)
    logger.info(f"After consolidation: {len(consolidated)}")
    
    # Should remove the duplicate quiz ticket
    expected_count = len(test_tickets) - 1  # One duplicate should be removed
    success = len(consolidated) == expected_count
    
    status = "✓" if success else "✗"
    logger.info(f"{status} Consolidation test: removed {len(test_tickets) - len(consolidated)} duplicates")
    
    return success

def test_team_mapping():
    """Test category to team mapping"""
    logger = logging.getLogger(__name__)
    logger.info("Testing team mapping...")
    
    categorizer = TicketCategorizer()
    test_tickets = create_test_tickets()
    categorized_tickets = categorizer.categorize_tickets(test_tickets)
    
    expected_teams = {
        TicketCategory.QUIZ_ISSUES: Team.CURRICULUM,
        TicketCategory.PORTAL_ACCESS: Team.PRODUCT_TECH,
        TicketCategory.CONTENT_BUNDLE: Team.CURRICULUM,
        TicketCategory.INSTRUCTOR_CATEGORIES: Team.INSTRUCTOR,
        TicketCategory.UNITS_UNLOCK: Team.CURRICULUM,
        TicketCategory.GROOMING_CHECK: Team.INSTRUCTOR
    }
    
    results = []
    for categorized in categorized_tickets:
        expected_team = expected_teams.get(categorized.category, Team.PRODUCT_TECH)
        success = categorized.team == expected_team
        results.append(success)
        
        status = "✓" if success else "✗"
        logger.info(f"{status} {categorized.ticket.id}: {categorized.category.value} → {categorized.team.value}")
    
    success_rate = sum(results) / len(results) * 100
    logger.info(f"Team mapping success rate: {success_rate:.1f}%")
    
    return success_rate >= 90

def test_mock_automation():
    """Test the full automation workflow with mocked API calls"""
    logger = logging.getLogger(__name__)
    logger.info("Testing full automation workflow with mocks...")
    
    # Mock the API clients at the module level
    with patch('automation_agent.ZohoClient') as mock_zoho, \
         patch('automation_agent.ClickUpClient') as mock_clickup:
        
        # Setup Zoho mock
        mock_zoho_instance = Mock()
        mock_zoho.return_value = mock_zoho_instance
        mock_zoho_instance.fetch_recent_tickets.return_value = create_test_tickets()
        
        # Setup ClickUp mock
        mock_clickup_instance = Mock()
        mock_clickup.return_value = mock_clickup_instance
        mock_clickup_instance.check_existing_task.return_value = None  # No existing tasks
        mock_clickup_instance.create_task.return_value = ClickUpTask(
            id="TASK_123",
            name="Test Task",
            description="Test Description", 
            list_id="LIST_123",
            status="to do",
            url="https://app.clickup.com/t/TASK_123"
        )
        
        # Run automation
        agent = AutomationAgent()
        results = agent.run_automation(24)
        
        # Validate results
        success = (
            results['tickets_fetched'] > 0 and
            results['tickets_processed'] > 0 and
            results['tasks_created'] > 0 and
            results['errors'] == 0
        )
        
        status = "✓" if success else "✗"
        logger.info(f"{status} Mock automation test:")
        logger.info(f"  Tickets fetched: {results['tickets_fetched']}")
        logger.info(f"  Tickets processed: {results['tickets_processed']}")
        logger.info(f"  Tasks created: {results['tasks_created']}")
        logger.info(f"  Errors: {results['errors']}")
        
        return success

def test_configuration():
    """Test configuration validation"""
    logger = logging.getLogger(__name__)
    logger.info("Testing configuration...")
    
    from config import ZOHO_CONFIG, CLICKUP_CONFIG, TEAM_CLICKUP_MAPPING
    
    # Check that all config values are loaded
    config_checks = [
        ZOHO_CONFIG['client_id'] is not None,
        ZOHO_CONFIG['client_secret'] is not None,
        ZOHO_CONFIG['refresh_token'] is not None,
        CLICKUP_CONFIG['api_token'] is not None,
        all(list_id is not None for list_id in TEAM_CLICKUP_MAPPING.values())
    ]
    
    success = all(config_checks)
    status = "✓" if success else "✗"
    logger.info(f"{status} Configuration validation")
    
    if success:
        logger.info("  All required configuration values are present")
    else:
        logger.warning("  Some configuration values are missing")
    
    return success

def run_all_tests():
    """Run all tests and report results"""
    logger = setup_test_logging()
    logger.info("Starting Zoho to ClickUp Automation Tests")
    logger.info("=" * 50)
    
    tests = [
        ("Configuration", test_configuration),
        ("Categorization", test_categorization),
        ("Consolidation", test_consolidation), 
        ("Team Mapping", test_team_mapping),
        ("Mock Automation", test_mock_automation)
    ]
    
    results = []
    for test_name, test_func in tests:
        logger.info(f"\n--- {test_name} Test ---")
        try:
            result = test_func()
            results.append((test_name, result))
        except Exception as e:
            logger.error(f"Test {test_name} failed with error: {e}")
            results.append((test_name, False))
    
    # Summary
    logger.info("\n" + "=" * 50)
    logger.info("TEST SUMMARY")
    logger.info("=" * 50)
    
    passed = 0
    for test_name, result in results:
        status = "PASS" if result else "FAIL"
        logger.info(f"{test_name}: {status}")
        if result:
            passed += 1
    
    logger.info(f"\nOverall: {passed}/{len(results)} tests passed")
    
    if passed == len(results):
        logger.info("🎉 All tests passed! System is ready for API integration.")
        return True
    else:
        logger.warning("⚠️  Some tests failed. Please review the issues above.")
        return False

if __name__ == '__main__':
    success = run_all_tests()
    sys.exit(0 if success else 1)