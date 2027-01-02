// node make-style.js <style> <out.gif|out.mp4> [width height] [--test] [--resume]
// Renders one cat, one style, as a 4-second loop. --test renders 2 frames only, so you can look first.
// SCENE=penguin3d.py (or your own copy) swaps the subject in the Blender styles.
// Every run starts fresh. Add --resume to carry on a run that was stopped.
const fs = require('fs'), os = require('os'), path = require('path'), { spawnSync } = require('child_process');
const FLAT = { 'stained-glass': 'glass2d.html', chalk: 'chalk.html', embroidery: 'strokes.html?s=thread', 'oil-paint': 'strokes.html?s=oil', 'paper-pop-up': 'paper.html' };
const SOLID = { 'knitted-wool': 'knit', 'foil-balloon': 'balloon', clay: 'clay', 'toy-bricks': 'brick', marble: 'marble', origami: 'origami', chocolate: 'choc' };
const args = process.argv.slice(2), test = args.includes('--test'), resume = args.includes('--resume'), [style, out, w = '634', h = '380'] = args.filter(a => !a.startsWith('--'));
const N = 48, FPS = 12;
const die = m => { console.error(m); process.exit(1); };
if (!out || !(FLAT[style] || SOLID[style])) die('Usage: node make-style.js <style> <out.gif|out.mp4> [width height] [--test]\nStyles: ' + [...Object.keys(FLAT), ...Object.keys(SOLID)].join(', '));
const dir = path.resolve(out).replace(/\.\w+$/, '') + (test ? '-test' : '-frames');
fs.mkdirSync(dir, { recursive: true });
const frames = test ? [9, 36] : [...Array(N).keys()], name = f => path.join(dir, `f${String(f).padStart(3, '0')}.png`);
if (!resume) for (const f of fs.readdirSync(dir)) if (/^f\d{3}\.png$/.test(f)) fs.unlinkSync(path.join(dir, f)); // old frames of an earlier version
const run = (c, a, o = {}) => spawnSync(c, a, { stdio: ['ignore', 'ignore', 'pipe'], encoding: 'utf8', ...o });
function blender() {
  const list = [process.env.BLENDER, 'blender', '/Applications/Blender.app/Contents/MacOS/Blender'];
  const win = 'C:/Program Files/Blender Foundation';
  if (fs.existsSync(win)) for (const d of fs.readdirSync(win)) list.push(`${win}/${d}/blender.exe`);
  return list.filter(Boolean).find(b => run(b, ['--version']).status === 0) || die('Blender not found. Get it free at blender.org, or set BLENDER to its full path.');
}
async function flat() {
  const puppeteer = require('puppeteer'), [file, q = ''] = FLAT[style].split('?');
  const b = await puppeteer.launch({ headless: true, args: ['--use-mock-keychain', '--allow-file-access-from-files'] }), p = await b.newPage();
  p.on('pageerror', e => die('Page error: ' + e.message));
  await p.goto(require('url').pathToFileURL(path.join(__dirname, file)) + `?w=${w}&h=${h}&${q}`);
  await p.waitForFunction('window.ready===true');
  for (const f of frames) {
    const d = await p.evaluate(t => { seek(t); return document.getElementById('c').toDataURL('image/png'); }, f / N * 4);
    fs.writeFileSync(name(f), Buffer.from(d.split(',')[1], 'base64'));
  }
  await b.close();
}
function solid() {
  const b = blender();
  // Blender can crash part way. "all" skips finished frames, so each try carries on from the last one.
  for (let n = 0; n < 6 && !frames.every(f => fs.existsSync(name(f))); n++)
    fs.writeFileSync(path.join(dir, 'blender.log'), run(b, ['-b', '-P', path.join(__dirname, process.env.SCENE || 'cat3d.py'), '--', dir, w, h, test ? frames.join(',') : 'all'], { env: { ...process.env, STYLE: SOLID[style] } }).stderr || '');
}
(async () => {
  if (FLAT[style]) await flat(); else solid();
  const miss = frames.filter(f => !fs.existsSync(name(f)));
  if (miss.length) die(`${miss.length} frames missing. Read ${dir}/blender.log`);
  if (test) return console.log(`Look at these 2 frames: ${dir}`);
  const input = ['-v', 'error', '-y', '-framerate', String(FPS), '-i', path.join(dir, 'f%03d.png')];
  const r = out.endsWith('.mp4')
    ? run('ffmpeg', [...input, '-vf', 'scale=trunc(iw/2)*2:trunc(ih/2)*2', '-c:v', 'libx264', '-crf', '16', '-pix_fmt', 'yuv420p', out])
    : run('ffmpeg', [...input, '-filter_complex', `scale=${w}:-1:flags=lanczos,split[a][b];[a]palettegen=256[p];[b][p]paletteuse=dither=sierra2_4a`, out]);
  if (r.status) die(r.stderr || 'FFmpeg not found.');
  console.log('Made ' + out);
})();
