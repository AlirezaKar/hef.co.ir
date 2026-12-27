const { runCapture } = require('./common.cjs');

runCapture(async ({ page, snap, pause, goto }) => {
  const base = 'http://127.0.0.1:8000';
  await goto(base + '/');
  await pause(3900);
  await snap('landing');
  await goto(base + '/login/?next=/history/');
  await page.locator('input[name=username]').fill('demo-viewer');
  await page.locator('input[name=password]').fill('readme-preview-local-only');
  await page.locator('form[method=post] button[type=submit]').first().click();
  await page.waitForURL(/\/(history|home)\/$/);
  await goto(base + '/history/');
  const account = page.getByRole('link', { name: /DEMO1042/ });
  await account.waitFor();
  await pause(4200);
  await snap('trading-accounts');
  const href = await account.getAttribute('href');
  await goto(new URL(href, base).href);
  const report = page.getByRole('link', { name: /مشاهدهٔ گزارش روزانه/ });
  await report.waitFor();
  await pause(4200);
  await report.click();
  await page.getByRole('heading', { name: /گزارش روزانه/ }).first().waitFor();
  await pause(5100);
  await snap('daily-report');
}, { locale: 'fa-IR' });
