// Fenêtres des courses : ajout (rapide ou détaillé), fiche article, mode « en magasin », aides, fin des courses, ranger dans le stock.
import * as A from './actions.js';
import { h, btn, openSheet, toast, field, clear, haptic } from './ui.js';
import { icon } from './icons.js';
import { S, mutate, set, setPref } from './state.js';
import { ZONES } from './stock.js';
import { norm, money } from './util.js';
import { num } from './nav.js';
import { fmtQty } from './units.js';
import { productMemo, learnProduct, learnBought } from './habits.js';
import { unitSelect } from './stock-sheets.js';
import { openReceiptScan } from './receipt-sheets.js';
import { SWAPS } from './know.js';
import { celebrate } from './theme.js';
import { rayonOf, rayonEmoji, rayonOrder, byRayon, estimate, howMuch, whereOf, pickTip, RAYON_TIP } from './shopping.js';

const kb = S.kb;
const pl = (n, w, ws = w + 's') => `${n} ${n > 1 ? ws : w}`;

// ---------- prix et petites infos d'un article ----------
// le tien (noté), sinon ce que tu as payé la dernière fois, sinon le prix moyen
export const shopPrice = x => estimate(x, kb, (productMemo(x.name) || {}).price);
export function priceTag(x) {
  const e = shopPrice(x); if (!e) return null;
  return h('span', { class: 'price' + (e.how === 'mine' ? '' : ' est'), title: e.how === 'mine' ? 'Ton prix' : e.how === 'learned' ? 'Payé la dernière fois' : 'Prix moyen' }, (e.how === 'mine' ? '' : '≈ ') + money(e.v));
}
// « pour Lasagnes et Curry » : les repas de la semaine qui en ont besoin
export function forText(x) {
  const t = (x.rids || []).map(id => S.cat.get(id)).filter(Boolean).map(r => r.t);
  return !t.length ? '' : 'pour ' + (t.length > 2 ? `${t[0]} et ${t.length - 1} autres repas` : t.join(' et '));
}
export const shopEmoji = x => { const r = rayonOf(x, kb), k = x.ing && kb.get(x.ing); return r === 'Hygiène & maison' || r === 'Boissons' && !(k && !k.custom) ? rayonEmoji(r) : k ? k.emoji : rayonEmoji(r); };
const PRICE_HOW = { mine: 'ton prix', learned: 'payé la dernière fois', avg: 'prix moyen' };

// ---------- ajout rapide : on tape, Entrée, c'est sur la liste (en magasin : directement dans le panier) ----------
export function quickAdd({ done = false, after } = {}) {
  const inp = h('input', { class: 'input', placeholder: done ? 'J’ai pris autre chose…' : 'Ajouter : lait, pain, pâtes…', 'aria-label': done ? 'Ajouter un article pris en plus' : 'Ajouter à la liste', autocomplete: 'off', enterkeyhint: 'done' });
  const sug = h('div', { class: 'chips scroll qa-sug', hidden: '' });
  const add = (raw, ing) => {
    const names = String(raw).split(',').map(x => x.trim()).filter(Boolean); if (!names.length) { inp.focus(); return; }
    const res = names.map(nm => A.addShop({ name: nm, ing: (names.length === 1 && ing) || kb.resolve(nm) || (productMemo(nm) || {}).ing || undefined, done }));
    const fresh = res.filter(r => r.result !== 'exists').length;
    haptic(10); inp.value = ''; clear(sug); sug.hidden = true;
    toast(names.length > 1 ? `${pl(fresh, 'article')} ajouté${fresh > 1 ? 's' : ''}` : res[0].result === 'exists' ? `Déjà dans ta liste : ${res[0].name}` : done ? `Dans le panier : ${res[0].name}` : `Ajouté : ${res[0].name}`);
    if (after) after();
  };
  const refresh = () => {
    clear(sug); const v = inp.value.trim(); sug.hidden = !v || v.includes(','); if (sug.hidden) return;
    const found = kb.suggest(v, 6), exact = found.find(i => norm(i.n) === norm(v));
    for (const i of found) sug.append(h('button', { type: 'button', class: 'chip', onclick: () => add(i.n, i.id) }, `${i.emoji} ${i.n}`));
    if (!exact) sug.append(h('button', { type: 'button', class: 'chip', onclick: () => add(v) }, icon('plus', 14), `« ${v} »`));   // un produit que l'appli ne connaît pas : ajouté tel quel
  };
  inp.addEventListener('input', refresh);
  inp.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); add(inp.value); } });
  const go = h('button', { type: 'button', class: 'qa-go', 'aria-label': done ? 'Mettre dans le panier' : 'Ajouter un article', title: done ? 'Mettre dans le panier' : 'Ajouter (vide : avec quantité et prix)',
    onclick: () => { if (inp.value.trim()) add(inp.value); else if (done) inp.focus(); else openAddShop(); } }, icon('plus', 22));
  return h('div', { class: 'qa' }, h('div', { class: 'qa-row' }, icon('cart', 20), inp, go), sug);
}

