// Renders the mockup images (design/) of an exam from its reference solution.
//
//   node tools/make_design.js 1 hy   → exam-1/solution    → exam-1/final-exam/design
//   node tools/make_design.js 2 ru   → exam-2/solution-ru → exam-2/final-exam-ru/design
//
// Needs Playwright with Chromium. If the Font Awesome CDN is not reachable,
// set FA_DIR to an unpacked @fortawesome/fontawesome-free package folder
// (the one that holds css/ and webfonts/); if Google Fonts is not reachable,
// set FONT_DIR to a folder with the font files, e.g. NotoSansArmenian-400.ttf,
// -600.ttf, -700.ttf (NotoSans-400.ttf ... for ru).
const { chromium } = require('playwright');
const fs = require('fs');
const path = require('path');

const ROOT = path.resolve(__dirname, '..');
const FLEX = '#db2777';
const GRID = '#2563eb';

const LANGS = {
  hy: {
    solution: 'solution', out: 'final-exam', font: 'Noto Sans Armenian', fontFile: 'NotoSansArmenian', testChar: 'Ա',
    sheetTitle: 'Hover վիճակներ՝ «սովորական» և «մկնիկը վրան է»', normal: 'Սովորական',
  },
  ru: {
    solution: 'solution-ru', out: 'final-exam-ru', font: 'Noto Sans', fontFile: 'NotoSans', testChar: 'Ж',
    sheetTitle: 'Состояния hover: «обычное» и «курсор наведён»', normal: 'Обычное',
  },
};

// sections: class names, one picture each, in page order.
// scheme:   [selector, label, FLEX|GRID, label place: tl tr bl tc above below].
// hovers:   [selector of the area to show, selector to hover, padding, {hy, ru} title].
const EXAMS = {
  1: {
    accent: '#f97316',
    sections: ['header', 'hero', 'features', 'tours', 'gallery', 'footer'],
    scheme: [
      ['.nav', 'flex · justify-content: space-between · align-items: center', FLEX, 'tl'],
      ['.menu', 'flex · gap', FLEX, 'below'],
      ['.hero', 'flex · flex-direction: column · justify-content: center · align-items: center', FLEX, 'tl'],
      ['.hero-buttons', 'flex · gap', FLEX, 'below'],
      ['.features-list', 'flex · justify-content: space-between · gap', FLEX, 'above'],
      ['.feature', 'flex · column · align-items: center', FLEX, 'bl'],
      ['.tours-grid', 'grid · grid-template-columns: repeat(3, 1fr) · gap', GRID, 'above'],
      ['.card-info', 'flex · gap', FLEX, 'tr'],
      ['.card-footer', 'flex · space-between · align-items: center', FLEX, 'tc'],
      ['.gallery-grid', 'grid · repeat(4, 1fr) · grid-template-rows: 220px 220px', GRID, 'above'],
      ['.gallery-grid .big', 'grid-column: span 2 · grid-row: span 2', GRID, 'tl'],
      ['.footer-grid', 'grid · grid-template-columns: 2fr 1fr 1fr', GRID, 'above'],
      ['.social', 'flex · gap', FLEX, 'below'],
      ['.footer-links', 'flex · column', FLEX, 'tr'],
      ['.contacts li:last-child', 'flex · align-items: center', FLEX, 'below'],
    ],
    hovers: [
      ['.menu', '.menu li:nth-child(2) a', 12, { hy: 'Մենյուի հղում', ru: 'Ссылка меню' }],
      ['.header .btn', '.header .btn', 12, { hy: 'Կոճակ', ru: 'Кнопка' }],
      ['.btn-outline', '.btn-outline', 12, { hy: 'Եզրագծով կոճակ (hero)', ru: 'Кнопка с рамкой (hero)' }],
      ['.feature', '.feature', 14, { hy: 'Առավելության քարտ', ru: 'Карточка преимущества' }],
      ['.card', '.card', 18, { hy: 'Տուրի քարտ', ru: 'Карточка тура' }],
      ['.card-btn', '.card-btn', 10, { hy: '«Մանրամասն» կոճակ', ru: 'Кнопка «Подробнее»' }],
      ['.gallery-grid img:nth-child(2)', '.gallery-grid img:nth-child(2)', 18, { hy: 'Պատկերասրահի նկար', ru: 'Фото галереи' }],
      ['.social', '.social a:nth-child(2)', 12, { hy: 'Սոցցանցերի կոճակ', ru: 'Кнопка соцсети' }],
      ['.footer-links', '.footer-links li:nth-child(2) a', 12, { hy: 'Footer-ի հղում', ru: 'Ссылка в footer' }],
    ],
  },
  2: {
    accent: '#16a34a',
    sections: ['header', 'hero', 'products', 'gardens', 'footer'],
    scheme: [
      ['.nav', 'flex · justify-content: space-between · align-items: center', FLEX, 'tl'],
      ['.menu', 'flex · gap', FLEX, 'below'],
      ['.hero-inner', 'flex · justify-content: space-between · align-items: center · gap', FLEX, 'tl'],
      ['.hero-text', 'flex · flex-direction: column · align-items: flex-start · gap', FLEX, 'below'],
      ['.products-grid', 'grid · grid-template-columns: repeat(4, 1fr) · gap', GRID, 'above'],
      ['.card-footer', 'flex · space-between · center', FLEX, 'below'],
      ['.gardens-grid', 'grid · grid-template-columns: 2fr 1fr · grid-template-rows: 200px 200px', GRID, 'above'],
      ['.gardens-grid .big', 'grid-row: span 2', GRID, 'tl'],
      ['.footer-inner', 'flex · justify-content: space-between · align-items: center', FLEX, 'above'],
      ['.social', 'flex · gap', FLEX, 'below'],
    ],
    hovers: [
      ['.menu', '.menu li:nth-child(2) a', 12, { hy: 'Մենյուի հղում', ru: 'Ссылка меню' }],
      ['.hero .btn', '.hero .btn', 12, { hy: 'Կոճակ', ru: 'Кнопка' }],
      ['.card', '.card', 18, { hy: 'Մրգի քարտ', ru: 'Карточка фрукта' }],
      ['.card:nth-child(2) .add-btn', '.card:nth-child(2) .add-btn', 14, { hy: 'Զամբյուղի կոճակ', ru: 'Кнопка корзины' }],
      ['.gardens-grid img:nth-child(2)', '.gardens-grid img:nth-child(2)', 18, { hy: 'Այգու նկար', ru: 'Фото сада' }],
      ['.social', '.social a:nth-child(2)', 12, { hy: 'Սոցցանցերի կոճակ', ru: 'Кнопка соцсети' }],
    ],
  },
};

