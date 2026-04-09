/** @type {import('next').NextConfig} */
const nextConfig = {
  env: {
    PI_SERVER_URL: process.env.PI_SERVER_URL || 'http://192.168.1.100:8000',
  },
}

module.exports = nextConfig