// ---------- ajout détaillé (quantité, unité, prix) ----------
function openAddShop(prefill = '') {
  const nameIn = h('input', { class: 'input', placeholder: 'Ex. lait, pain, courgettes…', autocomplete: 'off', value: prefill });
  const qty = h('input', { class: 'input', inputmode: 'decimal', placeholder: 'Facultatif' }); const unit = unitSelect('pièce');
  const price = h('input', { class: 'input', inputmode: 'decimal', placeholder: 'Facultatif', 'aria-label': 'Prix en euros' });
  const sugg = h('div', { class: 'chips scroll' }); const hint = h('span', { class: 'hint' }, 'Astuce : sépare par des virgules pour en ajouter plusieurs d’un coup.');
  let ingId = null, unitTouched = false; unit.addEventListener('change', () => { unitTouched = true; showEst(); });
  // le prix moyen s'affiche dans la case tant que tu n'as rien tapé
  const showEst = () => {
    const nm = nameIn.value.trim(); if (!nm || nm.includes(',')) { price.placeholder = 'Facultatif'; return; }
    const e = estimate({ name: nm, ing: ingId || kb.resolve(nm), qty: num(qty.value) > 0 ? num(qty.value) : null, unit: unit.value }, kb, (productMemo(nm) || {}).price);
    price.placeholder = e ? `≈ ${money(e.v).replace(' €', '')} (${PRICE_HOW[e.how]})` : 'Facultatif';
  };
  const pick = i => { ingId = i.id; nameIn.value = i.n; if (!unitTouched) unit.value = i.u; clear(sugg); showEst(); qty.focus(); };
  const refresh = () => {
    clear(sugg); const multi = nameIn.value.includes(','); if (multi) { ingId = null; showEst(); return; }
    const v = norm(nameIn.value); const exact = kb.list.find(i => norm(i.n) === v || i.al.some(a => norm(a) === v));
    ingId = exact ? exact.id : null; if (exact && !unitTouched) unit.value = exact.u;
    const m = productMemo(nameIn.value); if (m && m.unit && !unitTouched) unit.value = m.unit;
    for (const i of kb.suggest(nameIn.value, 6)) sugg.append(h('button', { type: 'button', class: 'chip' + (exact && i.id === exact.id ? ' on' : ''), onclick: () => pick(i) }, i.emoji + ' ' + i.n));
    showEst();
  };
  nameIn.addEventListener('input', refresh); qty.addEventListener('input', showEst);
  const submit = () => {
    const raw = nameIn.value.trim(); if (!raw) { toast('Indique un article'); nameIn.focus(); return; }
    const names = raw.split(',').map(x => x.trim()).filter(Boolean);
    if (names.length > 1) { let n = 0; for (const nm of names) { const r = A.addShop({ name: nm, ing: kb.resolve(nm) || undefined }); if (r.result !== 'exists') n++; } haptic(10); toast(`${pl(n, 'article')} ajouté${n > 1 ? 's' : ''}`); s.close(); return; }
    const q = num(qty.value), p = num(price.value); if (price.value.trim() && !(p >= 0)) { toast('Prix invalide'); price.focus(); return; }
    const rid = ingId || kb.resolve(raw); const u = rid && !unitTouched && !ingId ? kb.get(rid).u : unit.value;
    const res = A.addShop({ name: raw, ing: rid || (productMemo(raw) || {}).ing || undefined, qty: q > 0 ? q : null, unit: u, price: p > 0 ? p : null }); if (p > 0) learnProduct(raw, { price: p });
    haptic(10); toast(res.result === 'exists' ? `Déjà dans ta liste : ${raw}` : res.result === 'merged' ? `Quantité mise à jour : ${raw}` : `Ajouté à la liste : ${raw}`); s.close();
  };
  const s = openSheet({ title: 'Ajouter à la liste', content: h('div', { class: 'form' }, h('div', { class: 'field' }, h('span', { class: 'lab' }, 'Article'), nameIn, hint), sugg,
    h('div', { class: 'row gap' }, h('div', { class: 'grow' }, field('Quantité', qty)), h('div', { class: 'grow' }, field('Unité', unit))), field('Prix (€)', price, 'Sans prix, l’appli met un prix moyen.')),
    footer: btn('Ajouter', { class: 'btn primary block', onclick: submit }) });
  nameIn.addEventListener('keydown', e => { if (e.key === 'Enter') { e.preventDefault(); submit(); } });
  if (prefill) refresh(); setTimeout(() => nameIn.focus(), 300);
}

