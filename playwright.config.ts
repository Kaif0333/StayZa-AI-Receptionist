import { defineConfig, devices } from "@playwright/test";

const webServers = [
  {
    command:
      "uv run uvicorn stayza.main:app --app-dir services/backend/src --host 127.0.0.1 --port 8000",
    name: "api",
    url: "http://localhost:8000/health/live",
  },
  {
    command: "corepack pnpm --filter @stayza/marketing-web dev",
    env: {
      NEXT_PUBLIC_STAYZA_CONTACT_EMAIL: "",
      NEXT_PUBLIC_STAYZA_LEAD_INTAKE_ENABLED: "false",
    },
    name: "marketing-web",
    url: "http://localhost:3000",
  },
  {
    command: "corepack pnpm --filter @stayza/hotel-web dev",
    name: "hotel-web",
    url: "http://localhost:3001",
  },
  {
    command: "corepack pnpm --filter @stayza/admin-web dev",
    name: "admin-web",
    url: "http://localhost:3002",
  },
];

export default defineConfig({
  expect: { timeout: 10_000 },
  forbidOnly: Boolean(process.env.CI),
  fullyParallel: false,
  outputDir: "test-results",
  projects: [
    {
      name: "chromium",
      use: {
        ...devices["Desktop Chrome"],
        viewport: { height: 900, width: 1440 },
      },
    },
  ],
  reporter: [["list"]],
  retries: process.env.CI ? 1 : 0,
  testDir: "./tests/e2e",
  timeout: 90_000,
  use: {
    screenshot: "only-on-failure",
    trace: "retain-on-failure",
    video: "retain-on-failure",
  },
  webServer: webServers.map((server) => ({
    ...server,
    reuseExistingServer: false,
    timeout: 180_000,
  })),
  workers: 1,
});
