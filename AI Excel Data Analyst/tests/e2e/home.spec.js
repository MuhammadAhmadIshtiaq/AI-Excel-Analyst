const { test, expect } = require('@playwright/test');
test('API docs page loads', async ({ page }) => {
  await page.goto('/docs');
  await expect(page).toHaveTitle(/AI Data Analyst API/);
});
test('health endpoint returns ok', async ({ request }) => {
  const res = await request.get('/api/health');
  expect(res.ok()).toBeTruthy();
  expect(await res.json()).toEqual({ status: 'ok' });
});
test('metrics endpoint is up', async ({ request }) => {
  const res = await request.get('/metrics');
  expect(await res.text()).toContain('ai_excel_up 1');
});