// ---------- fiche d'un article de la liste ----------
export function openShopItem(id) {
  const it = S.data.shop.find(x => x.id === id); if (!it) return;
  const nameIn = h('input', { class: 'input', value: it.name, 'aria-label': 'Nom' });
  const qty = h('input', { class: 'input', inputmode: 'decimal', value: it.qty ?? '', placeholder: 'Facultatif' }); const unit = unitSelect(it.unit);
  const est = estimate({ ...it, price: null }, kb, (productMemo(it.name) || {}).price);
  const price = h('input', { class: 'input', inputmode: 'decimal', value: it.price != null ? String(it.price).replace('.', ',') : '', placeholder: est ? `≈ ${money(est.v).replace(' €', '')} (${PRICE_HOW[est.how]})` : 'Facultatif', 'aria-label': 'Prix en euros' });
  const info = [whereOf(it, kb) && ['📍', whereOf(it, kb)], forText(it) && ['🍽️', forText(it).replace(/^./, c => c.toUpperCase())]].filter(Boolean);
  const s = openSheet({ title: it.name, size: 'small', content: h('div', { class: 'form' }, info.length ? h('ul', { class: 'help-rows' }, info.map(([e, t]) => h('li', null, h('span', { class: 'e' }, e), h('span', null, t)))) : null,
    field('Article', nameIn), h('div', { class: 'row gap' }, h('div', { class: 'grow' }, field('Quantité', qty)), h('div', { class: 'grow' }, field('Unité', unit))), field('Prix (€)', price, 'Le prix que tu as vu en magasin, si tu veux être précis.'),
    btn('Supprimer de la liste', { class: 'btn link danger-text', onclick: () => { mutate('shop', l => l.filter(x => x.id !== id)); s.close(); toast('Article supprimé', { undo: () => mutate('shop', l => [...l, it]) }); } })),
    footer: btn('Enregistrer', { class: 'btn primary block', onclick: () => {
      const q = num(qty.value), p = num(price.value), nm = nameIn.value.trim() || it.name; if (price.value.trim() && !(p >= 0)) { toast('Prix invalide'); price.focus(); return; }
      if (p > 0 && p !== it.price) learnProduct(nm, { price: p });
      mutate('shop', l => l.map(x => x.id === id ? { ...x, name: nm, qty: q > 0 ? q : null, unit: unit.value, price: p > 0 ? Math.round(p * 100) / 100 : null } : x)); s.close(); } }) });
}

