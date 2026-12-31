const {defineConfig, devices} = require('@playwright/test');

if (process.env.KANBAN_QA_DISPOSABLE !== '1') {
  throw new Error('Browser QA requires an explicitly disposable local database and KANBAN_QA_DISPOSABLE=1.');
}

module.exports = defineConfig({
  testDir: '.',
  testMatch: '**/*.spec.cjs',
  workers: 1,
  retries: 0,
  timeout: 240_000,
  expect: {timeout: 12_000},
  reporter: [['list', {printSteps: true}], ['html', {open: 'never'}]],
  use: {
    ...devices['Desktop Chrome'],
    baseURL: 'http://127.0.0.1:5173',
    viewport: {width: 1440, height: 1100},
    screenshot: 'only-on-failure',
    reducedMotion: 'reduce',
    actionTimeout: 15_000,
    navigationTimeout: 20_000,
  },
});