const EXAM = EXAMS[process.argv[2]];
const LANG = process.argv[3] || 'hy';
const CFG = LANGS[LANG];
if (!EXAM || !CFG) throw new Error('usage: node tools/make_design.js <1|2> <hy|ru>');
const EXAM_DIR = path.join(ROOT, 'exam-' + process.argv[2]);
const FONT_LINK = `https://fonts.googleapis.com/css2?family=${CFG.font.replace(/ /g, '+')}:wght@400;600;700&display=swap`;
const PAGE = 'file://' + path.join(EXAM_DIR, CFG.solution, 'index.html');
const OUT = path.join(EXAM_DIR, CFG.out, 'design');
const TMP = fs.mkdtempSync(path.join(require('os').tmpdir(), 'design-'));

async function setupRoutes(page) {
  if (process.env.FA_DIR) {
    await page.route('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/**', (route) => {
      const rel = new URL(route.request().url()).pathname.split('/6.7.2/')[1];
      route.fulfill({ path: path.join(process.env.FA_DIR, rel) });
    });
  }
  if (process.env.FONT_DIR) {
    await page.route('https://fonts.googleapis.com/**', (route) => {
      const css = [400, 600, 700].map((w) => `@font-face{font-family:'${CFG.font}';font-weight:${w};` +
        `src:url(https://fonts.gstatic.com/local/${CFG.fontFile}-${w}.ttf) format('truetype');}`).join('');
      route.fulfill({ contentType: 'text/css', body: css });
    });
    await page.route('https://fonts.gstatic.com/local/**', (route) => {
      route.fulfill({ path: path.join(process.env.FONT_DIR, path.basename(new URL(route.request().url()).pathname)) });
    });
  }
}

async function preparePage(page) {
  await setupRoutes(page);
  await page.goto(PAGE, { waitUntil: 'networkidle' });
  await page.evaluate(() => document.fonts.ready);
  const ok = await page.evaluate((cfg) => [
    document.fonts.check(`700 16px "${cfg.font}"`, cfg.testChar),
    document.fonts.check('900 16px "Font Awesome 6 Free"', ''),
  ], CFG);
  if (!ok[0] || !ok[1]) console.warn('WARNING: fonts not loaded (text font, Font Awesome):', ok);
}

async function desktop(browser) {
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  await preparePage(page);
  await page.screenshot({ path: path.join(OUT, 'desktop.png'), fullPage: true });
  // one picture per section, for the task description
  const dir = path.join(OUT, 'sections');
  fs.mkdirSync(dir, { recursive: true });
  const parts = EXAM.sections;
  for (let i = 0; i < parts.length; i++) {
    await page.locator('.' + parts[i]).screenshot({ path: path.join(dir, `${i + 1}-${parts[i]}.png`) });
  }
  await page.close();
}

async function mobile(browser) {
  const page = await browser.newPage({ viewport: { width: 390, height: 844 } });
  await preparePage(page);
  await page.screenshot({ path: path.join(OUT, 'mobile.png'), fullPage: true });
  await page.close();
}

