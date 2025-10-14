"""
Notification Service
Sends notifications about high-priority issues and processing results
"""

import aiohttp
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from typing import Dict, List, Any
from datetime import datetime
import logging

from utils.config import Config

logger = logging.getLogger(__name__)

class NotificationService:
    """Handles notifications via email, Slack, etc."""
    
    def __init__(self):
        self.config = Config()
    
    async def send_summary_notification(self, high_priority_issues: List[Dict[str, Any]]) -> bool:
        """Send summary notification for high-priority issues"""
        try:
            if self.config.notification_method == 'email':
                return await self._send_email_notification(high_priority_issues)
            elif self.config.notification_method == 'slack':
                return await self._send_slack_notification(high_priority_issues)
            elif self.config.notification_method == 'both':
                email_sent = await self._send_email_notification(high_priority_issues)
                slack_sent = await self._send_slack_notification(high_priority_issues)
                return email_sent or slack_sent
            else:
                logger.warning("No notification method configured")
                return False
                
        except Exception as e:
            logger.error(f"Failed to send notifications: {str(e)}")
            return False
    
    async def _send_email_notification(self, issues: List[Dict[str, Any]]) -> bool:
        """Send email notification"""
        try:
            # Create email content
            subject = f"🚨 {len(issues)} High-Priority Issues Detected - {datetime.now().strftime('%Y-%m-%d')}"
            
            html_content = self._generate_email_html(issues)
            text_content = self._generate_email_text(issues)
            
            # Create message
            msg = MIMEMultipart('alternative')
            msg['Subject'] = subject
            msg['From'] = self.config.email_from
            msg['To'] = ', '.join(self.config.notification_recipients)
            
            # Add text and HTML parts
            text_part = MIMEText(text_content, 'plain')
            html_part = MIMEText(html_content, 'html')
            
            msg.attach(text_part)
            msg.attach(html_part)
            
            # Send email
            with smtplib.SMTP(self.config.smtp_server, self.config.smtp_port) as server:
                server.starttls()
                server.login(self.config.email_username, self.config.email_password)
                server.send_message(msg)
            
            logger.info(f"Email notification sent to {len(self.config.notification_recipients)} recipients")
            return True
            
        except Exception as e:
            logger.error(f"Failed to send email notification: {str(e)}")
            return False
    
    async def _send_slack_notification(self, issues: List[Dict[str, Any]]) -> bool:
        """Send Slack notification"""
        try:
            webhook_url = self.config.slack_webhook_url
            
            if not webhook_url:
                logger.warning("Slack webhook URL not configured")
                return False
            
            # Create Slack message
            message = self._generate_slack_message(issues)
            
            async with aiohttp.ClientSession() as session:
                async with session.post(webhook_url, json=message) as response:
                    if response.status == 200:
                        logger.info("Slack notification sent successfully")
                        return True
                    else:
                        error_text = await response.text()
                        logger.error(f"Slack notification failed: {response.status} - {error_text}")
                        return False
                        
        except Exception as e:
            logger.error(f"Failed to send Slack notification: {str(e)}")
            return False
    
    def _generate_email_html(self, issues: List[Dict[str, Any]]) -> str:
        """Generate HTML email content"""
        
        html = f"""
        <!DOCTYPE html>
        <html>
        <head>
            <style>
                body {{ font-family: Arial, sans-serif; margin: 20px; }}
                .header {{ background-color: #ff4444; color: white; padding: 15px; border-radius: 5px; }}
                .issue {{ border: 1px solid #ddd; margin: 10px 0; padding: 15px; border-radius: 5px; }}
                .critical {{ border-left: 5px solid #ff0000; }}
                .high {{ border-left: 5px solid #ff8800; }}
                .medium {{ border-left: 5px solid #ffaa00; }}
                .low {{ border-left: 5px solid #00aa00; }}
                .stats {{ background-color: #f5f5f5; padding: 10px; border-radius: 5px; margin: 10px 0; }}
                .footer {{ margin-top: 20px; font-size: 12px; color: #666; }}
            </style>
        </head>
        <body>
            <div class="header">
                <h2>🚨 High-Priority Issues Alert</h2>
                <p>Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}</p>
            </div>
            
            <div class="stats">
                <h3>Summary</h3>
                <ul>
                    <li><strong>Total High-Priority Issues:</strong> {len(issues)}</li>
                    <li><strong>Critical Issues:</strong> {len([i for i in issues if i['priority'] == 'critical'])}</li>
                    <li><strong>High Priority Issues:</strong> {len([i for i in issues if i['priority'] == 'high'])}</li>
                    <li><strong>Total Reports:</strong> {sum(i['frequency'] for i in issues)}</li>
                    <li><strong>Affected People:</strong> {sum(i['affected_count'] for i in issues)}</li>
                </ul>
            </div>
        """
        
        for issue in issues:
            html += f"""
            <div class="issue {issue['priority']}">
                <h3>{issue['title']}</h3>
                <p><strong>Priority:</strong> {issue['priority'].upper()}</p>
                <p><strong>Frequency:</strong> {issue['frequency']} reports</p>
                <p><strong>Affected People:</strong> {issue['affected_count']}</p>
                <p><strong>Issue Type:</strong> {issue['issue_type'].replace('_', ' ').title()}</p>
                
                <div style="margin-top: 10px;">
                    <strong>Description:</strong>
                    <div style="background-color: #f9f9f9; padding: 10px; margin-top: 5px; border-radius: 3px;">
                        {issue['description'].replace('**', '<strong>').replace('**', '</strong>').replace('\\n', '<br>')}
                    </div>
                </div>
            </div>
            """
        
        html += """
            <div class="footer">
                <p>This is an automated notification from the Zoho Feedback Processing System.</p>
                <p>Please review and take appropriate action on the high-priority issues listed above.</p>
            </div>
        </body>
        </html>
        """
        
        return html
    
    def _generate_email_text(self, issues: List[Dict[str, Any]]) -> str:
        """Generate plain text email content"""
        
        text = f"""
HIGH-PRIORITY ISSUES ALERT
Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}

SUMMARY:
- Total High-Priority Issues: {len(issues)}
- Critical Issues: {len([i for i in issues if i['priority'] == 'critical'])}
- High Priority Issues: {len([i for i in issues if i['priority'] == 'high'])}
- Total Reports: {sum(i['frequency'] for i in issues)}
- Affected People: {sum(i['affected_count'] for i in issues)}

ISSUES:
"""
        
        for i, issue in enumerate(issues, 1):
            text += f"""
{i}. {issue['title']}
   Priority: {issue['priority'].upper()}
   Frequency: {issue['frequency']} reports
   Affected People: {issue['affected_count']}
   Issue Type: {issue['issue_type'].replace('_', ' ').title()}
   
   Description:
   {issue['description']}
   
   {'='*50}
"""
        
        text += """
This is an automated notification from the Zoho Feedback Processing System.
Please review and take appropriate action on the high-priority issues listed above.
"""
        
        return text
    
    def _generate_slack_message(self, issues: List[Dict[str, Any]]) -> Dict[str, Any]:
        """Generate Slack message"""
        
        critical_count = len([i for i in issues if i['priority'] == 'critical'])
        high_count = len([i for i in issues if i['priority'] == 'high'])
        
        # Main message
        text = f"🚨 *{len(issues)} High-Priority Issues Detected*"
        
        # Create blocks for rich formatting
        blocks = [
            {
                "type": "header",
                "text": {
                    "type": "plain_text",
                    "text": "🚨 High-Priority Issues Alert"
                }
            },
            {
                "type": "section",
                "fields": [
                    {
                        "type": "mrkdwn",
                        "text": f"*Total Issues:* {len(issues)}"
                    },
                    {
                        "type": "mrkdwn", 
                        "text": f"*Critical:* {critical_count}"
                    },
                    {
                        "type": "mrkdwn",
                        "text": f"*High Priority:* {high_count}"
                    },
                    {
                        "type": "mrkdwn",
                        "text": f"*Total Reports:* {sum(i['frequency'] for i in issues)}"
                    }
                ]
            },
            {
                "type": "divider"
            }
        ]
        
        # Add top 3 issues
        for issue in issues[:3]:
            priority_emoji = {
                'critical': '🔴',
                'high': '🟠',
                'medium': '🟡',
                'low': '🟢'
            }
            
            blocks.append({
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"{priority_emoji.get(issue['priority'], '⚪')} *{issue['title']}*\\n"
                           f"Frequency: {issue['frequency']} reports | "
                           f"Affected: {issue['affected_count']} people\\n"
                           f"Type: {issue['issue_type'].replace('_', ' ').title()}"
                }
            })
        
        if len(issues) > 3:
            blocks.append({
                "type": "section",
                "text": {
                    "type": "mrkdwn",
                    "text": f"_...and {len(issues) - 3} more issues_"
                }
            })
        
        blocks.append({
            "type": "context",
            "elements": [
                {
                    "type": "mrkdwn",
                    "text": f"Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')} | Zoho Feedback Processing System"
                }
            ]
        })
        
        return {
            "text": text,
            "blocks": blocks
        }