// ---------- mode « en magasin » ----------
// la liste rangée dans l'ordre de ton magasin ; un toucher = dans le panier ; l'écran reste allumé
const setShop = (id, patch) => mutate('shop', l => l.map(x => x.id === id ? { ...x, ...patch } : x));
export function openShopMode() {
  const L = () => S.data.shop;
  // nouvelle sortie (rien dans le panier) : les « pas trouvé » de la dernière fois redeviennent des articles normaux
  if (!L().some(x => x.done) && L().some(x => x.miss)) mutate('shop', l => l.map(x => x.miss ? { ...x, miss: false } : x));
  let wake = null, cheered = false;
  const lock = async () => { try { if ('wakeLock' in navigator && !wake) { wake = await navigator.wakeLock.request('screen'); wake.addEventListener('release', () => { wake = null; }); } } catch {} };
  const vis = () => { if (document.visibilityState === 'visible') lock(); };
  lock(); document.addEventListener('visibilitychange', vis);
  const box = h('div', { class: 'smode' });
  const take = (x, el) => { haptic(14); if (el) el.classList.add('taking'); setTimeout(() => { setShop(x.id, { done: true, miss: false }); draw(); }, el ? 160 : 0); };
  const putBack = x => { haptic(8); setShop(x.id, { done: false }); draw(); };
  const row = x => {
    const hm = howMuch(x, kb), qty = x.qty ? fmtQty(x.qty, x.unit) : '';
    const where = whereOf(x, kb, true).replace(/^Fruits et légumes, (.)/, (m, c) => c.toUpperCase());   // le rayon est déjà écrit au-dessus
    const sub = [qty && hm ? `${qty}, ${hm[0].toLowerCase() + hm.slice(1)}` : qty || hm, where].filter(Boolean);
    const el = h('div', { class: 'sm-item' });
    el.append(h('button', { type: 'button', class: 'sm-hit', role: 'checkbox', 'aria-checked': 'false', 'aria-label': `${x.name} : dans le panier`, onclick: () => take(x, el) },
      h('span', { class: 'cb' }), h('span', { class: 'sm-e', 'aria-hidden': 'true' }, shopEmoji(x)),
      h('span', { class: 'grow sm-txt' }, h('span', { class: 't' }, x.name), sub.map(t => h('span', { class: 'sm-sub' }, t))), priceTag(x)),
    h('button', { type: 'button', class: 'icon-btn sm-info', 'aria-label': `Aide : ${x.name}`, onclick: () => openShopHelp(x.id, draw) }, icon('info', 20)));
    return el;
  };
  function draw() {
    const list = L(), todo = list.filter(x => !x.done && !x.miss), miss = list.filter(x => !x.done && x.miss), got = list.filter(x => x.done), n = list.length;
    const cart = got.reduce((a, x) => a + ((shopPrice(x) || {}).v || 0), 0), left = todo.reduce((a, x) => a + ((shopPrice(x) || {}).v || 0), 0);
    clear(box);
    box.append(h('div', { class: 'sm-top' },
      h('div', { class: 'sm-count' }, h('b', null, String(got.length)), ` sur ${n} dans le panier`), h('span', { class: 'muted sm' }, got.length ? `≈ ${money(cart)}` : `≈ ${money(left)} au total`)),
    h('div', { class: 'bar sm-bar', role: 'progressbar', 'aria-valuemin': '0', 'aria-valuemax': String(n), 'aria-valuenow': String(got.length), 'aria-label': 'Articles dans le panier' }, h('i', { style: { width: (n ? got.length / n * 100 : 0) + '%' } })));
    if (!got.length && todo.length) box.append(h('p', { class: 'faint sm sm-hint' }, 'Touche un article quand il est dans ton panier. ⓘ : où le trouver, combien en prendre, par quoi le remplacer.'));
    if (!todo.length && got.length) {
      box.append(h('div', { class: 'sm-done' }, h('span', { class: 'em', 'aria-hidden': 'true' }, miss.length ? '🧺' : '🎉'), h('strong', null, miss.length ? 'Tout le reste est dans le panier' : 'Tout est dans le panier !'),
        btn('Terminer les courses', { class: 'btn primary', onclick: () => finish() }, 'check')));
      if (!cheered && !miss.length) { cheered = true; haptic(30); try { celebrate(); } catch {} }
    }
    byRayon(todo, kb, S.data.prefs.aisles).forEach(([ray, items], i) => box.append(h('section', { class: 'sm-ray' + (i === 0 ? ' now' : '') },
      h('h3', { class: 'group-title' }, `${rayonEmoji(ray)} ${ray}`, h('span', { class: 'n' }, String(items.length)), i === 0 ? h('span', { class: 'sm-now' }, 'Rayon suivant') : null),
      RAYON_TIP[ray] ? h('p', { class: 'faint sm sm-tip' }, RAYON_TIP[ray]) : null, h('div', { class: 'list' }, items.map(row)))));
    if (miss.length) box.append(h('section', { class: 'sm-ray' }, h('h3', { class: 'group-title' }, '🔎 Pas trouvé', h('span', { class: 'n' }, String(miss.length))),
      h('p', { class: 'faint sm sm-tip' }, 'Ils restent sur ta liste pour la prochaine fois.'),
      h('div', { class: 'list' }, miss.map(x => h('div', { class: 'shop-item miss' }, h('span', { class: 'sm-e', 'aria-hidden': 'true' }, shopEmoji(x)),
        h('button', { type: 'button', class: 'grow txt', onclick: () => openShopHelp(x.id, draw) }, h('span', { class: 't block' }, x.name), h('span', { class: 'muted sm' }, swapNames(x) ? `Essaie : ${swapNames(x)}` : 'Touche pour les aides')),
        btn('Trouvé', { class: 'btn tonal sm', 'aria-label': `${x.name} : trouvé finalement`, onclick: () => take(x) }))))));
    if (got.length) box.append(h('section', { class: 'sm-ray sm-got' }, h('h3', { class: 'group-title' }, '🧺 Dans le panier', h('span', { class: 'n' }, String(got.length))),
      h('div', { class: 'list' }, got.map(x => h('div', { class: 'shop-item done' }, h('button', { type: 'button', class: 'cb on', role: 'checkbox', 'aria-checked': 'true', 'aria-label': `Remettre ${x.name} dans la liste`, onclick: () => putBack(x) }, icon('check', 16)),
        h('span', { class: 'grow t' }, x.name), priceTag(x))))));
  }
  const finish = () => { if (!L().some(x => x.done)) { s.close(); return; } s.close(); setTimeout(openShopFinish, 260); };
  const extra = h('div', { class: 'sm-extra' }, quickAdd({ done: true, after: draw }),
    btn('Ordre des rayons de mon magasin', { class: 'btn link', onclick: () => openAisleOrder(draw) }, 'swap'));
  const s = openSheet({ title: 'En magasin', size: 'full sm-sheet', content: h('div', { class: 'stack' }, box, extra),
    footer: btn('Terminer les courses', { class: 'btn primary block big', onclick: finish }, 'check'),
    onClose: () => { document.removeEventListener('visibilitychange', vis); try { wake && wake.release(); } catch {} wake = null; } });
  draw(); return s;
}
// par quoi le remplacer s'il n'y en a plus : d'abord les remplaçants de cuisine, puis la même famille (volailles, fromages…)
function swapIds(x) { const k = x.ing && kb.get(x.ing); if (!k || k.custom) return []; return [...new Set([...((SWAPS[k.id] || [])[0] || []), ...kb.subsOf(k.id)])].filter(id => id !== k.id && kb.get(id)).slice(0, 4); }
const swapNames = x => swapIds(x).slice(0, 2).map(id => kb.get(id).n.toLowerCase()).join(' ou ');

