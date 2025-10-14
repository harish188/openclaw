import os
from dotenv import load_dotenv
from typing import Dict, List
from enum import Enum

load_dotenv()

class TicketCategory(Enum):
    LEARNING_PORTAL = "Learning Portal Issues"
    FEATURE_FLAGS = "Feature Flags / Roles Adding"
    CONTENT_ACCESS = "Content Access"
    PORTAL_ACCESS = "Portal Access"
    CONTENT_BUNDLE = "Content Bundle"
    QUIZ_ISSUES = "Quiz Issues"
    INSTRUCTOR_CATEGORIES = "Instructor Categories Adding"
    UNITS_UNLOCK = "Units Unlock"
    GROOMING_CHECK = "Grooming Check Issues"

class Team(Enum):
    PRODUCT_TECH = "Product/Tech"
    CURRICULUM = "Curriculum"
    INSTRUCTOR = "Instructor"

# Category to Team mapping
CATEGORY_TEAM_MAPPING = {
    TicketCategory.LEARNING_PORTAL: Team.PRODUCT_TECH,
    TicketCategory.FEATURE_FLAGS: Team.PRODUCT_TECH,
    TicketCategory.CONTENT_ACCESS: Team.PRODUCT_TECH,
    TicketCategory.PORTAL_ACCESS: Team.PRODUCT_TECH,
    TicketCategory.CONTENT_BUNDLE: Team.CURRICULUM,
    TicketCategory.QUIZ_ISSUES: Team.CURRICULUM,
    TicketCategory.UNITS_UNLOCK: Team.CURRICULUM,
    TicketCategory.INSTRUCTOR_CATEGORIES: Team.INSTRUCTOR,
    TicketCategory.GROOMING_CHECK: Team.INSTRUCTOR,
}

# Team to ClickUp List ID mapping
TEAM_CLICKUP_MAPPING = {
    Team.PRODUCT_TECH: os.getenv('CLICKUP_PRODUCT_LIST_ID'),
    Team.CURRICULUM: os.getenv('CLICKUP_CURRICULUM_LIST_ID'),
    Team.INSTRUCTOR: os.getenv('CLICKUP_INSTRUCTOR_LIST_ID'),
}

# Zoho Configuration
ZOHO_CONFIG = {
    'client_id': os.getenv('ZOHO_CLIENT_ID'),
    'client_secret': os.getenv('ZOHO_CLIENT_SECRET'),
    'refresh_token': os.getenv('ZOHO_REFRESH_TOKEN'),
    'org_id': os.getenv('ZOHO_ORG_ID'),
    'base_url': 'https://desk.zoho.com/api/v1'
}

# ClickUp Configuration
CLICKUP_CONFIG = {
    'api_token': os.getenv('CLICKUP_API_TOKEN'),
    'base_url': 'https://api.clickup.com/api/v2'
}

# Categorization keywords
CATEGORIZATION_RULES = {
    TicketCategory.QUIZ_ISSUES: ['quiz', 'assessment', 'score', 'test', 'exam'],
    TicketCategory.PORTAL_ACCESS: ['portal login', 'site access', 'cannot open', 'login issue', 'access denied'],
    TicketCategory.CONTENT_BUNDLE: ['bundle', 'curriculum', 'content set', 'course content'],
    TicketCategory.FEATURE_FLAGS: ['role', 'flag', 'permission', 'access level', 'user role'],
    TicketCategory.UNITS_UNLOCK: ['unlock', 'unit not available', 'locked unit', 'unit access'],
    TicketCategory.INSTRUCTOR_CATEGORIES: ['instructor', 'mentor', 'teacher', 'faculty'],
    TicketCategory.GROOMING_CHECK: ['feedback grooming', 'review check', 'grooming', 'feedback review'],
    TicketCategory.CONTENT_ACCESS: ['content access', 'material access', 'resource access']
}

# Logging
LOG_LEVEL = os.getenv('LOG_LEVEL', 'INFO')
LOG_DIR = 'logs'