# Zoho to ClickUp Automation - Frontend Dashboard

A modern web dashboard for monitoring and controlling your Zoho to ClickUp ticket automation system.

## Features

- **Real-time Dashboard** - Monitor automation status and statistics
- **Run Controls** - Start/stop automation runs manually
- **Configuration Management** - Update API keys and settings
- **Recent Runs History** - View detailed logs of automation executions
- **Category Analytics** - Visualize ticket categorization breakdown
- **Responsive Design** - Works on desktop and mobile devices

## Tech Stack

- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first styling
- **Lucide React** - Beautiful icons
- **Vercel** - Deployment platform

## Quick Start

### Local Development

1. **Install dependencies:**
```bash
npm install
```

2. **Run development server:**
```bash
npm run dev
```

3. **Open browser:**
Navigate to [http://localhost:3000](http://localhost:3000)

### Deploy to Vercel

1. **Connect to Vercel:**
```bash
npm i -g vercel
vercel login
```

2. **Deploy:**
```bash
vercel --prod
```

Or connect your GitHub repository to Vercel for automatic deployments.

## Environment Variables

Create a `.env.local` file for local development:

```env
AUTOMATION_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME=Zoho to ClickUp Automation
NEXT_PUBLIC_APP_VERSION=1.0.0
```

For production on Vercel, set these environment variables in your Vercel dashboard.

## Project Structure

```
zoho-clickup-frontend/
├── app/
│   ├── components/          # Reusable UI components
│   │   ├── StatsCard.tsx
│   │   ├── AutomationStatus.tsx
│   │   ├── RecentRuns.tsx
│   │   ├── TicketCategories.tsx
│   │   └── ConfigPanel.tsx
│   ├── api/                 # API routes
│   │   ├── automation/
│   │   └── runs/
│   ├── globals.css          # Global styles
│   ├── layout.tsx           # Root layout
│   └── page.tsx             # Main dashboard page
├── public/                  # Static assets
├── package.json
├── tailwind.config.js
├── next.config.js
└── vercel.json             # Vercel deployment config
```

## API Integration

The frontend communicates with your Python automation backend through REST APIs:

### Endpoints

- `GET /api/automation` - Get automation status and stats
- `POST /api/automation` - Control automation (run, toggle scheduler)
- `GET /api/runs` - Get recent automation runs

### Connecting to Python Backend

To connect to your actual Python automation service:

1. Update `AUTOMATION_API_URL` environment variable
2. Modify API routes in `app/api/` to proxy requests to your Python service
3. Handle authentication if required

Example API proxy:

```typescript
// app/api/automation/route.ts
export async function GET() {
  const response = await fetch(`${process.env.AUTOMATION_API_URL}/status`)
  const data = await response.json()
  return NextResponse.json(data)
}
```

## Customization

### Styling

The dashboard uses Tailwind CSS. Customize colors and styling in:
- `tailwind.config.js` - Theme configuration
- `app/globals.css` - Global styles
- Component files - Component-specific styles

### Components

All UI components are in `app/components/`:
- **StatsCard** - Metric display cards
- **AutomationStatus** - Current status and controls
- **RecentRuns** - Execution history
- **TicketCategories** - Category breakdown
- **ConfigPanel** - Settings management

### Adding Features

1. Create new components in `app/components/`
2. Add API routes in `app/api/`
3. Update the main dashboard in `app/page.tsx`

## Deployment Options

### Vercel (Recommended)

1. Connect GitHub repository to Vercel
2. Set environment variables in Vercel dashboard
3. Deploy automatically on git push

### Other Platforms

The app can be deployed to any platform supporting Next.js:
- Netlify
- AWS Amplify
- Railway
- DigitalOcean App Platform

## Development

### Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint

### Code Quality

- TypeScript for type safety
- ESLint for code linting
- Prettier for code formatting (recommended)

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

MIT License - see LICENSE file for details