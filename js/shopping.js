// Courses : rayons du magasin, prix estimés et petites aides en magasin. Sans DOM (testé dans tests/logic.test.mjs).
import { norm } from './util.js';
import { toGrams, fromGrams, fmtQty, canonUnit } from './units.js';
import { TYPES, guessType } from './types.js';

// ---------- rayons, dans l'ordre d'un magasin (surgelés à la fin : ils restent froids jusqu'à la maison) ----------
const RAYONS = [['Fruits & légumes', '🥕'], ['Boulangerie', '🥖'], ['Viandes & poissons', '🥩'], ['Crèmerie & œufs', '🧀'], ['Épicerie', '🥫'], ['Condiments & épices', '🧂'],
  ['Boissons', '🥤'], ['Hygiène & maison', '🧴'], ['Divers', '🛍️'], ['Surgelés', '❄️']];
const EMO = Object.fromEntries(RAYONS);
export const rayonEmoji = r => EMO[r] || '🛍️';
// l'ordre de TON magasin (réglable dans le mode courses) ; un rayon qu'il ne connaît pas encore va à la fin
export function rayonOrder(pref) {
  const all = RAYONS.map(r => r[0]), p = (Array.isArray(pref) ? pref : []).filter((x, i, a) => all.includes(x) && a.indexOf(x) === i);
  return [...p, ...all.filter(x => !p.includes(x))];
}
const HYG = ['lessive', 'adoucissant', 'vaisselle', 'eponge', 'sopalin', 'essuie tout', 'papier toilette', 'papier wc', 'mouchoir', 'poubelle', 'javel', 'nettoyant', 'desinfectant', 'savon', 'gel douche',
  'shampo', 'dentifrice', 'brosse a dent', 'deodorant', 'coton', 'rasoir', 'mousse a raser', 'couche', 'lingette', 'serviette hygienique', 'tampon', 'film alimentaire', 'papier alu', 'papier aluminium',
  'papier cuisson', 'allumette', 'bougie', 'ampoule', ' piles ', 'desodorisant', 'creme solaire', 'creme hydratante', 'gel hydroalcoolique', 'pansement', 'croquette', 'litiere', 'sac congelation'];
const DRINK = new Set(['eau', 'jus-fruits', 'vin-rouge', 'vin-blanc']), BREAKFAST = new Set(['cafe', 'the']);
const hygiene = name => { const n = ' ' + norm(name) + ' '; return HYG.some(w => n.includes(w)); };
// le rayon d'un article : « petits pois surgelés » au rayon surgelés, la lessive avec l'entretien, l'eau avec les boissons…
export function rayonOf(it, kb) {
  const n = ' ' + norm(it.name || '') + ' ';
  if (/surgel|congel/.test(n) && !/sac/.test(n)) return 'Surgelés';
  if (hygiene(it.name || '')) return 'Hygiène & maison';
  const k = it.ing && kb.get(it.ing);
  if (k && !k.custom) return DRINK.has(k.id) ? 'Boissons' : BREAKFAST.has(k.id) ? 'Épicerie' : (EMO[k.cat] ? k.cat : 'Divers');
  const ty = (k && k.type) || guessType(it.name || '');
  if (ty === 'boisson') return 'Boissons';
  const c = (TYPES[ty] || TYPES.autre).cat; return EMO[c] ? c : 'Divers';
}

