import logging
import os
from datetime import datetime
from typing import List, Dict
from models import ProcessingResult, CategorizedTicket
from zoho_client import ZohoClient
from clickup_client import ClickUpClient
from categorizer import TicketCategorizer
from config import TEAM_CLICKUP_MAPPING, LOG_DIR

class AutomationAgent:
    def __init__(self):
        self.zoho_client = ZohoClient()
        self.clickup_client = ClickUpClient()
        self.categorizer = TicketCategorizer()
        self.logger = logging.getLogger(__name__)
        self.processed_tickets = set()  # Track processed ticket IDs
        
    def run_automation(self, hours_back: int = 24) -> Dict:
        """Run the complete automation workflow"""
        self.logger.info(f"Starting automation workflow for tickets from last {hours_back} hours")
        
        results = {
            'timestamp': datetime.now(),
            'tickets_fetched': 0,
            'tickets_processed': 0,
            'tasks_created': 0,
            'errors': 0,
            'processing_results': []
        }
        
        try:
            # Step 1: Fetch tickets from Zoho
            self.logger.info("Fetching tickets from Zoho Desk...")
            tickets = self.zoho_client.fetch_recent_tickets(hours_back)
            results['tickets_fetched'] = len(tickets)
            
            if not tickets:
                self.logger.info("No tickets found to process")
                return results
            
            # Step 2: Consolidate tickets
            self.logger.info("Consolidating tickets...")
            consolidated_tickets = self.categorizer.consolidate_tickets(tickets)
            
            # Step 3: Categorize tickets
            self.logger.info("Categorizing tickets...")
            categorized_tickets = self.categorizer.categorize_tickets(consolidated_tickets)
            
            # Step 4: Process each categorized ticket
            self.logger.info("Processing categorized tickets...")
            for categorized_ticket in categorized_tickets:
                result = self._process_ticket(categorized_ticket)
                results['processing_results'].append(result)
                results['tickets_processed'] += 1
                
                if result.success:
                    results['tasks_created'] += 1
                else:
                    results['errors'] += 1
            
            self.logger.info(f"Automation completed: {results['tasks_created']} tasks created, "
                           f"{results['errors']} errors")
            
        except Exception as e:
            self.logger.error(f"Automation workflow failed: {e}")
            results['errors'] += 1
        
        # Log summary
        self._log_summary(results)
        return results
    
    def _process_ticket(self, categorized_ticket: CategorizedTicket) -> ProcessingResult:
        """Process a single categorized ticket"""
        ticket = categorized_ticket.ticket
        
        try:
            # Check if we've already processed this ticket
            if ticket.id in self.processed_tickets:
                self.logger.debug(f"Ticket {ticket.id} already processed, skipping")
                return ProcessingResult(
                    ticket_id=ticket.id,
                    category=categorized_ticket.category,
                    team=categorized_ticket.team,
                    clickup_task_id=None,
                    success=True,
                    error_message="Already processed",
                    timestamp=datetime.now()
                )
            
            # Get the appropriate ClickUp list ID
            list_id = TEAM_CLICKUP_MAPPING.get(categorized_ticket.team)
            if not list_id:
                error_msg = f"No ClickUp list configured for team: {categorized_ticket.team}"
                self.logger.error(error_msg)
                return ProcessingResult(
                    ticket_id=ticket.id,
                    category=categorized_ticket.category,
                    team=categorized_ticket.team,
                    clickup_task_id=None,
                    success=False,
                    error_message=error_msg,
                    timestamp=datetime.now()
                )
            
            # Check if task already exists
            existing_task_id = self.clickup_client.check_existing_task(ticket.id, list_id)
            if existing_task_id:
                self.logger.info(f"Task already exists for ticket {ticket.id}: {existing_task_id}")
                self.processed_tickets.add(ticket.id)
                return ProcessingResult(
                    ticket_id=ticket.id,
                    category=categorized_ticket.category,
                    team=categorized_ticket.team,
                    clickup_task_id=existing_task_id,
                    success=True,
                    error_message=None,
                    timestamp=datetime.now()
                )
            
            # Create new ClickUp task
            clickup_task = self.clickup_client.create_task(categorized_ticket)
            
            if clickup_task:
                self.processed_tickets.add(ticket.id)
                self.logger.info(f"Successfully created task {clickup_task.id} for ticket {ticket.id}")
                return ProcessingResult(
                    ticket_id=ticket.id,
                    category=categorized_ticket.category,
                    team=categorized_ticket.team,
                    clickup_task_id=clickup_task.id,
                    success=True,
                    error_message=None,
                    timestamp=datetime.now()
                )
            else:
                error_msg = "Failed to create ClickUp task"
                return ProcessingResult(
                    ticket_id=ticket.id,
                    category=categorized_ticket.category,
                    team=categorized_ticket.team,
                    clickup_task_id=None,
                    success=False,
                    error_message=error_msg,
                    timestamp=datetime.now()
                )
                
        except Exception as e:
            error_msg = f"Error processing ticket: {str(e)}"
            self.logger.error(f"Failed to process ticket {ticket.id}: {e}")
            return ProcessingResult(
                ticket_id=ticket.id,
                category=categorized_ticket.category,
                team=categorized_ticket.team,
                clickup_task_id=None,
                success=False,
                error_message=error_msg,
                timestamp=datetime.now()
            )
    
    def _log_summary(self, results: Dict):
        """Log a summary of the automation run"""
        summary = f"""
=== Automation Summary ===
Timestamp: {results['timestamp']}
Tickets Fetched: {results['tickets_fetched']}
Tickets Processed: {results['tickets_processed']}
Tasks Created: {results['tasks_created']}
Errors: {results['errors']}

Processing Results:
"""
        
        for result in results['processing_results']:
            status = "✓" if result.success else "✗"
            summary += f"{status} {result.ticket_id} → {result.category.value} → {result.team.value}"
            if result.clickup_task_id:
                summary += f" → Task: {result.clickup_task_id}"
            if result.error_message:
                summary += f" (Error: {result.error_message})"
            summary += "\n"
        
        self.logger.info(summary)
        
        # Also write to a summary file
        os.makedirs(LOG_DIR, exist_ok=True)
        summary_file = os.path.join(LOG_DIR, f"summary_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt")
        with open(summary_file, 'w') as f:
            f.write(summary)