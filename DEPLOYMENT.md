# 🚀 Deployment Guide

Complete guide for deploying the Zoho to ClickUp Automation system to various platforms.

## 📋 Prerequisites

- GitHub account
- API credentials (Zoho Desk + ClickUp)
- Deployment platform account (Vercel, Heroku, etc.)

## 🐙 GitHub Setup

### 1. Create GitHub Repository

```bash
# Initialize git in your project root
git init

# Add all files
git add .

# Initial commit
git commit -m "Initial commit: Zoho to ClickUp automation system"

# Create repository on GitHub, then:
git remote add origin https://github.com/yourusername/zoho-clickup-automation.git
git branch -M main
git push -u origin main
```

### 2. Repository Structure

Your GitHub repo will have:
```
zoho-clickup-automation/
├── zoho-clickup-automation/     # Python backend
├── zoho-clickup-frontend/       # Next.js frontend
├── .github/                     # GitHub workflows
├── README.md                    # Main documentation
├── LICENSE                      # MIT license
└── DEPLOYMENT.md               # This file
```

### 3. Environment Variables

**Never commit sensitive data!** Use GitHub Secrets for:
- API keys
- Tokens
- Database URLs
- Other credentials

## 🖥️ Backend Deployment

### Option 1: Heroku

1. **Create Heroku app:**
```bash
# Install Heroku CLI
# Create app
heroku create your-automation-backend

# Set environment variables
heroku config:set ZOHO_CLIENT_ID=your_client_id
heroku config:set ZOHO_CLIENT_SECRET=your_client_secret
heroku config:set ZOHO_REFRESH_TOKEN=your_refresh_token
heroku config:set ZOHO_ORG_ID=your_org_id
heroku config:set CLICKUP_API_TOKEN=your_clickup_token
heroku config:set CLICKUP_PRODUCT_LIST_ID=your_product_list_id
heroku config:set CLICKUP_CURRICULUM_LIST_ID=your_curriculum_list_id
heroku config:set CLICKUP_INSTRUCTOR_LIST_ID=your_instructor_list_id
```

2. **Create Procfile:**
```bash
echo "web: python zoho-clickup-automation/main.py --mode scheduled" > Procfile
```

3. **Deploy:**
```bash
git add Procfile
git commit -m "Add Procfile for Heroku"
git push heroku main
```

### Option 2: Railway

1. **Install Railway CLI:**
```bash
npm install -g @railway/cli
railway login
```

2. **Deploy:**
```bash
railway init
railway up
```

3. **Set environment variables in Railway dashboard**

### Option 3: DigitalOcean App Platform

1. **Connect GitHub repository**
2. **Configure build settings:**
   - Build command: `pip install -r zoho-clickup-automation/requirements.txt`
   - Run command: `python zoho-clickup-automation/main.py --mode scheduled`
3. **Set environment variables**
4. **Deploy**

## 🌐 Frontend Deployment

### Option 1: Vercel (Recommended)