// ---------- aides sur un article (en magasin ou depuis la liste) ----------
function openShopHelp(id, after) {
  const x = S.data.shop.find(y => y.id === id); if (!x) return;
  const k = x.ing && kb.get(x.ing), e = shopPrice(x), hm = howMuch(x, kb), where = whereOf(x, kb) || rayonOf(x, kb), tip = pickTip(x, kb), why = forText(x);
  const home = k ? S.data.stock.filter(s => s.ing === x.ing) : [];
  const tipSwap = k && SWAPS[k.id] && SWAPS[k.id][1];
  const rows = [
    ['📍', 'Où', where],
    x.qty || hm ? ['⚖️', 'Combien', [x.qty ? fmtQty(x.qty, x.unit) : null, hm].filter(Boolean).join(' : ')] : null,
    e ? ['💶', 'Prix', `≈ ${money(e.v)} (${PRICE_HOW[e.how]})`] : null,
    why ? ['🍽️', 'Pour', why.replace(/^pour /, '')] : null,
    home.length ? ['🏠', 'Déjà chez toi', home.map(s => `${fmtQty(s.qty, s.unit)} (${(ZONES.find(z => z.id === s.zone) || { label: s.zone }).label.toLowerCase()})`).join(', ')] : null,
    tip ? ['✅', 'Bien choisir', tip] : null,
  ].filter(Boolean);
  const subs = swapIds(x);
  const done = () => { s.close(); if (after) after(); };
  const content = h('div', { class: 'stack' },
    h('ul', { class: 'help-rows' }, rows.map(([em, lab, t]) => h('li', null, h('span', { class: 'e', 'aria-hidden': 'true' }, em), h('span', null, h('b', null, lab + ' : '), t)))),
    subs.length || tipSwap ? h('div', { class: 'stack sm-swap' }, h('h3', { class: 'group-title' }, '🔁 Il n’y en a plus ?'), tipSwap ? h('p', { class: 'muted sm' }, tipSwap) : null,
      subs.length ? h('div', { class: 'chips wrap' }, subs.map(sid => { const o = kb.get(sid); return h('button', { type: 'button', class: 'chip', 'aria-label': `Remplacer par ${o.n}`, onclick: () => {
        setShop(x.id, { name: o.n, ing: o.id, qty: null, unit: o.u, price: null, miss: false }); toast(`Remplacé par : ${o.n}`); done(); } }, `${o.emoji} ${o.n}`); })) : null) : null);
  const s = openSheet({ title: `${shopEmoji(x)} ${x.name}`, size: 'small', content,
    footer: x.done ? btn('Remettre dans la liste', { class: 'btn soft block', onclick: () => { setShop(x.id, { done: false }); done(); } }, 'undo')
      : h('div', { class: 'row gap help-foot' }, btn('Pas trouvé', { class: 'btn ghost grow', onclick: () => { setShop(x.id, { miss: true }); haptic(8); toast(`${x.name} : reste sur ta liste`); done(); } }),
        btn('Dans le panier', { class: 'btn primary grow', onclick: () => { setShop(x.id, { done: true, miss: false }); haptic(14); done(); } })) });
}

