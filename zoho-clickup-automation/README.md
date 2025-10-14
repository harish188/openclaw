# Zoho to ClickUp Automation Agent

An automation agent that fetches tickets from Zoho Desk, categorizes them by issue type, and creates corresponding tasks in ClickUp lists based on team responsibility.

## Features

- Fetches recent tickets from Zoho Desk API
- Consolidates and deduplicates tickets
- Categorizes tickets into predefined issue types
- Maps categories to responsible teams
- Creates tasks in appropriate ClickUp lists
- Comprehensive logging and error handling
- Scheduled execution (hourly) or manual trigger

## Categories & Team Mapping

### Product/Tech Team
- Learning Portal Issues
- Feature Flags / Roles Adding
- Content Access
- Portal Access

### Curriculum Team
- Content Bundle
- Quiz Issues
- Units Unlock

### Instructor Team
- Instructor Categories Adding
- Grooming Check Issues

## Quick Start

1. **Setup virtual environment:**
```bash
cd zoho-clickup-automation
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

2. **Validate setup:**
```bash
python validate_setup.py
```

3. **Run tests with dummy data:**
```bash
python test_automation.py
```

4. **Configure real API keys in `.env`:**
```env
ZOHO_CLIENT_ID=your_actual_zoho_client_id
ZOHO_CLIENT_SECRET=your_actual_zoho_client_secret
ZOHO_REFRESH_TOKEN=your_actual_zoho_refresh_token
CLICKUP_API_TOKEN=your_actual_clickup_api_token
# ... etc
```

5. **Run the automation:**
```bash
# One-time execution
python main.py --mode manual

# Continuous execution (every hour)
python main.py --mode scheduled
```

## Testing Status

✅ **All tests passing** - System ready for API integration  
✅ **Dummy keys configured** - Safe to test without real APIs  
✅ **Comprehensive validation** - Setup verification included  

See `USAGE.md` for detailed instructions.