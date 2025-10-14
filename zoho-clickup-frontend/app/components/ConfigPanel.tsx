import { useState } from 'react'
import { X, Save, Eye, EyeOff } from 'lucide-react'

interface ConfigPanelProps {
  onClose: () => void
}

export default function ConfigPanel({ onClose }: ConfigPanelProps) {
  const [showSecrets, setShowSecrets] = useState(false)
  const [config, setConfig] = useState({
    zohoClientId: '1000.DUMMY_CLIENT_ID_FOR_TESTING',
    zohoClientSecret: 'dummy_client_secret_12345',
    zohoRefreshToken: '1000.dummy_refresh_token_abcdef',
    zohoOrgId: '123456789',
    clickupApiToken: 'pk_dummy_clickup_token_12345',
    clickupProductListId: '901234567890',
    clickupCurriculumListId: '901234567891',
    clickupInstructorListId: '901234567892',
    scheduleInterval: '60',
    retryAttempts: '3',
    logLevel: 'INFO'
  })

  const handleSave = () => {
    // Save configuration logic here
    console.log('Saving configuration:', config)
    onClose()
  }

  const handleInputChange = (key: string, value: string) => {
    setConfig(prev => ({ ...prev, [key]: value }))
  }

  const maskValue = (value: string) => {
    if (!showSecrets && value.length > 8) {
      return value.substring(0, 4) + '•'.repeat(value.length - 8) + value.substring(value.length - 4)
    }
    return value
  }

  return (
    <div className="bg-white rounded-lg shadow-sm border">
      <div className="px-6 py-4 border-b border-gray-200 flex items-center justify-between">
        <h3 className="text-lg font-medium text-gray-900">Configuration</h3>
        <div className="flex items-center space-x-2">
          <button
            onClick={() => setShowSecrets(!showSecrets)}
            className="p-2 text-gray-400 hover:text-gray-600"
          >
            {showSecrets ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
          </button>
          <button
            onClick={onClose}
            className="p-2 text-gray-400 hover:text-gray-600"
          >
            <X className="w-4 h-4" />
          </button>
        </div>
      </div>
      
      <div className="p-6">
        <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
          {/* Zoho Configuration */}
          <div>
            <h4 className="text-md font-medium text-gray-900 mb-4">Zoho Desk API</h4>
            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Client ID
                </label>
                <input
                  type="text"
                  value={maskValue(config.zohoClientId)}
                  onChange={(e) => handleInputChange('zohoClientId', e.target.value)}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm"
                  placeholder="Zoho Client ID"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Client Secret
                </label>
                <input
                  type="text"
                  value={maskValue(config.zohoClientSecret)}
                  onChange={(e) => handleInputChange('zohoClientSecret', e.target.value)}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm"
                  placeholder="Zoho Client Secret"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Refresh Token
                </label>
                <input
                  type="text"
                  value={maskValue(config.zohoRefreshToken)}
                  onChange={(e) => handleInputChange('zohoRefreshToken', e.target.value)}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm"
                  placeholder="Zoho Refresh Token"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Organization ID
                </label>
                <input
                  type="text"
                  value={config.zohoOrgId}
                  onChange={(e) => handleInputChange('zohoOrgId', e.target.value)}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm"
                  placeholder="Zoho Organization ID"
                />
              </div>
            </div>
          </div>

          {/* ClickUp Configuration */}
          <div>
            <h4 className="text-md font-medium text-gray-900 mb-4">ClickUp API</h4>
            <div className="space-y-4">
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  API Token
                </label>
                <input
                  type="text"
                  value={maskValue(config.clickupApiToken)}
                  onChange={(e) => handleInputChange('clickupApiToken', e.target.value)}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm"
                  placeholder="ClickUp API Token"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Product Team List ID
                </label>
                <input
                  type="text"
                  value={config.clickupProductListId}
                  onChange={(e) => handleInputChange('clickupProductListId', e.target.value)}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm"
                  placeholder="Product Team List ID"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Curriculum Team List ID
                </label>
                <input
                  type="text"
                  value={config.clickupCurriculumListId}
                  onChange={(e) => handleInputChange('clickupCurriculumListId', e.target.value)}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm"
                  placeholder="Curriculum Team List ID"
                />
              </div>
              <div>
                <label className="block text-sm font-medium text-gray-700 mb-1">
                  Instructor Team List ID
                </label>
                <input
                  type="text"
                  value={config.clickupInstructorListId}
                  onChange={(e) => handleInputChange('clickupInstructorListId', e.target.value)}
                  className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm"
                  placeholder="Instructor Team List ID"
                />
              </div>
            </div>
          </div>
        </div>

        {/* General Settings */}
        <div className="mt-6 pt-6 border-t border-gray-200">
          <h4 className="text-md font-medium text-gray-900 mb-4">General Settings</h4>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Schedule Interval (minutes)
              </label>
              <input
                type="number"
                value={config.scheduleInterval}
                onChange={(e) => handleInputChange('scheduleInterval', e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm"
                min="1"
                max="1440"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Retry Attempts
              </label>
              <input
                type="number"
                value={config.retryAttempts}
                onChange={(e) => handleInputChange('retryAttempts', e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm"
                min="1"
                max="10"
              />
            </div>
            <div>
              <label className="block text-sm font-medium text-gray-700 mb-1">
                Log Level
              </label>
              <select
                value={config.logLevel}
                onChange={(e) => handleInputChange('logLevel', e.target.value)}
                className="w-full px-3 py-2 border border-gray-300 rounded-md text-sm"
              >
                <option value="DEBUG">DEBUG</option>
                <option value="INFO">INFO</option>
                <option value="WARNING">WARNING</option>
                <option value="ERROR">ERROR</option>
              </select>
            </div>
          </div>
        </div>

        {/* Action Buttons */}
        <div className="mt-6 pt-6 border-t border-gray-200 flex justify-end space-x-3">
          <button
            onClick={onClose}
            className="px-4 py-2 border border-gray-300 rounded-md text-sm font-medium text-gray-700 hover:bg-gray-50"
          >
            Cancel
          </button>
          <button
            onClick={handleSave}
            className="px-4 py-2 bg-primary-600 text-white rounded-md text-sm font-medium hover:bg-primary-700 flex items-center"
          >
            <Save className="w-4 h-4 mr-2" />
            Save Configuration
          </button>
        </div>
      </div>
    </div>
  )
}