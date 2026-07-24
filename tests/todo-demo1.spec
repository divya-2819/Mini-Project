import { test, expect } from '@playwright/test';

test('test', async ({ page }) => {
  await page.goto('https://www.avodo.ai/');
  await page.getByRole('button', { name: 'Start Today' }).click();
  await page.getByText('First Name *Last Name *Phone').click();
  await page.getByRole('textbox', { name: 'Jane' }).click();
  await page.getByRole('textbox', { name: 'Jane' }).fill('divya');
  await page.getByText('First Name *Last Name *').click();
  await page.locator('div').filter({ hasText: /^Last Name \*$/ }).click();
  await page.getByRole('textbox', { name: 'Doe', exact: true }).fill('singh');
  await page.getByRole('textbox', { name: '9876543210' }).click();
  await page.getByRole('textbox', { name: '9876543210' }).fill('87878787878');
  await page.getByRole('combobox').selectOption('female');
  await page.getByRole('textbox', { name: 'john.doe@example.com' }).click();
  await page.getByRole('textbox', { name: 'john.doe@example.com' }).fill('qwerty');
  await page.getByRole('textbox', { name: 'john.doe@example.com' }).press('ControlOrMeta+2');
  await page.getByRole('textbox', { name: 'john.doe@example.com' }).fill('qwerty@gmail.com');
  await page.getByRole('button', { name: 'Get Early Access' }).click();
  await page.getByRole('button', { name: 'Done' }).click();
  await page.locator('.relative.w-full.max-w-\\[280px\\]').first().click();
  await page.getByRole('link', { name: 'Features' }).first().click();
  await page.getByRole('link', { name: 'Contact Us' }).click();
  await page.getByRole('link', { name: 'Delete Account' }).click();
  await page.getByRole('link', { name: 'Community Guidelines' }).click();
  await page.getByRole('link', { name: 'Cookie Policy' }).click();
});