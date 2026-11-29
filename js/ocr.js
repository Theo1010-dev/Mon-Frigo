// Lecture de la photo d'un ticket (Tesseract, chargé seulement au premier scan, puis gardé en mémoire).
import { asset, VERSION } from './state.js';

const abs = f => new URL(asset(f), location.href).href;
let libPromise = null;
function loadLib() {
  if (window.Tesseract) return Promise.resolve(window.Tesseract);
  return libPromise = libPromise || new Promise((res, rej) => {
    const s = document.createElement('script'); s.src = abs('ocr-lib.js') + '?v=' + VERSION;
    s.onload = () => res(window.Tesseract); s.onerror = () => { libPromise = null; rej(new Error('Le module de lecture ne s’est pas chargé. Il faut internet la toute première fois.')); };
    document.head.append(s);
  });
}
// photo -> image nette en niveaux de gris : on recadre sur le ticket (le papier clair), on le met à une bonne taille
// pour la lecture (≈ 1600 px de large, même pris de loin), et on efface l'ombre du téléphone et les dégradés de lumière.
const canvas = (w, h) => { const c = document.createElement('canvas'); c.width = w; c.height = h; return [c, c.getContext('2d', { willReadFrequently: true })]; };
const grayOf = (p, i) => 0.299 * p[i] + 0.587 * p[i + 1] + 0.114 * p[i + 2];
function otsu(g) {
  const hist = new Array(256).fill(0); for (const v of g) hist[v | 0]++;
  let sum = 0; for (let i = 0; i < 256; i++) sum += i * hist[i];
  let sB = 0, wB = 0, best = 0, t = 128;
  for (let i = 0; i < 256; i++) { wB += hist[i]; if (!wB) continue; const wF = g.length - wB; if (!wF) break; sB += i * hist[i]; const d = sB / wB - (sum - sB) / wF, v = wB * wF * d * d; if (v > best) { best = v; t = i; } }
  return t;
}
// la plus longue suite de valeurs au-dessus du seuil (tolère des trous de 3 au plus)
function run(frac, min) {
  let best = [0, frac.length - 1], bestLen = -1, cur = -1, last = -1;
  for (let i = 0; i < frac.length; i++) {
    if (frac[i] < min) { if (cur >= 0 && i - last > 3) { if (last - cur > bestLen) { bestLen = last - cur; best = [cur, last]; } cur = -1; } continue; }
    if (cur < 0) cur = i; last = i;
  }
  if (cur >= 0 && last - cur > bestLen) best = [cur, last];
  return best;
}
// cadre du ticket dans la photo (en fractions), ou toute la photo si on ne le trouve pas clairement
function findPaper(g, w, h) {
  const t = otsu(g); let bright = 0; for (const v of g) if (v > t) bright++;
  if (bright > 0.85 * g.length || bright < 0.04 * g.length) return [0, 0, 1, 1];
  const col = new Array(w).fill(0), row = new Array(h).fill(0);
  for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) if (g[y * w + x] > t) { col[x]++; row[y]++; }
  const cm = Math.max(...col), rm = Math.max(...row);
  const [x0, x1] = run(col.map(v => v / cm), 0.35), [y0, y1] = run(row.map(v => v / rm), 0.35);
  const mx = 0.03 * w, my = 0.03 * h;
  const box = [Math.max(0, x0 - mx) / w, Math.max(0, y0 - my) / h, Math.min(w, x1 + 1 + mx) / w, Math.min(h, y1 + 1 + my) / h];
  return (box[2] - box[0]) * (box[3] - box[1]) < 0.03 ? [0, 0, 1, 1] : box;
}
async function prepare(file) {
  // très grandes photos (50 Mpx) : si le téléphone n'arrive pas à les ouvrir en entier, on les ouvre réduites
  let bmp; try { bmp = await createImageBitmap(file); } catch { bmp = await createImageBitmap(file, { resizeWidth: 3000, resizeQuality: 'high' }); }
  // 1) où est le ticket ? (sur une petite copie)
  const sw = 320, sh = Math.max(1, Math.round(bmp.height * sw / bmp.width)), [, sx] = canvas(sw, sh); sx.drawImage(bmp, 0, 0, sw, sh);
  const sp = sx.getImageData(0, 0, sw, sh).data, g = new Uint8Array(sw * sh); for (let i = 0; i < g.length; i++) g[i] = grayOf(sp, i * 4);
  const [fx0, fy0, fx1, fy1] = findPaper(g, sw, sh);
  const cx = fx0 * bmp.width, cy = fy0 * bmp.height, cw = (fx1 - fx0) * bmp.width, ch = (fy1 - fy0) * bmp.height;
  // 2) recadrage à la bonne taille : ≈ 1600 px de large (le texte d'un ticket est petit), sans dépasser 7 millions de pixels
  let scale = Math.min(3, 1600 / cw); if (cw * ch * scale * scale > 7e6) scale = Math.sqrt(7e6 / (cw * ch));
  const W = Math.max(1, Math.round(cw * scale)), H = Math.max(1, Math.round(ch * scale)), [c, x] = canvas(W, H);
  x.imageSmoothingQuality = 'high'; x.drawImage(bmp, cx, cy, cw, ch, 0, 0, W, H); try { bmp.close(); } catch {}
  // 3) fond lissé (lumière, ombre) : l'image réduite puis agrandie
  const bw = Math.max(1, Math.round(W / 28)), bh = Math.max(1, Math.round(H / 28)), [bc, bx] = canvas(bw, bh); bx.imageSmoothingQuality = 'high'; bx.drawImage(c, 0, 0, bw, bh);
  const [, lx] = canvas(W, H); lx.imageSmoothingQuality = 'high'; lx.drawImage(bc, 0, 0, W, H);
  const d = x.getImageData(0, 0, W, H), p = d.data, bg = lx.getImageData(0, 0, W, H).data;
  // 4) gris divisé par le fond (l'ombre disparaît), puis contraste étiré sur les 1 % / 99 %
  const hist = new Uint32Array(256);
  for (let i = 0; i < p.length; i += 4) { const v = Math.min(255, 240 * grayOf(p, i) / Math.max(24, grayOf(bg, i))) | 0; p[i] = v; hist[v]++; }
  const n = p.length / 4; let lo = 0, hi = 255, acc = 0;
  for (let i = 0; i < 256; i++) { acc += hist[i]; if (acc >= n * 0.01) { lo = i; break; } }
  acc = 0; for (let i = 255; i >= 0; i--) { acc += hist[i]; if (acc >= n * 0.01) { hi = i; break; } }
  const k = 255 / Math.max(1, hi - lo);
  for (let i = 0; i < p.length; i += 4) { const v = Math.max(0, Math.min(255, (p[i] - lo) * k)); p[i] = p[i + 1] = p[i + 2] = v; }
  x.putImageData(d, 0, 0); return c;
}
export async function readReceiptImage(file, onProgress = () => {}) {
  onProgress(0.02, 'Préparation…');
  const T = await loadLib(); const img = await prepare(file);
  onProgress(0.08, 'Chargement du lecteur…');
  const worker = await T.createWorker('fra', 1, {
    workerPath: abs('ocr-worker.js'), corePath: new URL(asset('x'), location.href).href.replace(/x$/, ''), langPath: new URL(asset('x'), location.href).href.replace(/x$/, ''), gzip: true,
    logger: m => { if (m.status === 'recognizing text') onProgress(0.15 + m.progress * 0.85, 'Lecture du ticket…'); },
  });
  try { await worker.setParameters({ tessedit_pageseg_mode: '6', preserve_interword_spaces: '1' }); const { data } = await worker.recognize(img); return data.text; }
  finally { await worker.terminate(); }
}
