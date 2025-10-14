#!/usr/bin/env python3
"""
Zoho to ClickUp Automation Agent

This script fetches tickets from Zoho Desk, categorizes them, and creates
corresponding tasks in ClickUp based on team responsibility.
"""

import argparse
import logging
import os
import sys
from datetime import datetime
from scheduler import AutomationScheduler
from automation_agent import AutomationAgent
from config import LOG_DIR, LOG_LEVEL

def setup_logging():
    """Setup logging configuration"""
    os.makedirs(LOG_DIR, exist_ok=True)
    
    # Create formatters
    detailed_formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    simple_formatter = logging.Formatter(
        '%(levelname)s: %(message)s'
    )
    
    # Setup root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, LOG_LEVEL.upper(), logging.INFO))
    
    # Console handler
    console_handler = logging.StreamHandler(sys.stdout)
    console_handler.setFormatter(simple_formatter)
    console_handler.setLevel(logging.INFO)
    root_logger.addHandler(console_handler)
    
    # File handler
    log_file = os.path.join(LOG_DIR, f"automation_{datetime.now().strftime('%Y%m%d')}.log")
    file_handler = logging.FileHandler(log_file)
    file_handler.setFormatter(detailed_formatter)
    file_handler.setLevel(logging.DEBUG)
    root_logger.addHandler(file_handler)
    
    return root_logger

def validate_environment():
    """Validate that all required environment variables are set"""
    required_vars = [
        'ZOHO_CLIENT_ID',
        'ZOHO_CLIENT_SECRET', 
        'ZOHO_REFRESH_TOKEN',
        'ZOHO_ORG_ID',
        'CLICKUP_API_TOKEN',
        'CLICKUP_PRODUCT_LIST_ID',
        'CLICKUP_CURRICULUM_LIST_ID',
        'CLICKUP_INSTRUCTOR_LIST_ID'
    ]
    
    missing_vars = []
    for var in required_vars:
        if not os.getenv(var):
            missing_vars.append(var)
    
    if missing_vars:
        print(f"Error: Missing required environment variables: {', '.join(missing_vars)}")
        print("Please check your .env file or environment configuration.")
        return False
    
    return True

def main():
    """Main entry point"""
    parser = argparse.ArgumentParser(description='Zoho to ClickUp Automation Agent')
    parser.add_argument('--mode', choices=['manual', 'scheduled'], default='manual',
                       help='Run mode: manual (one-time) or scheduled (continuous)')
    parser.add_argument('--hours', type=int, default=24,
                       help='Hours back to fetch tickets (default: 24)')
    parser.add_argument('--validate-only', action='store_true',
                       help='Only validate configuration without running')
    
    args = parser.parse_args()
    
    # Setup logging
    logger = setup_logging()
    logger.info("Starting Zoho to ClickUp Automation Agent")
    
    # Validate environment
    if not validate_environment():
        sys.exit(1)
    
    if args.validate_only:
        logger.info("Configuration validation passed")
        return
    
    try:
        if args.mode == 'scheduled':
            # Run in scheduled mode
            scheduler = AutomationScheduler()
            logger.info("Starting in scheduled mode (runs every hour)")
            scheduler.start_scheduler()
            
        else:
            # Run in manual mode
            logger.info(f"Starting in manual mode (last {args.hours} hours)")
            agent = AutomationAgent()
            results = agent.run_automation(args.hours)
            
            # Print summary
            print(f"\n=== Automation Results ===")
            print(f"Tickets Fetched: {results['tickets_fetched']}")
            print(f"Tickets Processed: {results['tickets_processed']}")
            print(f"Tasks Created: {results['tasks_created']}")
            print(f"Errors: {results['errors']}")
            
            if results['errors'] > 0:
                print(f"\nCheck logs in {LOG_DIR} for error details")
            
    except KeyboardInterrupt:
        logger.info("Automation stopped by user")
    except Exception as e:
        logger.error(f"Automation failed: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()