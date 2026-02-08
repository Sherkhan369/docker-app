/** @type {import('next').NextConfig} */
const nextConfig = {
  output: 'standalone',
  images: {
    domains: [],
  },
  typescript: {
    ignoreBuildErrors: false,
  },
};

module.exports = nextConfig;
