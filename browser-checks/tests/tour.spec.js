import { test, expect } from '@playwright/test';

test('curriculum, assessment and evidence use the fixed palette', async ({ page }, testInfo) => {
  const errors=[];
  page.on('pageerror', error => errors.push(error.message));
  await page.addInitScript(() => localStorage.setItem('tour-theme', 'light'));
  await page.goto('/');
  await expect(page.getByRole('heading', { name: /Understand Privateer/ })).toBeVisible();
  await expect(page.locator('#theme')).toHaveCount(0);
  const palette = await page.evaluate(() => ({
    background: getComputedStyle(document.documentElement).getPropertyValue('--bg').trim(),
    surface: getComputedStyle(document.documentElement).getPropertyValue('--panel').trim(),
    text: getComputedStyle(document.documentElement).getPropertyValue('--text').trim(),
    colorScheme: getComputedStyle(document.documentElement).colorScheme,
    legacyPreference: localStorage.getItem('tour-theme'),
    themeAttribute: document.documentElement.getAttribute('data-theme'),
  }));
  expect(palette).toEqual({background:'#121b17',surface:'#1b2922',text:'#eef5ef',colorScheme:'dark',legacyPreference:'light',themeAttribute:null});
  await page.screenshot({ path: testInfo.outputPath('home-fixed.png'), fullPage: true });
  await page.getByRole('link', { name: 'Start the CLI Tour' }).click();
  await expect(page.getByRole('heading', { name: 'Privateer in one run' })).toBeVisible();
  await page.getByRole('button', { name: 'Mark lesson visited' }).click();
  await expect(page.getByRole('button', { name: /Marked visited/ })).toBeVisible();
  await page.reload();
  await expect(page.getByRole('button', { name: /Marked visited/ })).toBeVisible();
  await page.goto('/#/lab');
  await page.getByLabel('Fixture').selectOption('license-directory');
  await page.getByLabel('Route').selectOption('core');
  await page.getByRole('button', { name: 'Needs Review' }).click();
  await page.getByRole('button', { name: 'Reveal explanation' }).click();
  await expect(page.locator('#lab-result')).toContainText('Needs Review');
  await expect(page.locator('#lab-result')).toContainText('Process exit for CORE: 1');
  await page.screenshot({ path: testInfo.outputPath('lab-fixed.png'), fullPage: true });
  await page.getByRole('button', { name: 'Reset' }).click();
  await expect(page.getByRole('button', { name: 'Reveal explanation' })).toBeDisabled();
  await page.goto('/#/evidence');
  await page.getByLabel('Experiment').selectOption('uncertainty-2026-12-16');
  await expect(page.locator('tbody tr')).toHaveCount(4);
  await page.getByLabel('Scenario').selectOption('license-directory');
  await expect(page.locator('tbody tr')).toHaveCount(2);
  await page.screenshot({ path: testInfo.outputPath('evidence-fixed.png'), fullPage: true });
  expect(errors).toEqual([]);
  const overflow = await page.evaluate(() => document.documentElement.scrollWidth > innerWidth + 1);
  expect(overflow).toBe(false);
});