// ---------- fin des courses ----------
// sans ranger : ce que tu as pris quitte la liste (l'appli retient quand même tes habitudes et tes prix), le reste y reste
export function endShopping() {
  const old = S.data.shop.slice(), got = old.filter(x => x.done); if (!got.length) return;
  learnBought(got.map(x => ({ name: x.name, ing: x.ing, qty: x.qty, unit: x.unit, price: x.price })));
  mutate('shop', l => l.filter(x => !x.done)); haptic(14);
  toast(`Courses terminées : ${pl(got.length, 'article')} retiré${got.length > 1 ? 's' : ''} de la liste`, { undo: () => set('shop', old) });
}
// deux façons de finir : tu ranges toi-même, ou l'appli range tout ; ton dernier choix passe en premier la fois suivante
export function openShopFinish() {
  const list = S.data.shop, got = list.filter(x => x.done), miss = list.filter(x => !x.done && x.miss), left = list.filter(x => !x.done && !x.miss);
  if (!got.length) return;
  const cart = got.reduce((a, x) => a + ((shopPrice(x) || {}).v || 0), 0);
  const names = l => l.slice(0, 3).map(x => x.name.toLowerCase()).join(', ') + (l.length > 3 ? ` et ${pl(l.length - 3, 'autre')}` : '');
  const first = S.data.prefs.shopEnd === 'manual' ? 'manual' : 'stock';
  const opt = (key, title, sub, ic, go) => h('button', { type: 'button', class: 'end-opt' + (key === first ? ' main' : ''), onclick: () => { setPref({ shopEnd: key }); s.close(); setTimeout(go, 260); } },
    icon(ic, 22), h('span', { class: 'grow' }, h('b', null, title), h('span', null, sub)));
  const stockOpt = opt('stock', 'Ranger dans mon stock', 'L’appli range tout pour toi, avec les dates', 'box', () => openShopToStock(S.data.shop.filter(x => x.done)));
  const manualOpt = opt('manual', 'Terminer sans ranger', 'Tu ranges toi-même : ce que tu as pris quitte la liste', 'check', endShopping);
  const s = openSheet({ title: 'Courses terminées', size: 'small', content: h('div', { class: 'finish' }, h('div', { class: 'em', 'aria-hidden': 'true' }, '🧺'),
    h('p', { class: 'strong' }, `${pl(got.length, 'article')} dans le panier, environ ${money(cart).replace(' €', '\u00a0€')}`),
    miss.length ? h('p', { class: 'muted' }, `Pas trouvé : ${names(miss)}. ${miss.length > 1 ? 'Ils restent' : 'Il reste'} sur ta liste.`) : null,
    left.length ? h('p', { class: 'muted' }, `Pas pris : ${names(left)}. ${left.length > 1 ? 'Ils restent' : 'Il reste'} sur ta liste.`) : null),
  footer: h('div', { class: 'stack' }, ...(first === 'manual' ? [manualOpt, stockOpt] : [stockOpt, manualOpt]),
    btn('Ou scanner le ticket (vrais prix)', { class: 'btn link', onclick: () => { s.close(); setTimeout(openReceiptScan, 260); } }, 'receipt')) });
}

