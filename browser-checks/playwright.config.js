import { defineConfig, devices } from '@playwright/test';
export default defineConfig({
  testDir: './tests', timeout: 30000, retries: 0, workers: 1,
  use: { baseURL: process.env.TOUR_URL || 'http://127.0.0.1:8080', trace: 'retain-on-failure' },
  reporter: [['list']], outputDir: process.env.TOUR_ARTIFACTS || '/tmp/privateer-tour-browser-artifacts',
  projects: [
    { name: 'desktop', use: { ...devices['Desktop Chrome'], viewport: { width: 1440, height: 900 } } },
    { name: 'tablet', use: { ...devices['Desktop Chrome'], viewport: { width: 820, height: 1180 }, isMobile: true, hasTouch: true } },
    { name: 'mobile', use: { ...devices['Desktop Chrome'], viewport: { width: 390, height: 844 }, isMobile: true, hasTouch: true } },
  ],
});
