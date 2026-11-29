# -*- coding: utf-8 -*-
"""Relecture du catalogue : python3 tools/data/review.py [--all]
Cherche ce qui fait « bof » dans une recette : doublons, appareils qui ne collent pas aux étapes, temps incohérent,
quantités bizarres, fautes de texte, moments/catégories qui ne vont pas. Sans --all : un résumé et quelques exemples par problème."""
import json, re, sys, os, collections, unicodedata
sys.path.insert(0, os.path.dirname(__file__))
from gen_core import K
from polish import EITHER

ROOT = os.path.join(os.path.dirname(__file__), '..', '..')
ALL = json.load(open(os.path.join(ROOT, 'data', 'recipes.json'), encoding='utf-8'))
R = [r for r in ALL if not r.get('dup')]   # les doublons cachés ne comptent plus

def norm(s):
    s = unicodedata.normalize('NFD', s.lower().replace('œ', 'oe')); return ''.join(c for c in s if unicodedata.category(c) != 'Mn').replace('’', "'")

P = collections.defaultdict(list)
def bad(kind, r, why=''): P[kind].append(f"{r['t']}" + (f"  → {why}" if why else ''))

# ---------- texte ----------
FEM = {i for i, k in K.items() if k['g'] in ('f', 'fp')}
for r in R:
    for s in r['p']:
        if re.search(r'[a-zé]\.[A-ZÉ]', s): bad('texte : espace manquant après un point', r, s[:90])
        if '  ' in s or ' ,' in s or ' .' in s: bad('texte : espaces en trop', r, s[:90])
        if re.search(r'\b(\w+) \1\b', s, re.I) and not re.search(r'\b(nous|vous|petit|tout|bien) \1\b', s, re.I): bad('texte : mot répété', r, s[:90])
        if s[:1].islower(): bad('texte : étape sans majuscule', r, s[:60])
        if s.count('(') != s.count(')'): bad('texte : parenthèse', r, s[:90])
        m = re.search(r"\b(la|une) (\w+) (?:est|sont) (?:déjà |très )?(salé|sucré|cuit|prêt)\b", s)
        if m: bad('texte : accord (féminin)', r, m.group(0))
        if re.search(r'\bavant l\'oignon\.|\bavant l\'oignon\b', s): bad('texte : phrase bancale', r, s[:100])
    if not r['t'][:1].isupper(): bad('titre : majuscule', r)
    if re.search(r'\s{2,}|\s,|,,', r['t']): bad('titre : espaces', r)

# ---------- appareils / étapes ----------
OVEN = re.compile(r'\b(four|enfourner|enfournez|préchauffer|gratiner)\b', re.I)
HOB = re.compile(r'\b(poêle|casserole|sauteuse|wok|cocotte|faitout|feu (?:vif|doux|moyen)|porter à ébullition|eau bouillante|faire revenir|faire dorer|faire fondre|à la vapeur)\b', re.I)
MIX = re.compile(r'\b(mixer|mixez|blender|mixeur)\b', re.I)
for r in R:
    e, txt = set(r['e']), ' '.join(r['p'])
    multi = e & {'cookeo', 'thermomix', 'air_fryer', 'micro-ondes', 'barbecue', 'raclette', 'gaufrier'}
    if OVEN.search(txt) and 'four' not in e and not multi and not EITHER.search(txt) and not re.search(r'sans four|grill du four', txt, re.I): bad('appareil : four dans les étapes, pas dans le matériel', r, OVEN.search(txt).group(0))
    if 'four' in e and not OVEN.search(txt) and not re.search(r'°C|gril', txt): bad('appareil : four dans le matériel, jamais dans les étapes', r)
    if HOB.search(txt) and 'plaques' not in e and not multi and not ('micro-ondes' in txt and {m.group(0).lower() for m in HOB.finditer(txt)} <= {'faire fondre'}): bad('appareil : feu dans les étapes, pas de plaques', r, HOB.search(txt).group(0))
    if MIX.search(txt) and not (e & {'mixeur', 'thermomix'}) and not re.search(r'sans mixer|presse-purée|ou mixer|mixer si|si tu as un mixeur', txt, re.I) and r['c'] in ('Soupes',): bad('appareil : mixer dans une soupe sans mixeur', r)
    if not e and (OVEN.search(txt) or HOB.search(txt)) and 'micro-ondes' not in txt: bad('appareil : cuisson mais « sans appareil »', r)

# ---------- temps ----------
def step_minutes(s):
    tot = 0
    for m in re.finditer(r'(\d+)(?:\s*(?:à|-)\s*(\d+))?\s*(min|h)\b', s):
        a = int(m.group(2) or m.group(1)); tot += a * 60 if m.group(3) == 'h' else a
    return tot
for r in R:
    tot = sum(step_minutes(s) for s in r['p'])
    if tot and tot > (r['m'] + r.get('rp', 0)) * 1.5 + 10 and 'congelé 48 h' not in ' '.join(r['p']): bad('temps : étapes plus longues que la durée annoncée (attente comprise)', r, f"{r['m']} min + {r.get('rp', 0)} min d'attente annoncées, ≈ {tot} min dans les étapes")