// ---------- prix ----------
// prix moyen d'un produit inconnu (un paquet, une barquette…) selon son type
const TYPE_PRICE = { fromage: 3, 'fromage-frais': 2.2, charcuterie: 3.2, viande: 6, poisson: 6, legume: 1.8, fruit: 2.4, feculent: 1.6, sauce: 2.2, sucre: 2.6, boisson: 2.2, autre: 3 };
const ROLE_PACK = { spice: 2, condiment: 2.2, herb: 1.3, sauce: 2, acid: 1.5, sweet: 2.6, other: 2.5 };
// au poids ou à la pièce (on paie ce qu'on prend : fruits, légumes, viande, poisson) ; le reste s'achète en paquets entiers
const PACKED = new Set(['lardons', 'jambon', 'jambon-cru', 'chorizo', 'saucisson', 'saucisses', 'merguez', 'saumon-fume', 'surimi', 'crevettes', 'boeuf-hache']);
const loose = k => (k.cat === 'Fruits & légumes' || k.cat === 'Viandes & poissons') && !PACKED.has(k.id);
const PACK_UNITS = new Set(['pot', 'paquet', 'bouteille', 'boîte', 'sachet', 'bouquet', 'pièce', 'tranche', 'portion']);
const costOf = (k, q, u) => { if (!k || !(k.price > 0) || !(q > 0)) return null; const g = toGrams(k, q, u); return g == null ? null : g / 1000 * k.price; };
// le format qu'on trouve en magasin (« 500 g », « 1 l », « 6 pièces ») et son prix moyen
function packOf(k) { return k && Array.isArray(k.buy) && k.buy[0] > 0 ? { qty: k.buy[0], unit: canonUnit(k.buy[1]) } : null; }
function packPrice(k) { if (!k) return null; const b = packOf(k), c = b && costOf(k, b.qty, b.unit); return c != null ? c : ROLE_PACK[k.role] ?? 2.2; }
const r10 = v => Math.max(0.1, Math.round(v * 10) / 10);
// prix d'un article : le tien (noté), sinon celui que tu as payé la dernière fois (ticket, saisie), sinon le prix moyen.
// how = 'mine' | 'learned' | 'avg' ; null si on ne sait vraiment pas
export function estimate(it, kb, learned = null) {
  if (it.price > 0) return { v: it.price, how: 'mine' };
  if (learned > 0) return { v: learned, how: 'learned' };
  const k = it.ing && kb.get(it.ing), q = it.qty > 0 ? it.qty : null, u = canonUnit(it.unit);
  if (k && !k.custom && k.price > 0) {
    const b = packOf(k), pp = packPrice(k);
    if (!q) return pp != null ? { v: r10(pp), how: 'avg' } : null;
    // au poids ou à la pièce ; l'ail se prend par tête entière, les herbes par bouquet
    if (loose(k)) { const c = costOf(k, q, u); if (c != null) return { v: r10(b && u === b.unit && !['pièce', 'g', 'kg'].includes(u) ? Math.max(c, pp || 0) : c), how: 'avg' }; }
    const g = toGrams(k, q, u), pg = b && toGrams(k, b.qty, b.unit);
    if (g != null && pg) return { v: r10(Math.max(1, Math.ceil(g / pg - 0.05)) * pp), how: 'avg' };   // on achète des paquets entiers
    if (b && u === b.unit && pp != null) return { v: r10(pp * Math.max(1, q / b.qty)), how: 'avg' };
    const c = costOf(k, q, u); if (c != null) return { v: r10(Math.max(c, pp || 0)), how: 'avg' };   // on paie au moins un paquet
    return pp != null ? { v: r10(pp * (PACK_UNITS.has(u) && q <= 6 ? Math.ceil(q) : 1)), how: 'avg' } : null;
  }
  const base = hygiene(it.name || '') ? 4 : TYPE_PRICE[(k && k.type) || guessType(it.name || '')] || 3;
  return { v: r10(base * (q && PACK_UNITS.has(u) && q <= 6 ? Math.ceil(q) : 1)), how: 'avg' };
}

