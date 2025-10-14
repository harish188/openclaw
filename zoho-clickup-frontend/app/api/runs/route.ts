import { NextResponse } from 'next/server'

// Mock recent runs data
const mockRuns = [
  {
    id: '1',
    timestamp: new Date(Date.now() - 2 * 60 * 1000).toISOString(),
    status: 'success',
    ticketsFetched: 8,
    tasksCreated: 7,
    errors: 0,
    duration: 45,
    categories: {
      'Quiz Issues': 2,
      'Portal Access': 3,
      'Content Bundle': 2
    }
  },
  {
    id: '2',
    timestamp: new Date(Date.now() - 62 * 60 * 1000).toISOString(),
    status: 'success',
    ticketsFetched: 12,
    tasksCreated: 11,
    errors: 1,
    duration: 52,
    categories: {
      'Quiz Issues': 4,
      'Portal Access': 3,
      'Content Bundle': 3,
      'Feature Flags': 2
    }
  },
  {
    id: '3',
    timestamp: new Date(Date.now() - 122 * 60 * 1000).toISOString(),
    status: 'error',
    ticketsFetched: 0,
    tasksCreated: 0,
    errors: 1,
    duration: 15,
    errorMessage: 'Failed to authenticate with Zoho API'
  }
]

export async function GET() {
  try {
    return NextResponse.json({
      success: true,
      data: mockRuns
    })
  } catch (error) {
    return NextResponse.json(
      { success: false, error: 'Failed to fetch runs' },
      { status: 500 }
    )
  }
}