# ---------- quantités (par personne, comparées à la portion type de l'ingrédient) ----------
for r in R:
    for i, q, u in r['i']:
        k = K.get(i)
        if not k or k['staple'] or u != k['u'] or not k['q2']: continue
        ratio = (q / max(1, r['s'])) / (k['q2'] / 2)
        if k['role'] in ('meat', 'fish') and (ratio > 2.2 or ratio < 0.25) and r['t'] != 'Sardines grillées au citron': bad('quantité : viande/poisson par personne', r, f"{k['n']} {q:g} {u} pour {r['s']}")
        elif k['role'] in ('starch',) and (ratio > 2.2 or ratio < 0.2) and r['c'] != 'Desserts': bad('quantité : féculent par personne', r, f"{k['n']} {q:g} {u} pour {r['s']}")
        elif ratio > 5: bad('quantité : très grosse', r, f"{k['n']} {q:g} {u} pour {r['s']}")
    if r['s'] < 1 or r['s'] > 12: bad('quantité : nombre de personnes', r, r['s'])

# ---------- moments / catégories ----------
for r in R:
    mt = set(r.get('mt') or [])
    if r['c'] == 'Desserts' and mt & {'Déjeuner', 'Dîner'}: bad('moment : dessert proposé en plat', r)
    if r['c'] not in ('Desserts', 'Petit-déjeuner', 'Boissons') and mt and mt <= {'Dessert', 'Goûter'} and not re.search(r'sucr|chocolat|confiture|caramel|fruit|pomme|banane|fraise|gâteau|crêpe|gaufre', r['t'], re.I): bad('moment : plat salé rangé en dessert', r)

# ---------- doublons ----------
STOP = set('de du des la le les et au aux a l d en un une sur avec maison express facile rapide'.split())
SUF = re.compile(r"\s+(au|a la|a l'|en|sur le|sur la)\s+(cookeo|thermomix|air fryer|micro-ondes|micro ondes|barbecue|gaufrier|plancha|raclette)\b")
def tw(t): return {w.rstrip('s') for w in re.sub(r"[^a-z ]", ' ', SUF.sub(' ', norm(t))).split() if w not in STOP and len(w) > 2}
seen = collections.defaultdict(list)
for r in R: seen[' '.join(sorted(tw(r['t'])))].append(r)
for key, g in seen.items():
    if len(g) > 1 and len({r.get('vg') or r['id'] for r in g}) > 1: P['doublon : même titre (hors appareil)'].append(' | '.join(f"{r['t']} [{','.join(r['e'])}]" for r in g))
ingset = {r['id']: frozenset(i for i, _, _ in r['i'] if not K.get(i, {}).get('staple')) for r in R}
byc = collections.defaultdict(list)
for r in R: byc[r['c']].append(r)
pairs = []
for c, L in byc.items():
    for a in range(len(L)):
        for b in range(a + 1, len(L)):
            x, y = L[a], L[b]
            if x.get('vg') and x.get('vg') == y.get('vg'): continue
            A, B = ingset[x['id']], ingset[y['id']]
            if not A or not B: continue
            j = len(A & B) / len(A | B); tj = len(tw(x['t']) & tw(y['t'])) / max(1, len(tw(x['t']) | tw(y['t'])))
            if j >= 0.85 and tj >= 0.5: pairs.append((round(j, 2), round(tj, 2), x, y))
OK_PAIRS = [('Teurgoule', 'Riz au lait'), ('Mini croques', 'Croque-gaufre'), ('Nouilles sautées au bœuf et brocoli', 'Nouilles sautées au bœuf, brocolis'),
            ('Crevettes au paprika', 'Crevettes à la crème'), ('Risotto aux champignons et parmesan', 'Risotto au')]   # plats différents malgré des ingrédients proches
pairs = [p for p in pairs if not any((p[2]['t'].startswith(a) and p[3]['t'].startswith(b)) or (p[2]['t'].startswith(b) and p[3]['t'].startswith(a)) for a, b in OK_PAIRS)]
for j, tj, x, y in sorted(pairs, key=lambda p: (-p[0], -p[1])):
    P['doublon : mêmes ingrédients, titres proches'].append(f"{x['t']} [{','.join(x['e'])}, {x['o']}]  ≈  {y['t']} [{','.join(y['e'])}, {y['o']}]  ({j}/{tj})")

# ---------- cuisines vagues ----------
for r in R:
    if r.get('k') in ('Cuisine du monde', None, ''): bad('cuisine : vague ou absente', r, r.get('k'))

full = '--all' in sys.argv
tot = sum(len(v) for v in P.values())
print(f"{len(R)} recettes relues, {tot} remarque(s)\n")
for k in sorted(P, key=lambda k: -len(P[k])):
    print(f"■ {k} : {len(P[k])}")
    for x in (P[k] if full else P[k][:6]): print('    ', x)
sys.exit(1 if tot and '--strict' in sys.argv else 0)
