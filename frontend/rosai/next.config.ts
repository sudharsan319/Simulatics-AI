
import type { NextConfig } from "next";

const nextConfig: NextConfig = {
  reactStrictMode: true, // Enables React's Strict Mode
  swcMinify: true, // Enables SWC minification
  images: {
    domains: ['example.com'], // Add allowed image domains if necessary
  },
  /* Add other configuration options here */
};

export default nextConfig;