test('keyboard skip link, route focus and unavailable content', async ({ page }) => {
  await page.goto('/#/cli');
  await expect(page.getByRole('heading', { name: 'Run plugins with the CLI' })).toBeVisible();
  await expect(page.locator('body')).toBeFocused();
  const skip = page.getByRole('link', { name: 'Skip to content' });
  await page.keyboard.press('Tab');
  await expect(skip).toBeFocused();
  await expect(skip).toBeVisible();
  const skipBox = await skip.boundingBox();
  expect(skipBox).not.toBeNull();
  expect(skipBox.y).toBeGreaterThanOrEqual(0);
  await page.keyboard.press('Enter');
  await expect(page.locator('#content')).toBeFocused();
  await expect(page).toHaveURL(/#\/cli$/);
  await page.getByRole('link', { name: 'SDK Tour' }).click();
  await expect(page).toHaveURL(/#\/sdk$/);
  await expect(page.locator('#content')).toBeFocused();
  await page.route('**/data/lessons.json', route => route.abort());
  await page.reload();
  await expect(page.getByRole('heading', { name: 'Content unavailable' })).toBeVisible();
});

test('guided configuration, recovery and review', async ({ page }) => {
  const errors=[];
  page.on('pageerror', error => errors.push(error.message));
  await page.goto('/#/config');
  await expect(page.getByRole('heading', { name: 'Connect a target to a fixture.' })).toBeVisible();
  await page.getByLabel('Configuration').selectOption('override');
  await expect(page.locator('#config-example')).toContainText('missing:');
  await expect(page.locator('#config-example')).toContainText('SOURCE-DERIVED TEMPLATE');
  await page.context().grantPermissions(['clipboard-read', 'clipboard-write']);
  await page.locator('#config-example').getByRole('button', { name: 'Copy example' }).click();
  await expect(page.locator('#config-example').getByRole('button', { name: 'Copy example' })).toHaveText('Copied');
  expect(await page.evaluate(() => navigator.clipboard.readText())).toContain('fixture_root');
  const download = page.waitForEvent('download');
  await page.getByRole('button', { name: 'Download this template' }).click();
  const downloaded = await download;
  expect(downloaded.suggestedFilename()).toBe('privateer-override-educational.yml');
  await page.goto('/#/architecture');
  await page.getByRole('button', { name: 'Typed payload' }).click();
  await expect(page.locator('#node-detail')).toContainText('Carries data');
  await expect(page.locator('#node-detail').getByRole('link', { name: 'Study the lesson' })).toHaveAttribute('href', '#/lesson/sdk-06-loader-and-payload');
  await page.goto('/#/troubleshooting');
  await expect(page.getByRole('heading', { name: 'Recover from a specific symptom.' })).toBeVisible();
  await expect(page.locator('.trouble-case')).toHaveCount(4);
  await page.goto('/#/contribute');
  await expect(page.getByRole('heading', { name: 'Prepare a useful contribution.' })).toBeVisible();
  await page.goto('/#/review');
  await expect(page.getByRole('heading', { name: 'Evaluate the learning path.' })).toBeVisible();
  await page.goto('/#/cli');
  if (!(await page.getByLabel('Search curriculum').isVisible())) await page.getByText('Browse all lessons').click();
  await page.getByLabel('Search curriculum').fill('confidence');
  const confidenceMatches = await page.locator('#side-items .side-link').evaluateAll(links => links.map(link => new URL(link.href).hash.slice('#/lesson/'.length)));
  expect(confidenceMatches).toEqual(['cli-10-results-and-confidence', 'sdk-07-typed-evaluation-step']);
  await page.getByLabel('Search curriculum').fill('no-such-lesson-query');
  await expect(page.locator('#side-items .side-link')).toHaveCount(0);
  await expect(page.locator('#side-items')).toContainText('No lessons match');
  await page.getByLabel('Search curriculum').fill('');
  await expect(page.locator('#side-items .side-link')).toHaveCount(24);
  await page.getByLabel('Search curriculum').fill('confidence');
  await page.locator('#side-items a[href="#/lesson/cli-10-results-and-confidence"]').click();
  await expect(page.getByRole('heading', { name: 'Results and confidence' })).toBeVisible();
  await expect(page.locator('#content')).toBeFocused();
  expect(errors).toEqual([]);
});

test('all public routes render without a missing page', async ({ page }) => {
  const errors=[];
  page.on('pageerror', error => errors.push(error.message));
  for (const path of ['/', '/cli', '/sdk', '/config', '/lab', '/architecture', '/evidence', '/research', '/decisions', '/troubleshooting', '/contribute', '/review', '/maintainer']) {
    await page.goto(`/#${path}`);
    await expect(page.locator('main h1')).toBeVisible();
    const routePalette = await page.evaluate(() => ({background:getComputedStyle(document.documentElement).getPropertyValue('--bg').trim(),colorScheme:getComputedStyle(document.documentElement).colorScheme}));
    expect(routePalette).toEqual({background:'#121b17',colorScheme:'dark'});
    await expect(page.locator('#theme')).toHaveCount(0);
    await expect(page.getByRole('heading', { name: 'Page not found' })).toHaveCount(0);
    await expect(page.getByRole('heading', { name: 'Content unavailable' })).toHaveCount(0);
  }
  expect(errors).toEqual([]);
});

test('lab reports a missing preserved record without inventing an outcome', async ({ page }) => {
  await page.route('**/data/evidence.json', async route => {
    const response = await route.fetch();
    const data = await response.json();
    data.records = data.records.filter(row => !(row.scenario === 'license-directory' && row.route === 'core'));
    await route.fulfill({ response, json: data });
  });
  await page.goto('/#/lab');
  await page.getByLabel('Fixture').selectOption('license-directory');
  await page.getByLabel('Route').selectOption('core');
  await page.getByRole('button', { name: 'Needs Review' }).click();
  await page.getByRole('button', { name: 'Reveal explanation' }).click();
  await expect(page.locator('#lab-result')).toContainText('No preserved record matches');
  await expect(page.locator('#lab-result')).not.toContainText('Process exit');
});

test('all 24 lessons load with the fixed palette', async ({ page }) => {
  await page.goto('/');
  const content = await page.evaluate(async () => {
    const response = await fetch('./data/lessons.json');
    if (!response.ok) throw new Error(`lesson data returned ${response.status}`);
    return response.json();
  });
  expect(content.lessons).toHaveLength(24);
  for (const lesson of content.lessons) {
    await page.goto(`/#/lesson/${lesson.id}`);
    await expect(page.getByRole('heading', { name: lesson.title, exact: true })).toBeVisible();
    await expect(page.getByRole('heading', { name: 'Next step' })).toBeVisible();
    const bg = await page.evaluate(() => getComputedStyle(document.documentElement).getPropertyValue('--bg').trim());
    expect(bg).toBe('#121b17');
  }
});
