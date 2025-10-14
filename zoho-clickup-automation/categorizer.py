import logging
from typing import List, Tuple
from models import ZohoTicket, CategorizedTicket
from config import TicketCategory, Team, CATEGORIZATION_RULES, CATEGORY_TEAM_MAPPING

class TicketCategorizer:
    def __init__(self):
        self.logger = logging.getLogger(__name__)
        
    def categorize_ticket(self, ticket: ZohoTicket) -> CategorizedTicket:
        """Categorize a single ticket based on content analysis"""
        # Combine subject and description for analysis
        content = f"{ticket.subject} {ticket.description}".lower()
        
        # Find the best matching category
        category, confidence, matched_keywords = self._find_best_category(content)
        
        # Map category to team
        team = CATEGORY_TEAM_MAPPING.get(category, Team.PRODUCT_TECH)
        
        self.logger.debug(f"Categorized ticket {ticket.id} as {category.value} "
                         f"(confidence: {confidence:.2f}, keywords: {matched_keywords})")
        
        return CategorizedTicket(
            ticket=ticket,
            category=category,
            team=team,
            confidence_score=confidence,
            matched_keywords=matched_keywords
        )
    
    def categorize_tickets(self, tickets: List[ZohoTicket]) -> List[CategorizedTicket]:
        """Categorize a list of tickets"""
        categorized = []
        
        for ticket in tickets:
            try:
                categorized_ticket = self.categorize_ticket(ticket)
                categorized.append(categorized_ticket)
            except Exception as e:
                self.logger.error(f"Failed to categorize ticket {ticket.id}: {e}")
                # Create a default categorization
                categorized.append(CategorizedTicket(
                    ticket=ticket,
                    category=TicketCategory.LEARNING_PORTAL,
                    team=Team.PRODUCT_TECH,
                    confidence_score=0.0,
                    matched_keywords=[]
                ))
        
        self.logger.info(f"Categorized {len(categorized)} tickets")
        return categorized
    
    def _find_best_category(self, content: str) -> Tuple[TicketCategory, float, List[str]]:
        """Find the best matching category for the given content"""
        best_category = TicketCategory.LEARNING_PORTAL  # Default
        best_score = 0.0
        best_keywords = []
        
        for category, keywords in CATEGORIZATION_RULES.items():
            score, matched = self._calculate_category_score(content, keywords)
            
            if score > best_score:
                best_category = category
                best_score = score
                best_keywords = matched
        
        # If no specific category matched well, use default
        if best_score == 0.0:
            best_keywords = ['default']
        
        return best_category, best_score, best_keywords
    
    def _calculate_category_score(self, content: str, keywords: List[str]) -> Tuple[float, List[str]]:
        """Calculate how well the content matches a category's keywords"""
        matched_keywords = []
        total_matches = 0
        
        for keyword in keywords:
            if keyword.lower() in content:
                matched_keywords.append(keyword)
                # Weight longer keywords more heavily
                total_matches += len(keyword.split())
        
        if not matched_keywords:
            return 0.0, []
        
        # Calculate confidence score based on matches and keyword specificity
        base_score = len(matched_keywords) / len(keywords)
        specificity_bonus = total_matches / len(content.split()) * 10  # Boost for keyword density
        
        confidence = min(base_score + specificity_bonus, 1.0)
        
        return confidence, matched_keywords
    
    def consolidate_tickets(self, tickets: List[ZohoTicket]) -> List[ZohoTicket]:
        """Remove duplicates and merge similar tickets"""
        if not tickets:
            return []
        
        # Remove exact duplicates based on subject and contact
        seen = set()
        unique_tickets = []
        
        for ticket in tickets:
            ticket_hash = hash(ticket)
            if ticket_hash not in seen:
                seen.add(ticket_hash)
                unique_tickets.append(ticket)
            else:
                self.logger.debug(f"Removed duplicate ticket: {ticket.id}")
        
        # Sort by modification time (newest first)
        unique_tickets.sort(key=lambda t: t.modified_time, reverse=True)
        
        # Merge similar tickets (same subject, different contacts)
        consolidated = []
        processed_subjects = set()
        
        for ticket in unique_tickets:
            subject_key = ticket.subject.lower().strip()
            
            if subject_key not in processed_subjects:
                processed_subjects.add(subject_key)
                consolidated.append(ticket)
            else:
                self.logger.debug(f"Merged similar ticket: {ticket.id}")
        
        self.logger.info(f"Consolidated {len(tickets)} tickets to {len(consolidated)} unique tickets")
        return consolidated