// Dashed boxes with labels: which block is flex and which is grid.
async function scheme(browser) {
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  await preparePage(page);
  await page.evaluate((items) => {
    document.querySelector('.header').style.position = 'relative';
    for (const [sel, text, color, where] of items) {
      const el = document.querySelector(sel);
      const r = el.getBoundingClientRect();
      const x = r.left + window.scrollX;
      const y = r.top + window.scrollY;
      const box = document.createElement('div');
      Object.assign(box.style, {
        position: 'absolute', left: x + 'px', top: y + 'px', width: r.width + 'px', height: r.height + 'px',
        border: `2px dashed ${color}`, pointerEvents: 'none', zIndex: 9998,
      });
      document.body.appendChild(box);
      const label = document.createElement('div');
      label.textContent = text;
      Object.assign(label.style, {
        position: 'absolute', zIndex: 9999, background: color, color: 'white', whiteSpace: 'nowrap',
        font: '600 12px/18px Consolas, "DejaVu Sans Mono", monospace', padding: '1px 7px', borderRadius: '4px',
      });
      document.body.appendChild(label);
      const lw = label.offsetWidth;
      const pos = {
        tl: [x + 4, y + 4], tr: [x + r.width - lw - 4, y + 4], bl: [x + 4, y + r.height - 24],
        tc: [x + (r.width - lw) / 2, y + 2], above: [x, y - 24], below: [x, y + r.height + 4],
      }[where];
      label.style.left = pos[0] + 'px';
      label.style.top = pos[1] + 'px';
    }
  }, EXAM.scheme);
  await page.screenshot({ path: path.join(OUT, 'scheme.png'), fullPage: true });
  await page.close();
}

// "Before / after" pictures of every hover effect, put together on one sheet.
async function hovers(browser) {
  const page = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  await preparePage(page);
  const rows = [];
  for (let i = 0; i < EXAM.hovers.length; i++) {
    const [boxSel, hoverSel, pad, titles] = EXAM.hovers[i];
    const title = titles[LANG];
    await page.mouse.move(1, 1);
    await page.$eval(boxSel, (el) => el.scrollIntoView({ block: 'center' }));
    await page.waitForTimeout(450);
    const b = await page.$eval(boxSel, (el) => {
      const r = el.getBoundingClientRect();
      return { x: r.left, y: r.top, width: r.width, height: r.height };
    });
    const clip = { x: b.x - pad, y: b.y - pad, width: b.width + pad * 2, height: b.height + pad * 2 };
    const normal = path.join(TMP, `h${i}a.png`);
    const hover = path.join(TMP, `h${i}b.png`);
    await page.screenshot({ path: normal, clip });
    await page.hover(hoverSel);
    await page.waitForTimeout(450);
    await page.screenshot({ path: hover, clip });
    rows.push({ title, normal, hover, width: clip.width });
  }
  await page.close();

  const sheet = path.join(TMP, 'sheet.html');
  const html = `<!DOCTYPE html><html><head><meta charset="UTF-8">
    <link href="${FONT_LINK}" rel="stylesheet"><style>
    body { margin: 0; padding: 30px; background: #e2e8f0; font-family: "${CFG.font}", sans-serif; color: #1e293b; }
    h1 { margin: 0 0 20px; font-size: 26px; }
    .row { display: grid; grid-template-columns: 220px 1fr 1fr; gap: 20px; align-items: center;
           background: white; border-radius: 12px; padding: 16px 20px; margin-bottom: 14px; }
    .row b { font-size: 17px; }
    .cell { display: flex; flex-direction: column; gap: 6px; align-items: flex-start; }
    .tag { font-size: 13px; font-weight: 700; padding: 1px 10px; border-radius: 10px; background: #e2e8f0; }
    .tag.h { background: ${EXAM.accent}; color: white; }
    img { max-width: 100%; border: 1px solid #cbd5e1; border-radius: 6px; }
  </style></head><body><h1>${CFG.sheetTitle}</h1>` +
    rows.map((r) => `<div class="row"><b>${r.title}</b>
      <div class="cell"><span class="tag">${CFG.normal}</span><img src="file://${r.normal}" style="width:${Math.min(r.width, 470)}px"></div>
      <div class="cell"><span class="tag h">:hover</span><img src="file://${r.hover}" style="width:${Math.min(r.width, 470)}px"></div></div>`).join('') +
    `</body></html>`;
  fs.writeFileSync(sheet, html);
  const p2 = await browser.newPage({ viewport: { width: 1280, height: 900 } });
  await setupRoutes(p2);
  await p2.goto('file://' + sheet, { waitUntil: 'networkidle' });
  await p2.evaluate(() => document.fonts.ready);
  await p2.screenshot({ path: path.join(OUT, 'hover.png'), fullPage: true });
  await p2.close();
}

(async () => {
  fs.mkdirSync(OUT, { recursive: true });
  const browser = await chromium.launch();
  await desktop(browser);
  await scheme(browser);
  await hovers(browser);
  await mobile(browser);
  await browser.close();
  console.log('saved to', OUT, fs.readdirSync(OUT));
})();