// ---------- aides en magasin ----------
const WHERE = {
  'Fruits & légumes': 'Fruits et légumes', Boulangerie: 'Boulangerie ou pains emballés', 'Viandes & poissons': 'Boucherie libre-service', 'Crèmerie & œufs': 'Rayon frais',
  'Épicerie': 'Épicerie', 'Condiments & épices': 'Condiments, près du sel et du poivre', Boissons: 'Boissons', 'Hygiène & maison': 'Hygiène et entretien', Surgelés: 'Surgelés', Divers: '',
};
const W = (ids, txt) => ids.split(' ').map(id => [id, txt]);
const WHERE_ID = Object.fromEntries([
  ...W('persil basilic menthe coriandre ciboulette aneth herbes-fraiches', 'Fruits et légumes, avec les herbes fraîches'),
  ...W('gingembre citron citron-vert', 'Fruits et légumes, près de l’ail et des citrons'),
  ...W('avocat mangue ananas kiwi', 'Fruits et légumes, fruits exotiques'),
  ...W('pomme-de-terre patate-douce oignon oignon-rouge ail', 'Fruits et légumes, en filet ou en vrac'),
  ...W('salade epinards', 'Fruits et légumes, salades en sachet ou en vrac'),
  ...W('lardons jambon jambon-cru chorizo saucisson', 'Charcuterie libre-service'),
  ...W('saucisses merguez', 'Boucherie libre-service, avec les saucisses à griller'),
  ...W('poulet dinde canard', 'Boucherie libre-service, volailles'),
  ...W('boeuf-hache', 'Boucherie libre-service, steaks hachés'),
  ...W('saumon-fume surimi', 'Rayon frais, poissons fumés et surimi'),
  ...W('saumon cabillaud colin merlu dorade truite poisson-blanc', 'Poissonnerie, ou au rayon surgelés'),
  ...W('crevettes moules', 'Poissonnerie, ou au rayon frais en barquette'),
  ...W('fromage-rape', 'Rayon fromages, fromages râpés'),
  ...W('emmental parmesan cheddar chevre fromage-bleu reblochon brie raclette', 'Rayon fromages libre-service'),
  ...W('mozzarella feta ricotta halloumi mascarpone', 'Rayon fromages (mozzarella, feta, ricotta…)'),
  ...W('fromage-frais yaourt', 'Rayon frais, yaourts et fromages blancs'),
  ...W('lait', 'Rayon lait, en bouteille (souvent pas au frais)'),
  ...W('lait-vegetal', 'Rayon lait, boissons végétales'),
  ...W('creme beurre', 'Rayon frais, crèmes et beurres'),
  ...W('oeufs', 'Rayon œufs, souvent près du lait'),
  ...W('pate-brisee pate-feuilletee pate-pizza pate-sablee', 'Rayon frais, pâtes à tarte (près des lardons)'),
  ...W('bechamel', 'Rayon frais près des crèmes, ou en brique à l’épicerie'),
  ...W('houmous', 'Rayon frais, traiteur et tartinables'),
  ...W('tofu falafels', 'Rayon frais, produits végétariens'),
  ...W('riz riz-risotto pates semoule gnocchis quinoa boulgour polenta lasagnes', 'Épicerie salée, pâtes, riz et semoule'),
  ...W('lentilles lentilles-corail pois-chiches haricots-rouges haricots-blancs', 'Épicerie salée, légumes secs et conserves'),
  ...W('mais', 'Épicerie salée, conserves de légumes'),
  ...W('thon sardines', 'Épicerie salée, conserves de poisson'),
  ...W('tomate-concassee', 'Épicerie salée, sauces et conserves de tomate'),
  ...W('bouillon', 'Épicerie salée, bouillons et soupes'),
  ...W('pesto', 'Épicerie salée, sauces pour pâtes'),
  ...W('lait-coco nouilles sauce-soja', 'Produits du monde, cuisine asiatique'),
  ...W('harissa', 'Produits du monde, cuisine orientale'),
  ...W('huile-olive vinaigre', 'Huiles et vinaigres'),
  ...W('olives cacahuetes', 'Apéritif'),
  ...W('farine levure maizena farine-sarrasin gelatine vanille sucre chocolat cacao noix-coco', 'Épicerie sucrée, rayon pâtisserie'),
  ...W('amandes noix noisettes pignons sesame raisins-secs pruneaux', 'Épicerie, fruits secs (pâtisserie ou apéritif)'),
  ...W('chapelure', 'Épicerie, près de la farine'),
  ...W('flocons-avoine miel confiture pate-tartiner cafe the', 'Épicerie sucrée, petit-déjeuner'),
  ...W('biscuits cacahuete', 'Épicerie sucrée, biscuits'),
  ...W('compote', 'Épicerie sucrée, desserts et compotes'),
  ...W('pain-mie bagel wrap pita', 'Pains emballés (près de la boulangerie)'),
  ...W('moutarde ketchup mayonnaise cornichons', 'Condiments, avec la moutarde'),
]);
// exact : seulement l'endroit précis (« Rayon frais, crèmes et beurres »), pas le nom du rayon qu'on voit déjà
export function whereOf(it, kb, exact = false) {
  const k = it.ing && kb.get(it.ing), r = rayonOf(it, kb), w = r !== 'Surgelés' && k && !k.custom && WHERE_ID[k.id];
  return w || (exact ? '' : WHERE[r] || '');
}
// bien choisir (une phrase)
const PICK_ID = {
  tomate: 'Bien rouge et parfumée. À la maison, pas au frigo.', avocat: 'Pour ce soir : il cède un peu sous le doigt. Sinon, prends-le dur, il mûrira.',
  oeufs: 'Ouvre la boîte : aucun œuf fêlé.', banane: 'Un peu vertes si tu les manges dans quelques jours.', pain: 'Pour plusieurs jours : tranche-le et congèle-le.',
  'boeuf-hache': 'Regarde le % de matières grasses : 5 % pour la sauce, 15 % pour les burgers.', 'saumon-fume': 'Prends la date la plus lointaine.',
};
const PICK_ROLE = {
  veg: 'Bien ferme, sans taches ni parties molles.', fruit: 'Sens-le : un fruit mûr sent bon. Moins mûr s’il doit attendre.', herb: 'Feuilles bien vertes, pas flétries.',
  aromatic: 'Bien sec et dur, sans germe.', acid: 'Lourd pour sa taille : il a plus de jus.', meat: 'Prends la date la plus lointaine (souvent au fond du rayon).',
  fish: 'Œil brillant, chair ferme, odeur légère. Le surgelé est aussi bon et moins cher.', egg: 'Ouvre la boîte : aucun œuf fêlé.',
  dairy: 'Prends la date la plus lointaine.', cheese: 'Prends la date la plus lointaine.', dough: 'Prends la date la plus lointaine.', fat: 'Doux ou demi-sel, comme tu préfères.',
};
export function pickTip(it, kb) {
  if (rayonOf(it, kb) === 'Surgelés') return 'À prendre en dernier : ils restent froids jusqu’à la maison.';
  const k = it.ing && kb.get(it.ing); if (!k) return '';
  return PICK_ID[k.id] || PICK_ROLE[k.role] || (k.role === 'legume' ? 'En conserve : déjà cuits, prêts en 5 minutes.' : '');
}
// une aide par rayon, sous son nom dans le mode courses
export const RAYON_TIP = {
  'Fruits & légumes': 'Pense à les peser si ton magasin le demande.', 'Viandes & poissons': 'Les dates les plus longues sont souvent au fond du rayon.',
  'Crèmerie & œufs': 'Prends les dates les plus longues.', Surgelés: 'En dernier, pour qu’ils restent froids. Un sac isotherme aide.',
};
// combien en prendre : « ≈ 2 pièces », « un format de 500 g suffit », « une boîte de 6 suffit », « format courant : 1 l »
const MEASURE = new Set(['g', 'kg', 'ml', 'cl', 'l']);
export function howMuch(it, kb) {
  const k = it.ing && kb.get(it.ing); if (!k || k.custom) return '';
  const q = it.qty > 0 ? it.qty : null, u = canonUnit(it.unit), b = packOf(k);
  if (!q) return b && !loose(k) && (MEASURE.has(b.unit) || b.qty > 1) ? `Format courant : ${fmtQty(b.qty, b.unit)}` : '';
  const g = toGrams(k, q, u);
  if (g != null && MEASURE.has(u) && k.units && k.units['pièce'] && loose(k)) { const n = Math.max(1, Math.round(fromGrams(k, g, 'pièce'))); return `≈ ${n} pièce${n > 1 ? 's' : ''}`; }
  if (g != null && g >= 200 && u === 'pièce' && ['veg', 'fruit'].includes(k.role)) return `≈ ${fmtQty(Math.round(g / 10) * 10, 'g')}`;
  if (!b || loose(k) || (!MEASURE.has(b.unit) && b.qty === 1 && k.id !== 'oeufs')) return '';
  if (k.id === 'oeufs' && u === 'pièce') { const n = Math.ceil(q / 6 - 0.01); return n <= 1 ? 'Une boîte de 6 suffit' : `${n} boîtes de 6`; }
  const pg = toGrams(k, b.qty, b.unit), n = g != null && pg ? Math.ceil(g / pg - 0.05) : u === b.unit ? Math.ceil(q / b.qty - 0.01) : 0;
  return n < 1 ? '' : n === 1 ? `Un format de ${fmtQty(b.qty, b.unit)} suffit` : `${n} × ${fmtQty(b.qty, b.unit)}`;
}
// les articles par rayon, dans l'ordre du magasin
export function byRayon(items, kb, order) {
  const groups = new Map(rayonOrder(order).map(r => [r, []]));
  for (const it of items) groups.get(rayonOf(it, kb)).push(it);
  return [...groups].filter(([, l]) => l.length);
}
