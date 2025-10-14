import { Play, Pause, RefreshCw } from 'lucide-react'

interface AutomationStatusProps {
  isRunning: boolean
  onToggle: () => void
}

export default function AutomationStatus({ isRunning, onToggle }: AutomationStatusProps) {
  return (
    <div className="bg-white rounded-lg shadow-sm border">
      <div className="px-6 py-4 border-b border-gray-200">
        <h3 className="text-lg font-medium text-gray-900">Automation Status</h3>
      </div>
      <div className="p-6">
        <div className="flex items-center justify-between">
          <div className="flex items-center space-x-4">
            <div className={`w-3 h-3 rounded-full ${isRunning ? 'bg-green-500 animate-pulse' : 'bg-gray-400'}`} />
            <div>
              <p className="text-lg font-medium text-gray-900">
                {isRunning ? 'Running' : 'Idle'}
              </p>
              <p className="text-sm text-gray-600">
                {isRunning ? 'Processing tickets...' : 'Waiting for next scheduled run'}
              </p>
            </div>
          </div>
          <button
            onClick={onToggle}
            className={`inline-flex items-center px-4 py-2 rounded-md text-sm font-medium ${
              isRunning
                ? 'bg-red-100 text-red-700 hover:bg-red-200'
                : 'bg-green-100 text-green-700 hover:bg-green-200'
            }`}
          >
            {isRunning ? (
              <>
                <Pause className="w-4 h-4 mr-2" />
                Pause
              </>
            ) : (
              <>
                <Play className="w-4 h-4 mr-2" />
                Start
              </>
            )}
          </button>
        </div>

        <div className="mt-6 grid grid-cols-1 md:grid-cols-3 gap-4">
          <div className="text-center p-4 bg-gray-50 rounded-lg">
            <p className="text-2xl font-bold text-gray-900">24h</p>
            <p className="text-sm text-gray-600">Schedule Interval</p>
          </div>
          <div className="text-center p-4 bg-gray-50 rounded-lg">
            <p className="text-2xl font-bold text-gray-900">3</p>
            <p className="text-sm text-gray-600">Retry Attempts</p>
          </div>
          <div className="text-center p-4 bg-gray-50 rounded-lg">
            <p className="text-2xl font-bold text-gray-900">9</p>
            <p className="text-sm text-gray-600">Categories</p>
          </div>
        </div>
      </div>
    </div>
  )
}