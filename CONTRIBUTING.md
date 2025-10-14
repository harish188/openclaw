# Contributing to Zoho to ClickUp Automation

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## 🚀 Getting Started

### Prerequisites

- Python 3.7+ for backend
- Node.js 18+ for frontend
- Git for version control

### Setup Development Environment

1. **Fork and clone the repository:**
```bash
git clone https://github.com/yourusername/zoho-clickup-automation.git
cd zoho-clickup-automation
```

2. **Backend setup:**
```bash
cd zoho-clickup-automation
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

3. **Frontend setup:**
```bash
cd zoho-clickup-frontend
npm install
```

4. **Run tests:**
```bash
# Backend tests
cd zoho-clickup-automation
python test_automation.py

# Frontend tests
cd zoho-clickup-frontend
npm run build
npm run lint
```

## 📝 Development Guidelines

### Code Style

**Python (Backend):**
- Follow PEP 8 style guide
- Use type hints where appropriate
- Add docstrings for functions and classes
- Maximum line length: 100 characters

**TypeScript/React (Frontend):**
- Use TypeScript for type safety
- Follow React best practices
- Use functional components with hooks
- Use Tailwind CSS for styling

### Commit Messages

Use conventional commit format:
```
type(scope): description

[optional body]

[optional footer]
```

Types:
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Test changes
- `chore`: Build/config changes

Examples:
```
feat(backend): add retry logic for API calls
fix(frontend): resolve dashboard loading issue
docs: update deployment instructions
```

### Branch Naming

- `feature/description` - New features
- `fix/description` - Bug fixes
- `docs/description` - Documentation updates
- `refactor/description` - Code refactoring

## 🧪 Testing

### Backend Testing

```bash
cd zoho-clickup-automation

# Validate setup
python validate_setup.py

# Run all tests
python test_automation.py

# Test specific components
python -c "from test_automation import test_categorization; test_categorization()"
```

### Frontend Testing

```bash
cd zoho-clickup-frontend

# Build test
npm run build

# Lint test
npm run lint

# Type check
npx tsc --noEmit
```

### Test Requirements

- All new features must include tests
- Tests should cover both success and error cases
- Maintain test coverage above 80%
- Use mock data for external API calls

## 📋 Pull Request Process

1. **Create a feature branch:**
```bash
git checkout -b feature/your-feature-name
```

2. **Make your changes:**
   - Write clean, documented code
   - Add tests for new functionality
   - Update documentation if needed

3. **Test your changes:**
```bash
# Backend
python test_automation.py

# Frontend
npm run build && npm run lint
```

4. **Commit your changes:**
```bash
git add .
git commit -m "feat: add your feature description"
```

5. **Push and create PR:**
```bash
git push origin feature/your-feature-name
```

6. **Create Pull Request:**
   - Use the PR template
   - Provide clear description
   - Link related issues
   - Request review

### PR Requirements

- [ ] Tests pass
- [ ] Code follows style guidelines
- [ ] Documentation updated
- [ ] No breaking changes (or clearly documented)
- [ ] Commit messages follow convention

## 🐛 Bug Reports

Use the bug report template and include:

- Clear description of the issue
- Steps to reproduce
- Expected vs actual behavior
- Environment details
- Relevant logs or screenshots

## 💡 Feature Requests

Use the feature request template and include:

- Problem description
- Proposed solution
- Alternative solutions considered
- Use cases and benefits

## 🏗️ Architecture

### Backend Structure

```
zoho-clickup-automation/
├── main.py              # Entry point
├── automation_agent.py  # Main orchestration
├── zoho_client.py      # Zoho API client
├── clickup_client.py   # ClickUp API client
├── categorizer.py      # Ticket categorization
├── scheduler.py        # Automation scheduling
├── models.py           # Data models
└── config.py           # Configuration
```

### Frontend Structure

```
zoho-clickup-frontend/
├── app/
│   ├── components/     # Reusable components
│   ├── api/           # API routes
│   ├── page.tsx       # Main dashboard
│   └── layout.tsx     # App layout
└── public/            # Static assets
```

## 🔧 Adding New Features

### New Ticket Category

1. Add to `TicketCategory` enum in `config.py`
2. Update `CATEGORIZATION_RULES` with keywords
3. Update `CATEGORY_TEAM_MAPPING` for team assignment
4. Add tests in `test_automation.py`
5. Update frontend category display

### New API Integration

1. Create new client class following existing patterns
2. Add configuration variables
3. Implement error handling and retry logic
4. Add comprehensive tests
5. Update documentation

### New Dashboard Component

1. Create component in `app/components/`
2. Follow TypeScript and React best practices
3. Use Tailwind CSS for styling
4. Add to main dashboard page
5. Test responsive design

## 📚 Documentation

- Update README.md for major changes
- Add inline code comments
- Update API documentation
- Include examples for new features
- Update deployment guides if needed

## 🤝 Community

- Be respectful and inclusive
- Help others in discussions
- Share knowledge and best practices
- Provide constructive feedback

## 📄 License

By contributing, you agree that your contributions will be licensed under the MIT License.

## ❓ Questions

If you have questions:
1. Check existing documentation
2. Search existing issues
3. Create a new discussion
4. Ask in pull request comments

Thank you for contributing! 🎉