// ---------- ordre des rayons de ton magasin ----------
function openAisleOrder(after) {
  let order = rayonOrder(S.data.prefs.aisles);
  const box = h('div', { class: 'list aisle-list' });
  const move = (i, d) => { const o = order.slice(); [o[i], o[i + d]] = [o[i + d], o[i]]; order = o; haptic(6); draw(); };
  const draw = () => { clear(box); order.forEach((r, i) => box.append(h('div', { class: 'item static' }, h('span', { class: 'bullet', 'aria-hidden': 'true' }, rayonEmoji(r)), h('span', { class: 'grow t' }, r),
    h('button', { type: 'button', class: 'icon-btn', 'aria-label': `Monter ${r}`, disabled: i === 0, onclick: () => move(i, -1) }, icon('up', 20)),
    h('button', { type: 'button', class: 'icon-btn', 'aria-label': `Descendre ${r}`, disabled: i === order.length - 1, onclick: () => move(i, 1) }, icon('down', 20))))); };
  draw();
  const s = openSheet({ title: 'Ordre des rayons', size: 'tall', content: h('div', { class: 'stack' }, h('p', { class: 'muted' }, 'Range les rayons dans l’ordre où tu passes dans ton magasin : la liste suivra ce chemin.'), box,
    btn('Remettre l’ordre habituel', { class: 'btn link', onclick: () => { order = rayonOrder(); draw(); } })),
  footer: btn('Enregistrer', { class: 'btn primary block', onclick: () => { setPref({ aisles: order }); toast('Ordre des rayons enregistré'); s.close(); if (after) after(); } }) });
}

