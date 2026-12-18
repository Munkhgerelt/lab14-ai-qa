import { test } from '@playwright/test';
import { pathToFileURL } from 'url';
import path from 'path';
const pageUrl = (name: string) => pathToFileURL(path.resolve(__dirname, '..', name)).href;
const DEMO = process.env.DEMO ?? 'demo-v1.html';
test(`id locator ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.locator('#loginBtn').click();
});
test(`self-healed text locator ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.getByText('Нэвтрэх', { exact: true }).click();
});
test(`semantic role locator ${DEMO}`, async ({ page }) => {
  await page.goto(pageUrl(DEMO));
  await page.getByRole('button', { name: 'Нэвтрэх' }).click();
});
