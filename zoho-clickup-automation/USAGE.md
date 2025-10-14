# Usage Guide - Zoho to ClickUp Automation

## Quick Start

### 1. Setup Virtual Environment
```bash
cd zoho-clickup-automation
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

### 2. Validate Setup
```bash
python validate_setup.py
```

### 3. Run Tests
```bash
python test_automation.py
```

### 4. Configure API Keys
Edit the `.env` file and replace dummy values with your real API credentials:

```env
# Zoho Desk API Configuration
ZOHO_CLIENT_ID=your_actual_zoho_client_id
ZOHO_CLIENT_SECRET=your_actual_zoho_client_secret
ZOHO_REFRESH_TOKEN=your_actual_zoho_refresh_token
ZOHO_ORG_ID=your_actual_zoho_org_id

# ClickUp API Configuration
CLICKUP_API_TOKEN=your_actual_clickup_api_token

# ClickUp List IDs for different teams
CLICKUP_PRODUCT_LIST_ID=your_actual_product_team_list_id
CLICKUP_CURRICULUM_LIST_ID=your_actual_curriculum_team_list_id
CLICKUP_INSTRUCTOR_LIST_ID=your_actual_instructor_team_list_id
```

## Running the Automation

### Manual Execution (One-time)
```bash
# Process tickets from last 24 hours
python main.py --mode manual

# Process tickets from last 48 hours
python main.py --mode manual --hours 48

# Validate configuration only
python main.py --validate-only
```

### Scheduled Execution (Continuous)
```bash
# Run every hour automatically
python main.py --mode scheduled
```

## Getting API Credentials

### Zoho Desk API Setup
1. Go to [Zoho Developer Console](https://api-console.zoho.com/)
2. Create a new application
3. Generate OAuth2 credentials
4. Get your Organization ID from Zoho Desk settings

### ClickUp API Setup
1. Go to ClickUp Settings → Apps
2. Generate a Personal API Token
3. Find your List IDs:
   - Go to your ClickUp workspace
   - Navigate to each team's list
   - Copy the List ID from the URL

## Monitoring and Logs

### Log Files
- Daily logs: `logs/automation_YYYYMMDD.log`
- Summary reports: `logs/summary_YYYYMMDD_HHMMSS.txt`

### Log Levels
Set `LOG_LEVEL` in `.env`:
- `DEBUG`: Detailed debugging information
- `INFO`: General information (default)
- `WARNING`: Warning messages only
- `ERROR`: Error messages only

## Troubleshooting

### Common Issues

1. **"externally-managed-environment" error**
   - Use virtual environment as shown above

2. **"Missing environment variables" error**
   - Check your `.env` file has all required values
   - Run `python validate_setup.py` to verify

3. **API authentication errors**
   - Verify your API credentials are correct
   - Check token expiration dates
   - Ensure proper permissions are set

4. **No tickets found**
   - Check the time range (--hours parameter)
   - Verify Zoho Desk has tickets in that timeframe
   - Check API permissions

### Testing Without Real APIs
The system includes comprehensive testing with mock data:
```bash
python test_automation.py
```

This validates all functionality without making real API calls.

## Customization

### Adding New Categories
1. Edit `config.py` → `TicketCategory` enum
2. Update `CATEGORIZATION_RULES` with keywords
3. Update `CATEGORY_TEAM_MAPPING` for team assignment

### Modifying Keywords
Edit `CATEGORIZATION_RULES` in `config.py`:
```python
CATEGORIZATION_RULES = {
    TicketCategory.QUIZ_ISSUES: ['quiz', 'assessment', 'test', 'exam'],
    # Add your custom keywords here
}
```

### Changing Team Assignments
Edit `CATEGORY_TEAM_MAPPING` in `config.py`:
```python
CATEGORY_TEAM_MAPPING = {
    TicketCategory.QUIZ_ISSUES: Team.CURRICULUM,
    # Modify team assignments here
}
```

## Production Deployment

### Cron Job Setup
```bash
# Edit crontab
crontab -e

# Add entry to run every hour
0 * * * * cd /path/to/zoho-clickup-automation && source venv/bin/activate && python main.py --mode manual >> /var/log/zoho-automation.log 2>&1
```

### Docker Deployment
```dockerfile
FROM python:3.9-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install -r requirements.txt
COPY . .
CMD ["python", "main.py", "--mode", "scheduled"]
```

### Environment Variables for Production
Set these in your production environment:
- All API credentials
- `LOG_LEVEL=INFO`
- Consider using secrets management for sensitive values