1. **Connect GitHub to Vercel:**
   - Go to [vercel.com](https://vercel.com)
   - Click "New Project"
   - Import your GitHub repository
   - Select `zoho-clickup-frontend` as root directory

2. **Configure build settings:**
   - Framework Preset: Next.js
   - Root Directory: `zoho-clickup-frontend`
   - Build Command: `npm run build`
   - Output Directory: `.next`

3. **Set environment variables:**
   ```
   AUTOMATION_API_URL=https://your-backend.herokuapp.com
   NEXT_PUBLIC_APP_NAME=Zoho to ClickUp Automation
   NEXT_PUBLIC_APP_VERSION=1.0.0
   ```

4. **Deploy automatically on git push**

### Option 2: Netlify

1. **Connect GitHub repository**
2. **Configure build settings:**
   - Base directory: `zoho-clickup-frontend`
   - Build command: `npm run build`
   - Publish directory: `zoho-clickup-frontend/.next`
3. **Set environment variables**
4. **Deploy**

### Option 3: AWS Amplify

1. **Connect GitHub repository**
2. **Configure build settings:**
   ```yaml
   version: 1
   frontend:
     phases:
       preBuild:
         commands:
           - cd zoho-clickup-frontend
           - npm ci
       build:
         commands:
           - npm run build
     artifacts:
       baseDirectory: zoho-clickup-frontend/.next
       files:
         - '**/*'
   ```
3. **Set environment variables**
4. **Deploy**

## 🔧 Configuration

### Backend Environment Variables

```env
# Zoho Desk API
ZOHO_CLIENT_ID=your_zoho_client_id
ZOHO_CLIENT_SECRET=your_zoho_client_secret
ZOHO_REFRESH_TOKEN=your_zoho_refresh_token
ZOHO_ORG_ID=your_zoho_org_id

# ClickUp API
CLICKUP_API_TOKEN=your_clickup_api_token
CLICKUP_PRODUCT_LIST_ID=your_product_list_id
CLICKUP_CURRICULUM_LIST_ID=your_curriculum_list_id
CLICKUP_INSTRUCTOR_LIST_ID=your_instructor_list_id

# Optional
LOG_LEVEL=INFO
SCHEDULE_INTERVAL=60
```

### Frontend Environment Variables

```env
AUTOMATION_API_URL=https://your-backend-url.com
NEXT_PUBLIC_APP_NAME=Zoho to ClickUp Automation
NEXT_PUBLIC_APP_VERSION=1.0.0
```

## 🔗 Connecting Frontend to Backend

### CORS Configuration

Add CORS headers to your Python backend:

```python
# In your main.py or app.py
from flask import Flask
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=[
    'https://your-frontend.vercel.app',
    'http://localhost:3000'  # For development
])
```

### API Proxy (Alternative)

Use Next.js API routes to proxy requests:

```typescript
// zoho-clickup-frontend/app/api/automation/route.ts
export async function GET() {
  const response = await fetch(`${process.env.AUTOMATION_API_URL}/status`)
  const data = await response.json()
  return NextResponse.json(data)
}
```

## 🔄 CI/CD Pipeline

### GitHub Actions

The included workflow (`.github/workflows/test.yml`) automatically:
- Tests backend on Python 3.9
- Tests frontend build and linting
- Runs on push to main/develop branches

### Auto-deployment

1. **Vercel**: Automatically deploys on git push
2. **Heroku**: Set up automatic deploys in dashboard
3. **Railway**: Deploys on git push
4. **Netlify**: Deploys on git push

## 📊 Monitoring

### Backend Monitoring

1. **Heroku**: Use Heroku logs
   ```bash
   heroku logs --tail
   ```

2. **Railway**: Check logs in dashboard

3. **Custom monitoring**: Add services like:
   - Sentry for error tracking
   - DataDog for performance monitoring
   - Uptime Robot for availability

### Frontend Monitoring

1. **Vercel Analytics**: Built-in analytics
2. **Google Analytics**: Add tracking code
3. **Sentry**: Error tracking for React

## 🛡️ Security

### Environment Variables

- Use platform-specific secret management
- Never commit `.env` files
- Rotate API keys regularly
- Use least-privilege access

### HTTPS

- All platforms provide HTTPS by default
- Ensure API endpoints use HTTPS
- Configure CORS properly

## 🚨 Troubleshooting

### Common Issues

1. **Build failures:**
   - Check Python/Node.js versions
   - Verify dependencies in requirements.txt/package.json
   - Check build logs

2. **API connection issues:**
   - Verify CORS configuration
   - Check environment variables
   - Test API endpoints manually

3. **Authentication errors:**
   - Verify API credentials
   - Check token expiration
   - Test with API documentation

### Debug Steps

1. **Check logs:**
   ```bash
   # Heroku
   heroku logs --tail

   # Vercel
   vercel logs
   ```

2. **Test locally:**
   ```bash
   # Backend
   python test_automation.py

   # Frontend
   npm run dev
   ```

3. **Verify environment variables:**
   - Check platform dashboards
   - Ensure all required variables are set
   - Test with dummy values first

## 📈 Scaling

### Backend Scaling

1. **Heroku**: Upgrade dyno types
2. **Railway**: Increase resource limits
3. **DigitalOcean**: Scale app instances

### Frontend Scaling

- Vercel/Netlify handle scaling automatically
- Use CDN for static assets
- Optimize images and bundles

## 💰 Cost Optimization

### Free Tiers

- **Vercel**: Free for personal projects
- **Netlify**: Free tier available
- **Heroku**: Free tier discontinued, use alternatives
- **Railway**: Free tier with limits

### Cost-effective Options

1. **Railway**: Good free tier
2. **DigitalOcean**: Predictable pricing
3. **AWS/GCP**: Pay-as-you-go

## 📞 Support

If you encounter issues:

1. Check this deployment guide
2. Review platform-specific documentation
3. Check GitHub Issues
4. Create new issue with deployment details

## ✅ Deployment Checklist

### Pre-deployment

- [ ] Code tested locally
- [ ] Environment variables configured
- [ ] API credentials obtained
- [ ] Platform accounts created

### Backend Deployment

- [ ] Platform configured (Heroku/Railway/DO)
- [ ] Environment variables set
- [ ] Build successful
- [ ] Health check passing
- [ ] Logs accessible

### Frontend Deployment

- [ ] Platform configured (Vercel/Netlify)
- [ ] Build settings correct
- [ ] Environment variables set
- [ ] Custom domain configured (optional)
- [ ] HTTPS enabled

### Post-deployment

- [ ] Frontend connects to backend
- [ ] Authentication working
- [ ] Test automation run
- [ ] Monitoring configured
- [ ] Documentation updated

---

🎉 **Congratulations!** Your Zoho to ClickUp automation system is now deployed and ready to use!