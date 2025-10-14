import { Users, Code, BookOpen, GraduationCap } from 'lucide-react'

interface CategoryData {
  name: string
  team: string
  count: number
  percentage: number
  color: string
  icon: React.ReactNode
}

const categories: CategoryData[] = [
  {
    name: 'Quiz Issues',
    team: 'Curriculum',
    count: 23,
    percentage: 18.1,
    color: 'bg-blue-500',
    icon: <GraduationCap className="w-5 h-5" />
  },
  {
    name: 'Portal Access',
    team: 'Product/Tech',
    count: 19,
    percentage: 15.0,
    color: 'bg-green-500',
    icon: <Code className="w-5 h-5" />
  },
  {
    name: 'Content Bundle',
    team: 'Curriculum',
    count: 17,
    percentage: 13.4,
    color: 'bg-purple-500',
    icon: <BookOpen className="w-5 h-5" />
  },
  {
    name: 'Feature Flags',
    team: 'Product/Tech',
    count: 15,
    percentage: 11.8,
    color: 'bg-yellow-500',
    icon: <Code className="w-5 h-5" />
  },
  {
    name: 'Units Unlock',
    team: 'Curriculum',
    count: 14,
    percentage: 11.0,
    color: 'bg-indigo-500',
    icon: <BookOpen className="w-5 h-5" />
  },
  {
    name: 'Instructor Categories',
    team: 'Instructor',
    count: 12,
    percentage: 9.4,
    color: 'bg-pink-500',
    icon: <Users className="w-5 h-5" />
  },
  {
    name: 'Learning Portal',
    team: 'Product/Tech',
    count: 11,
    percentage: 8.7,
    color: 'bg-red-500',
    icon: <Code className="w-5 h-5" />
  },
  {
    name: 'Content Access',
    team: 'Product/Tech',
    count: 9,
    percentage: 7.1,
    color: 'bg-teal-500',
    icon: <Code className="w-5 h-5" />
  },
  {
    name: 'Grooming Check',
    team: 'Instructor',
    count: 7,
    percentage: 5.5,
    color: 'bg-orange-500',
    icon: <Users className="w-5 h-5" />
  }
]

const teamColors = {
  'Product/Tech': 'bg-blue-100 text-blue-800',
  'Curriculum': 'bg-green-100 text-green-800',
  'Instructor': 'bg-purple-100 text-purple-800'
}

export default function TicketCategories() {
  return (
    <div className="bg-white rounded-lg shadow-sm border">
      <div className="px-6 py-4 border-b border-gray-200">
        <h3 className="text-lg font-medium text-gray-900">Ticket Categories</h3>
        <p className="text-sm text-gray-600 mt-1">Last 30 days breakdown</p>
      </div>
      <div className="p-6">
        <div className="space-y-4">
          {categories.map((category) => (
            <div key={category.name} className="flex items-center justify-between">
              <div className="flex items-center space-x-3 flex-1">
                <div className={`p-2 rounded-lg ${category.color} text-white`}>
                  {category.icon}
                </div>
                <div className="flex-1 min-w-0">
                  <p className="text-sm font-medium text-gray-900 truncate">
                    {category.name}
                  </p>
                  <span className={`inline-flex items-center px-2 py-0.5 rounded text-xs font-medium ${teamColors[category.team as keyof typeof teamColors]}`}>
                    {category.team}
                  </span>
                </div>
              </div>
              <div className="flex items-center space-x-3">
                <div className="text-right">
                  <p className="text-sm font-medium text-gray-900">{category.count}</p>
                  <p className="text-xs text-gray-500">{category.percentage}%</p>
                </div>
                <div className="w-16 bg-gray-200 rounded-full h-2">
                  <div
                    className={`h-2 rounded-full ${category.color}`}
                    style={{ width: `${category.percentage}%` }}
                  />
                </div>
              </div>
            </div>
          ))}
        </div>

        <div className="mt-6 pt-6 border-t border-gray-200">
          <div className="grid grid-cols-3 gap-4 text-center">
            <div>
              <p className="text-2xl font-bold text-blue-600">54</p>
              <p className="text-xs text-gray-600">Product/Tech</p>
            </div>
            <div>
              <p className="text-2xl font-bold text-green-600">54</p>
              <p className="text-xs text-gray-600">Curriculum</p>
            </div>
            <div>
              <p className="text-2xl font-bold text-purple-600">19</p>
              <p className="text-xs text-gray-600">Instructor</p>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}