// ---------- ranger les achats dans le stock ----------
// ce qui n'est pas à manger (lessive, papier toilette…) n'entre pas dans le stock : il quitte juste la liste
const notFood = it => rayonOf(it, kb) === 'Hygiène & maison';
export function openShopToStock(all) {
  if (!all.length) return;
  const items = all.filter(x => !notFood(x)), other = all.filter(notFood);
  const dropOther = () => { if (!other.length) return; const ids = new Set(other.map(x => x.id)); learnBought(other.map(x => ({ name: x.name, ing: x.ing, qty: x.qty, unit: x.unit, price: x.price }))); mutate('shop', l => l.filter(x => !ids.has(x.id))); };
  if (!items.length) { dropOther(); toast(`${pl(other.length, 'article')} retiré${other.length > 1 ? 's' : ''} de la liste (pas à manger, pas de stock)`); return; }
  const rows = items.map(it => {
    const k = it.ing && kb.get(it.ing); const zone = rayonOf(it, kb) === 'Surgelés' ? 'congelateur' : k ? k.zone : 'frigo';
    const o = { it, qty: h('input', { class: 'input sm', inputmode: 'decimal', value: it.qty ?? 1, 'aria-label': 'Quantité ' + it.name }), unit: unitSelect(it.unit), zone: h('select', { class: 'input', 'aria-label': 'Zone ' + it.name }, ZONES.map(z => h('option', { value: z.id, selected: z.id === zone }, z.emoji + ' ' + z.label))), exp: h('input', { type: 'date', class: 'input', value: A.suggestExpiry(it.ing, zone) || '', 'aria-label': 'Date limite ' + it.name }) };
    o.zone.addEventListener('change', () => { o.exp.value = A.suggestExpiry(it.ing, o.zone.value) || ''; });
    return o;
  });
  const body = h('div', { class: 'form' }, h('p', { class: 'muted' }, 'Vérifie les quantités, la zone et les dates (estimées : regarde l’emballage).'),
    other.length ? h('p', { class: 'faint sm' }, `${other.map(x => x.name).join(', ')} : retiré${other.length > 1 ? 's' : ''} de la liste, sans aller dans le stock (pas à manger).`) : null,
    rows.map(o => h('div', { class: 'cardlet' }, h('div', { class: 'strong' }, (o.it.ing && kb.get(o.it.ing) ? kb.get(o.it.ing).emoji + ' ' : '') + o.it.name), h('div', { class: 'row gap' }, h('div', { style: { flex: '1' } }, o.qty), h('div', { style: { flex: '1.4' } }, o.unit)), h('div', { class: 'row gap' }, h('div', { class: 'grow' }, o.zone), h('div', { class: 'grow' }, o.exp)))));
  const s = openSheet({ title: `Ranger ${pl(items.length, 'produit')}`, size: 'tall', content: body,
    footer: btn('Ranger dans le stock', { class: 'btn primary block', onclick: () => {
      const entries = []; for (const o of rows) { const q = num(o.qty.value); if (!(q > 0)) { toast(`Quantité invalide pour ${o.it.name}`); o.qty.focus(); return; } entries.push({ item: o.it, qty: q, unit: o.unit.value, zone: o.zone.value, expiry: o.exp.value || null }); }
      A.shopToStock(entries); dropOther(); haptic(20); toast(`${pl(entries.length, 'produit')} rangé${entries.length > 1 ? 's' : ''} dans le stock`); s.close(); } }) });
}
