#!/bin/bash

# Zoho to ClickUp Automation - GitHub Deployment Script
# This script helps you deploy your project to GitHub

set -e  # Exit on any error

echo "🚀 Zoho to ClickUp Automation - GitHub Deployment"
echo "=================================================="

# Check if git is installed
if ! command -v git &> /dev/null; then
    echo "❌ Git is not installed. Please install Git first."
    exit 1
fi

# Check if we're in the right directory
if [ ! -f "README.md" ] || [ ! -d "zoho-clickup-automation" ] || [ ! -d "zoho-clickup-frontend" ]; then
    echo "❌ Please run this script from the project root directory"
    echo "   Make sure you have both zoho-clickup-automation/ and zoho-clickup-frontend/ directories"
    exit 1
fi

# Get repository URL from user
echo ""
echo "📝 Please provide your GitHub repository details:"
read -p "GitHub username: " GITHUB_USERNAME
read -p "Repository name (e.g., zoho-clickup-automation): " REPO_NAME

if [ -z "$GITHUB_USERNAME" ] || [ -z "$REPO_NAME" ]; then
    echo "❌ Username and repository name are required"
    exit 1
fi

REPO_URL="https://github.com/$GITHUB_USERNAME/$REPO_NAME.git"

echo ""
echo "🔍 Repository URL: $REPO_URL"
echo ""

# Initialize git if not already initialized
if [ ! -d ".git" ]; then
    echo "📦 Initializing Git repository..."
    git init
    echo "✅ Git repository initialized"
else
    echo "✅ Git repository already exists"
fi

# Create .gitignore if it doesn't exist
if [ ! -f ".gitignore" ]; then
    echo "📝 Creating .gitignore..."
    cat > .gitignore << 'EOF'
# Environment variables
.env
.env.local
.env.production

# Python
__pycache__/
*.py[cod]
*$py.class
venv/
env/

# Node.js
node_modules/
.next/
npm-debug.log*

# Logs
logs/
*.log

# IDE
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db

# Temporary files
*.tmp
*.bak
EOF
    echo "✅ .gitignore created"
fi

# Add all files
echo "📦 Adding files to Git..."
git add .

# Check if there are changes to commit
if git diff --staged --quiet; then
    echo "ℹ️  No changes to commit"
else
    # Commit changes
    echo "💾 Committing changes..."
    git commit -m "Initial commit: Zoho to ClickUp automation system

- Complete Python backend with automation logic
- Modern Next.js frontend dashboard
- Comprehensive testing suite
- Documentation and deployment guides
- GitHub workflows and templates"
    echo "✅ Changes committed"
fi

# Add remote origin
echo "🔗 Adding remote origin..."
if git remote get-url origin &> /dev/null; then
    echo "ℹ️  Remote origin already exists"
    git remote set-url origin "$REPO_URL"
    echo "✅ Remote origin updated"
else
    git remote add origin "$REPO_URL"
    echo "✅ Remote origin added"
fi

# Set main branch
echo "🌿 Setting up main branch..."
git branch -M main

# Push to GitHub
echo "🚀 Pushing to GitHub..."
echo "   Note: You may be prompted for your GitHub credentials"
echo ""

if git push -u origin main; then
    echo ""
    echo "🎉 SUCCESS! Your project has been deployed to GitHub!"
    echo ""
    echo "📋 Next Steps:"
    echo "1. Visit your repository: https://github.com/$GITHUB_USERNAME/$REPO_NAME"
    echo "2. Set up GitHub Secrets for sensitive environment variables"
    echo "3. Deploy frontend to Vercel:"
    echo "   - Go to https://vercel.com"
    echo "   - Import your GitHub repository"
    echo "   - Select 'zoho-clickup-frontend' as root directory"
    echo "4. Deploy backend to Heroku/Railway/DigitalOcean"
    echo "5. Configure environment variables on your deployment platforms"
    echo ""
    echo "📚 Documentation:"
    echo "- README.md - Project overview"
    echo "- DEPLOYMENT.md - Detailed deployment guide"
    echo "- CONTRIBUTING.md - Contribution guidelines"
    echo ""
    echo "🔧 Testing:"
    echo "- Backend: cd zoho-clickup-automation && python test_automation.py"
    echo "- Frontend: cd zoho-clickup-frontend && npm run build"
    echo ""
    echo "Happy automating! 🤖✨"
else
    echo ""
    echo "❌ Failed to push to GitHub"
    echo ""
    echo "🔧 Troubleshooting:"
    echo "1. Make sure you've created the repository on GitHub first"
    echo "2. Check your GitHub credentials"
    echo "3. Verify the repository URL: $REPO_URL"
    echo "4. Try pushing manually: git push -u origin main"
    echo ""
    echo "💡 Create repository on GitHub:"
    echo "1. Go to https://github.com/new"
    echo "2. Repository name: $REPO_NAME"
    echo "3. Make it public or private"
    echo "4. Don't initialize with README (we already have one)"
    echo "5. Click 'Create repository'"
    echo "6. Run this script again"
fi