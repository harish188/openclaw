/** @type {import('next').NextConfig} */
const nextConfig = {
  experimental: {
    appDir: true,
  },
  env: {
    AUTOMATION_API_URL: process.env.AUTOMATION_API_URL || 'http://localhost:8000',
  },
}

module.exports = nextConfig