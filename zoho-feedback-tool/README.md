# Zoho Feedback Processing Tool

A comprehensive tool for processing feedback data from Zoho Creator and automatically creating actionable tasks in project management systems.

## Features

- **Multi-Source Data Collection**: Collects feedback from students, instructors, and other sources
- **Intelligent Consolidation**: Groups similar issues and identifies patterns
- **Automated Task Creation**: Creates tasks in ClickUp, Jira, or local storage
- **Smart Notifications**: Sends alerts for high-priority issues via email and Slack
- **Configurable Processing**: Flexible configuration for different team structures

## Workflow

The tool follows this processing workflow:

1. **Data Collection**: Fetches feedback from multiple Zoho Creator forms
2. **Data Processing**: Consolidates similar issues and calculates priorities
3. **Task Creation**: Creates tasks in your project management system
4. **Notifications**: Sends alerts for high-priority issues

## Installation

1. Clone or download the tool:
```bash
git clone <repository-url>
cd zoho-feedback-tool
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Configure environment variables:
```bash
cp .env.example .env
# Edit .env with your configuration
```

## Configuration

### Required Settings

#### Zoho Configuration
- `ZOHO_CLIENT_ID`: Your Zoho OAuth client ID
- `ZOHO_CLIENT_SECRET`: Your Zoho OAuth client secret  
- `ZOHO_REFRESH_TOKEN`: Your Zoho OAuth refresh token
- `ZOHO_APP_NAME`: Name of your Zoho Creator application

#### Task Management
Choose one of:
- **ClickUp**: Set `TASK_SYSTEM=clickup` and provide `CLICKUP_TOKEN`, `CLICKUP_LIST_ID`
- **Jira**: Set `TASK_SYSTEM=jira` and provide Jira credentials
- **Local**: Set `TASK_SYSTEM=local` for file-based storage

#### Notifications
- `NOTIFICATION_METHOD`: Choose 'email', 'slack', or 'both'
- `NOTIFICATION_RECIPIENTS`: Comma-separated list of email addresses
- Email settings: `EMAIL_USERNAME`, `EMAIL_PASSWORD`, `SMTP_SERVER`
- Slack settings: `SLACK_WEBHOOK_URL`

### Optional Settings

#### Team Assignments
Configure team member IDs for automatic task assignment:
- `TECH_TEAM_IDS`: Technical issues (bugs, connectivity)
- `CONTENT_TEAM_IDS`: Content and curriculum issues
- `SUPPORT_TEAM_IDS`: Support and training needs
- `EDUCATION_TEAM_IDS`: Educational and engagement issues
- `OPERATIONS_TEAM_IDS`: Scheduling and operational issues

#### Processing Options
- `CONSOLIDATION_THRESHOLD`: Minimum reports to create consolidated issue (default: 2)
- `PROCESSING_SCHEDULE`: 'manual', 'hourly', or 'daily'

## Usage

### Manual Processing

Run the tool manually:
```bash
python main.py
```

### Automated Processing

Set up a cron job for automated processing:
```bash
# Run every hour
0 * * * * cd /path/to/zoho-feedback-tool && python main.py

# Run daily at 9 AM
0 9 * * * cd /path/to/zoho-feedback-tool && python main.py
```

### API Integration

You can also integrate the tool into your existing systems:

```python
from main import FeedbackProcessor
import asyncio

async def process_feedback():
    processor = FeedbackProcessor()
    result = await processor.process_all_feedback()
    return result

# Run processing
result = asyncio.run(process_feedback())
print(f"Processed {result.total_records} records")
```

## Issue Classification

The tool automatically classifies issues into categories:

- **Audio Issues**: Microphone, speaker, sound problems
- **Video Issues**: Camera, screen sharing, visual problems  
- **Connectivity Issues**: Network, lag, disconnection problems
- **Platform Bugs**: System errors, crashes, malfunctions
- **Content Issues**: Curriculum, material, presentation problems
- **Scheduling Issues**: Timing, calendar, appointment problems
- **Student Engagement**: Participation, attention, interaction issues
- **Instructor Support**: Training, guidance, assistance needs
- **Assessment Issues**: Grading, testing, evaluation problems
- **Accessibility Issues**: Accommodation and accessibility needs

## Priority Calculation

Issues are prioritized based on:
- **Frequency**: Number of reports
- **Explicit Priority**: User-assigned priority levels
- **Recency**: Recent reports get higher weight
- **Affected Users**: Number of people impacted

Priority levels:
- **Critical**: Immediate attention required (1 day)
- **High**: Important issues (3 days)
- **Medium**: Standard issues (1 week)
- **Low**: Minor issues (2 weeks)

## Output

The tool generates:
- **Tasks**: Created in your project management system
- **Notifications**: Email/Slack alerts for high-priority issues
- **Reports**: JSON files with processing results
- **Logs**: Detailed processing logs

## Troubleshooting

### Common Issues

1. **Zoho Authentication Errors**
   - Verify your OAuth credentials
   - Check if refresh token is valid
   - Ensure proper API permissions

2. **Task Creation Failures**
   - Verify project management system credentials
   - Check API rate limits
   - Validate team member IDs

3. **Notification Issues**
   - Test email/Slack credentials separately
   - Check firewall/network restrictions
   - Verify recipient addresses

### Logs

Check logs for detailed error information:
```bash
tail -f processing.log
```

## Support

For issues and questions:
1. Check the logs for error details
2. Verify your configuration settings
3. Test individual components (Zoho API, task creation, notifications)
4. Review the troubleshooting section

## License

This tool is provided as-is for internal use. Modify as needed for your organization.