import schedule
import time
import logging
from datetime import datetime
from automation_agent import AutomationAgent

class AutomationScheduler:
    def __init__(self):
        self.agent = AutomationAgent()
        self.logger = logging.getLogger(__name__)
        self.is_running = False
        
    def run_scheduled_automation(self):
        """Run the automation and handle any errors"""
        try:
            self.logger.info("Starting scheduled automation run")
            results = self.agent.run_automation()
            
            # Log results
            self.logger.info(f"Scheduled run completed: "
                           f"{results['tasks_created']} tasks created, "
                           f"{results['errors']} errors")
            
        except Exception as e:
            self.logger.error(f"Scheduled automation failed: {e}")
    
    def start_scheduler(self):
        """Start the scheduler to run automation every hour"""
        self.logger.info("Starting automation scheduler (runs every hour)")
        
        # Schedule the job to run every hour
        schedule.every().hour.do(self.run_scheduled_automation)
        
        # Also run immediately on startup
        self.run_scheduled_automation()
        
        self.is_running = True
        
        try:
            while self.is_running:
                schedule.run_pending()
                time.sleep(60)  # Check every minute
                
        except KeyboardInterrupt:
            self.logger.info("Scheduler stopped by user")
        except Exception as e:
            self.logger.error(f"Scheduler error: {e}")
        finally:
            self.is_running = False
    
    def stop_scheduler(self):
        """Stop the scheduler"""
        self.is_running = False
        self.logger.info("Scheduler stop requested")
    
    def run_manual(self, hours_back: int = 24):
        """Run automation manually with custom time range"""
        self.logger.info(f"Running manual automation for last {hours_back} hours")
        return self.agent.run_automation(hours_back)