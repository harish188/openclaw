# Deployment Guide - Vercel

## Quick Deploy to Vercel

### Option 1: One-Click Deploy

[![Deploy with Vercel](https://vercel.com/button)](https://vercel.com/new/clone?repository-url=https://github.com/yourusername/zoho-clickup-frontend)

### Option 2: Manual Deploy

1. **Install Vercel CLI:**
```bash
npm i -g vercel
```

2. **Login to Vercel:**
```bash
vercel login
```

3. **Deploy from project directory:**
```bash
cd zoho-clickup-frontend
vercel --prod
```

4. **Set environment variables in Vercel dashboard:**
   - `AUTOMATION_API_URL` - Your Python backend URL
   - `NEXT_PUBLIC_APP_NAME` - App name
   - `NEXT_PUBLIC_APP_VERSION` - Version number

### Option 3: GitHub Integration

1. **Push to GitHub:**
```bash
git init
git add .
git commit -m "Initial commit"
git remote add origin https://github.com/yourusername/zoho-clickup-frontend.git
git push -u origin main
```

2. **Connect to Vercel:**
   - Go to [vercel.com](https://vercel.com)
   - Click "New Project"
   - Import your GitHub repository
   - Configure environment variables
   - Deploy

## Environment Variables

Set these in your Vercel project settings:

```
AUTOMATION_API_URL=https://your-python-backend.herokuapp.com
NEXT_PUBLIC_APP_NAME=Zoho to ClickUp Automation
NEXT_PUBLIC_APP_VERSION=1.0.0
```

## Custom Domain

1. Go to your Vercel project dashboard
2. Click "Domains" tab
3. Add your custom domain
4. Follow DNS configuration instructions

## Connecting to Python Backend

Your Python automation service needs to be deployed and accessible via HTTPS. Options:

### Heroku
```bash
# In your Python project
echo "web: python main.py --mode scheduled" > Procfile
git add .
git commit -m "Add Procfile"
heroku create your-app-name
git push heroku main
```

### Railway
```bash
railway login
railway init
railway up
```

### DigitalOcean App Platform
1. Connect GitHub repository
2. Configure build settings
3. Deploy

## CORS Configuration

Make sure your Python backend allows requests from your Vercel domain:

```python
# In your Python backend
from flask_cors import CORS

app = Flask(__name__)
CORS(app, origins=['https://your-vercel-app.vercel.app'])
```

## Production Checklist

- [ ] Environment variables configured
- [ ] Python backend deployed and accessible
- [ ] CORS configured for your domain
- [ ] Custom domain configured (optional)
- [ ] SSL certificate active
- [ ] Error monitoring setup (optional)

## Monitoring

Consider adding monitoring services:
- **Vercel Analytics** - Built-in analytics
- **Sentry** - Error tracking
- **LogRocket** - Session replay
- **Hotjar** - User behavior analytics

## Performance

The app is optimized for performance:
- Static generation where possible
- Image optimization
- Code splitting
- Minimal bundle size

## Support

If you encounter issues:
1. Check Vercel deployment logs
2. Verify environment variables
3. Test API endpoints manually
4. Check CORS configuration