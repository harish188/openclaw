'use client'

import { useState, useEffect } from 'react'
import { Play, Pause, RefreshCw, Settings, Activity, CheckCircle, XCircle, Clock } from 'lucide-react'
import StatsCard from './components/StatsCard'
import AutomationStatus from './components/AutomationStatus'
import RecentRuns from './components/RecentRuns'
import TicketCategories from './components/TicketCategories'
import ConfigPanel from './components/ConfigPanel'

interface DashboardStats {
  totalTickets: number
  tasksCreated: number
  successRate: number
  lastRun: string
  isRunning: boolean
}

export default function Dashboard() {
  const [stats, setStats] = useState<DashboardStats>({
    totalTickets: 0,
    tasksCreated: 0,
    successRate: 0,
    lastRun: 'Never',
    isRunning: false
  })
  
  const [showConfig, setShowConfig] = useState(false)
  const [isLoading, setIsLoading] = useState(false)

  // Mock data for demonstration
  useEffect(() => {
    // Simulate loading stats
    setTimeout(() => {
      setStats({
        totalTickets: 127,
        tasksCreated: 119,
        successRate: 93.7,
        lastRun: '2 minutes ago',
        isRunning: false
      })
    }, 1000)
  }, [])

  const handleRunAutomation = async () => {
    setIsLoading(true)
    setStats(prev => ({ ...prev, isRunning: true }))
    
    // Simulate automation run
    setTimeout(() => {
      setStats(prev => ({
        ...prev,
        isRunning: false,
        lastRun: 'Just now',
        totalTickets: prev.totalTickets + Math.floor(Math.random() * 10),
        tasksCreated: prev.tasksCreated + Math.floor(Math.random() * 8)
      }))
      setIsLoading(false)
    }, 3000)
  }

  const handleToggleScheduler = () => {
    // Toggle scheduler logic here
    console.log('Toggle scheduler')
  }

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div>
              <h1 className="text-3xl font-bold text-gray-900">
                Zoho → ClickUp Automation
              </h1>
              <p className="text-gray-600 mt-1">
                Automated ticket processing and task creation
              </p>
            </div>
            <div className="flex space-x-3">
              <button
                onClick={() => setShowConfig(!showConfig)}
                className="inline-flex items-center px-4 py-2 border border-gray-300 rounded-md shadow-sm text-sm font-medium text-gray-700 bg-white hover:bg-gray-50"
              >
                <Settings className="w-4 h-4 mr-2" />
                Settings
              </button>
              <button
                onClick={handleRunAutomation}
                disabled={isLoading || stats.isRunning}
                className="inline-flex items-center px-4 py-2 border border-transparent rounded-md shadow-sm text-sm font-medium text-white bg-primary-600 hover:bg-primary-700 disabled:opacity-50"
              >
                {isLoading || stats.isRunning ? (
                  <RefreshCw className="w-4 h-4 mr-2 animate-spin" />
                ) : (
                  <Play className="w-4 h-4 mr-2" />
                )}
                {isLoading || stats.isRunning ? 'Running...' : 'Run Now'}
              </button>
            </div>
          </div>
        </div>
      </header>

      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Configuration Panel */}
        {showConfig && (
          <div className="mb-8">
            <ConfigPanel onClose={() => setShowConfig(false)} />
          </div>
        )}

        {/* Stats Overview */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <StatsCard
            title="Total Tickets"
            value={stats.totalTickets.toString()}
            icon={<Activity className="w-6 h-6" />}
            color="blue"
            change="+12 today"
          />
          <StatsCard
            title="Tasks Created"
            value={stats.tasksCreated.toString()}
            icon={<CheckCircle className="w-6 h-6" />}
            color="green"
            change="+8 today"
          />
          <StatsCard
            title="Success Rate"
            value={`${stats.successRate}%`}
            icon={<CheckCircle className="w-6 h-6" />}
            color="green"
            change="+2.1% this week"
          />
          <StatsCard
            title="Last Run"
            value={stats.lastRun}
            icon={<Clock className="w-6 h-6" />}
            color="gray"
            change="Scheduled: Every hour"
          />
        </div>

        {/* Main Content Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Left Column */}
          <div className="lg:col-span-2 space-y-8">
            <AutomationStatus 
              isRunning={stats.isRunning}
              onToggle={handleToggleScheduler}
            />
            <RecentRuns />
          </div>

          {/* Right Column */}
          <div className="space-y-8">
            <TicketCategories />
          </div>
        </div>
      </main>
    </div>
  )
}