import fs from 'fs'; import puppeteer from 'puppeteer-core';
export const launch = () => { const p = [process.env.CHROME, '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', 'C:/Program Files/Google/Chrome/Application/chrome.exe', 'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe'].find(p => p && fs.existsSync(p)); if (!p) throw Error('Chrome not found'); return puppeteer.launch({ executablePath: p, headless: true }) };
export const wait = ms => new Promise(r => setTimeout(r, ms));
export const phone = async (br, scale = 3) => { const p = await br.newPage(); await p.setViewport({ width: 390, height: 844, deviceScaleFactor: scale, isMobile: true, hasTouch: true }); return p };
