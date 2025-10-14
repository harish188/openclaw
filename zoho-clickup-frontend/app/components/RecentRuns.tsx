import { CheckCircle, XCircle, Clock, ExternalLink } from 'lucide-react'
import { formatDistanceToNow } from 'date-fns'

interface RunResult {
  id: string
  timestamp: Date
  status: 'success' | 'error' | 'running'
  ticketsFetched: number
  tasksCreated: number
  errors: number
  duration: number
}

const mockRuns: RunResult[] = [
  {
    id: '1',
    timestamp: new Date(Date.now() - 2 * 60 * 1000),
    status: 'success',
    ticketsFetched: 8,
    tasksCreated: 7,
    errors: 0,
    duration: 45
  },
  {
    id: '2',
    timestamp: new Date(Date.now() - 62 * 60 * 1000),
    status: 'success',
    ticketsFetched: 12,
    tasksCreated: 11,
    errors: 1,
    duration: 52
  },
  {
    id: '3',
    timestamp: new Date(Date.now() - 122 * 60 * 1000),
    status: 'error',
    ticketsFetched: 0,
    tasksCreated: 0,
    errors: 1,
    duration: 15
  },
  {
    id: '4',
    timestamp: new Date(Date.now() - 182 * 60 * 1000),
    status: 'success',
    ticketsFetched: 15,
    tasksCreated: 14,
    errors: 0,
    duration: 67
  }
]

export default function RecentRuns() {
  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'success':
        return <CheckCircle className="w-5 h-5 text-green-500" />
      case 'error':
        return <XCircle className="w-5 h-5 text-red-500" />
      case 'running':
        return <Clock className="w-5 h-5 text-blue-500 animate-spin" />
      default:
        return <Clock className="w-5 h-5 text-gray-500" />
    }
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'success':
        return 'bg-green-100 text-green-800'
      case 'error':
        return 'bg-red-100 text-red-800'
      case 'running':
        return 'bg-blue-100 text-blue-800'
      default:
        return 'bg-gray-100 text-gray-800'
    }
  }

  return (
    <div className="bg-white rounded-lg shadow-sm border">
      <div className="px-6 py-4 border-b border-gray-200">
        <div className="flex items-center justify-between">
          <h3 className="text-lg font-medium text-gray-900">Recent Runs</h3>
          <button className="text-sm text-primary-600 hover:text-primary-700 flex items-center">
            View All
            <ExternalLink className="w-4 h-4 ml-1" />
          </button>
        </div>
      </div>
      <div className="divide-y divide-gray-200">
        {mockRuns.map((run) => (
          <div key={run.id} className="px-6 py-4 hover:bg-gray-50">
            <div className="flex items-center justify-between">
              <div className="flex items-center space-x-3">
                {getStatusIcon(run.status)}
                <div>
                  <p className="text-sm font-medium text-gray-900">
                    {formatDistanceToNow(run.timestamp, { addSuffix: true })}
                  </p>
                  <p className="text-sm text-gray-600">
                    {run.ticketsFetched} tickets → {run.tasksCreated} tasks
                    {run.errors > 0 && ` (${run.errors} errors)`}
                  </p>
                </div>
              </div>
              <div className="flex items-center space-x-3">
                <span className="text-sm text-gray-500">{run.duration}s</span>
                <span className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${getStatusColor(run.status)}`}>
                  {run.status}
                </span>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}