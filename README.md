# Zoho to ClickUp Automation System

A comprehensive automation system that fetches tickets from Zoho Desk, intelligently categorizes them, and creates corresponding tasks in ClickUp based on team responsibility.

## 🚀 Features

- **Intelligent Categorization**: 9 categories mapped to 3 teams using keyword matching
- **Automated Processing**: Runs every hour or on-demand
- **Duplicate Detection**: Consolidates similar tickets
- **Web Dashboard**: Modern React frontend for monitoring and control
- **Comprehensive Logging**: Detailed logs and summaries
- **Error Handling**: Retry logic and robust error management

## 📁 Project Structure

```
├── zoho-clickup-automation/     # Python backend automation
│   ├── main.py                  # Entry point
│   ├── automation_agent.py     # Main orchestration
│   ├── zoho_client.py          # Zoho Desk API client
│   ├── clickup_client.py       # ClickUp API client
│   ├── categorizer.py          # Ticket categorization
│   ├── test_automation.py      # Comprehensive tests
│   └── requirements.txt        # Python dependencies
│
└── zoho-clickup-frontend/       # Next.js dashboard
    ├── app/                     # Next.js app directory
    ├── components/              # React components
    ├── api/                     # API routes
    └── package.json            # Node.js dependencies
```

## 🎯 Team & Category Mapping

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

## 🛠️ Quick Start

### Backend Setup

1. **Clone and setup:**
```bash
git clone https://github.com/yourusername/zoho-clickup-automation.git
cd zoho-clickup-automation/zoho-clickup-automation
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

2. **Configure environment:**
```bash
cp .env.example .env
# Edit .env with your API credentials
```

3. **Test the system:**
```bash
python validate_setup.py
python test_automation.py
```

4. **Run automation:**
```bash
# One-time run
python main.py --mode manual

# Scheduled run (every hour)
python main.py --mode scheduled
```

### Frontend Setup

1. **Setup dashboard:**
```bash
cd zoho-clickup-frontend
npm install
npm run dev  # Runs on http://localhost:3000
```

2. **Deploy to Vercel:**
```bash
npm i -g vercel
vercel --prod
```

## 🔧 Configuration

### Required Environment Variables

```env
# Zoho Desk API
ZOHO_CLIENT_ID=your_zoho_client_id
ZOHO_CLIENT_SECRET=your_zoho_client_secret
ZOHO_REFRESH_TOKEN=your_zoho_refresh_token
ZOHO_ORG_ID=your_zoho_org_id

# ClickUp API
CLICKUP_API_TOKEN=your_clickup_api_token
CLICKUP_PRODUCT_LIST_ID=product_team_list_id
CLICKUP_CURRICULUM_LIST_ID=curriculum_team_list_id
CLICKUP_INSTRUCTOR_LIST_ID=instructor_team_list_id
```

## 🧪 Testing

The system includes comprehensive testing with mock data:

```bash
# Validate setup
python validate_setup.py

# Run all tests
python test_automation.py

# Test specific components
python -m pytest tests/
```

**Test Results:**
- ✅ Configuration validation
- ✅ Ticket categorization (100% accuracy)
- ✅ Duplicate detection and consolidation
- ✅ Team mapping
- ✅ Full automation workflow

## 📊 Dashboard Features

- **Real-time Monitoring**: Live automation status and statistics
- **Run Controls**: Manual execution and scheduler management
- **Analytics**: Category breakdown and team assignments
- **Configuration**: Secure API key management
- **History**: Detailed logs of recent automation runs

## 🚀 Deployment

### Backend Deployment Options

1. **Heroku**
```bash
echo "web: python main.py --mode scheduled" > Procfile
heroku create your-app-name
git push heroku main
```

2. **Railway**
```bash
railway login
railway init
railway up
```

3. **DigitalOcean App Platform**
- Connect GitHub repository
- Configure build settings
- Deploy

### Frontend Deployment

**Vercel (Recommended):**
1. Connect GitHub repository to Vercel
2. Set environment variables
3. Deploy automatically on git push

**Other platforms:** Netlify, AWS Amplify, Railway

## 📈 Monitoring

- **Logs**: Daily log files in `logs/` directory
- **Summaries**: Execution summaries with statistics
- **Dashboard**: Web interface for real-time monitoring
- **Alerts**: Error notifications and status updates

## 🔄 Automation Workflow

1. **Fetch**: Get recent tickets from Zoho Desk
2. **Consolidate**: Remove duplicates and merge similar tickets
3. **Categorize**: Classify tickets using keyword matching
4. **Map**: Assign to appropriate team based on category
5. **Create**: Generate tasks in corresponding ClickUp lists
6. **Log**: Record results and generate summaries

## 🛡️ Security

- Environment variables for sensitive data
- API token rotation support
- Secure credential storage
- CORS configuration for frontend
- Input validation and sanitization

## 📚 Documentation

- `USAGE.md` - Detailed usage instructions
- `deploy.md` - Deployment guide
- `API.md` - API documentation
- Inline code documentation

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Run tests: `python test_automation.py`
5. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details

## 🆘 Support

- **Issues**: GitHub Issues for bug reports
- **Discussions**: GitHub Discussions for questions
- **Documentation**: Check the docs/ directory
- **Tests**: Run `python test_automation.py` for validation

## 🎉 Status

✅ **Production Ready**
- All tests passing
- Comprehensive error handling
- Full documentation
- Web dashboard included
- Deployment guides provided

---

**Built with ❤️ for automated ticket management**