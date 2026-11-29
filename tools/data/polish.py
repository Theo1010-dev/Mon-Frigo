# -*- coding: utf-8 -*-
"""Finitions du catalogue, appliquées à chaque `npm run data` (après l'assemblage dans recipes.py).
Rien ici ne change l'identifiant d'une recette : favoris, semaine et historique sont gardés.
- appareils : ajoute les plaques ou le four quand les étapes en ont besoin ;
- cuisine : précise « Cuisine du monde » quand le plat a une vraie origine ;
- temps d'attente (frigo, repos, marinade, levée) : champ `rp` (minutes) + `rk` (la sorte), affichés à côté du temps de préparation ;
- doublons : champ `dup` = l'identifiant de la recette gardée (la copie est cachée des listes mais reste lisible) ;
- variantes : les plats générés en série (currys, nouilles sautées, poêlées, veloutés) d'une même base n'ont qu'une carte,
  avec le choix de la garniture dans la fiche (`vg` = la recette de base, `vl` = le nom de la variante)."""
import re, collections, unicodedata

def norm(s):
    s = unicodedata.normalize("NFD", s.lower()); return "".join(c for c in s if unicodedata.category(c) != "Mn").replace("œ", "oe").replace("’", "'")

MULTI = {"cookeo", "thermomix", "air_fryer", "micro-ondes", "barbecue", "raclette", "gaufrier"}
HOB = re.compile(r"\b(poêle|casserole|sauteuse|wok|cocotte|faitout|feu (?:vif|doux|moyen)|porter à ébullition|eau bouillante|faire revenir|faire dorer|faire fondre|faire griller|à la vapeur|bain-marie)\b", re.I)
OVEN = re.compile(r"\b(four|enfourner|préchauffer|gratiner|sous le gril)\b", re.I)
EITHER = re.compile(r"four ou (?:à la |a la )?poêle|poêle ou (?:au )?four|au four ou|ou au four", re.I)

def fix_equipment(e, steps):
    """Les appareils que les étapes demandent vraiment (sans toucher aux recettes Cookeo, Thermomix, air fryer…)."""
    e = set(e); txt = " ".join(steps)
    if e & MULTI: return sorted(e)
    hob = [m.group(0).lower() for m in HOB.finditer(txt)]
    # « faire fondre le chocolat au micro-ondes » : pas besoin de plaques
    if hob and not (set(hob) <= {"faire fondre", "bain-marie"} and "micro-ondes" in txt): e.add("plaques")
    if OVEN.search(txt) and not EITHER.search(txt) and not re.search(r"sans four", txt, re.I): e.add("four")
    if EITHER.search(txt) and "four" not in e: e.add("plaques")
    return sorted(e)

# ---------- cuisine ----------
def fix_cuisine(r):
    if r["k"] not in ("Cuisine du monde", "", None): return r["k"]
    t = norm(r["t"])
    if t.startswith("wrap"): return "Américaine"
    if t.startswith("bol de riz"): return "Asiatique"
    if re.search(r"falafel|halloumi|pois chiches|boulgour|semoule", t): return "Méditerranéenne"
    if t.startswith("bol de"): return "Américaine"
    if re.search(r"porridge", t): return "Anglaise"
    if re.search(r"granola|overnight|pancake|smoothie|flocons d'avoine", t): return "Américaine"
    return "Française"

# ---------- temps d'attente ----------
WAIT = re.compile(r"(réfrigér|au frais|au frigo|congél|reposer|repos\b|mariner|marinade|lever|pousser|prendre au|laisser prendre|refroidir)", re.I)
DUR = re.compile(r"(\d+(?:[,.]\d+)?)\s*(h|heures?|min|jours?)\b|\b(une|toute la) nuit\b|\bla veille\b", re.I)
def rest_time(r):
    """Minutes d'attente (frigo, repos, marinade, levée) que la durée de préparation ne compte pas, et leur sorte."""
    tot, kinds = 0, collections.Counter()
    sents = [x for st in r["p"] for x in re.split(r"(?<=[.!?])\s+", st)]
    def durs(sent, start=0):
        out = []
        for m in DUR.finditer(sent, start):
            if m.group(3) or re.search(r"la veille", m.group(0), re.I): v = 480
            else:
                n = float(m.group(1).replace(",", ".")); u = m.group(2).lower()
                v = n * 1440 if u.startswith("jour") else n * 60 if u.startswith("h") else n
            if v >= 15: out.append(v)
        return out
    for j, sent in enumerate(sents):
        w = WAIT.search(sent)
        if not w: continue
        # la durée qui suit le mot (« cuire 30 min et réfrigérer 3 h » : 3 h), sinon celle de la phrase d'après
        # (« mettre au congélateur. Toutes les 30 min pendant 3 h… ») ; « au moins 1 h, idéalement une nuit » : le minimum
        vals = durs(sent, w.start()) or durs(sent) or (durs(sents[j + 1]) if j + 1 < len(sents) and not WAIT.search(sents[j + 1]) else [])
        if re.search(r"toutes les \d+ min", " ".join(sents[j:j + 2]), re.I): vals = [max(vals)] if vals else vals
        best = min(vals) if vals else 0
        if best >= 15:
            tot += best; k = w.group(1).lower()
            if re.search(r"sortir .{0,40}(du réfrigérateur|du frigo)", sent, re.I): k = "reposer"   # tempérer la viande : ce n'est pas « au frais »
            kinds["congel" if k.startswith("congél") else "frais" if re.match(r"réfrigér|au frais|au frigo|prendre|laisser prendre", k) else "marinade" if k.startswith("marin") else "levée" if k in ("lever", "pousser") else "repos"] += best
    if not tot or r["m"] >= tot + 15: return 0, None   # déjà compté dans la durée annoncée
    return int(tot), kinds.most_common(1)[0][0]

# ---------- doublons : (copie, recette gardée) ----------
DUPLICATES = [
    ("Omelette au jambon et au fromage", "Omelette jambon-fromage"),
    ("Pizza blanche au chèvre et au miel", "Pizza chèvre et miel"),
    ("Gâteau au chocolat fondant", "Fondant au chocolat"),
    ("Cannellonis épinards-ricotta", "Cannellonis ricotta-épinards"),
    ("Pizza au jambon et aux champignons", "Pizza jambon-champignons"),
    ("Velouté de poireaux et carotte", "Velouté de carottes et poireau"),
    ("Lentilles vertes à la moutarde, haricots verts et pommes de terre", "Lentilles vertes à la crème, haricots verts et pommes de terre"),
    ("Porc à la moutarde, patate douce, poivrons et riz", "Porc à la crème, patate douce, poivrons et riz"),
]

# ---------- variantes de garniture (plats générés en série) ----------
SAUCES = ["à la crème", "à la moutarde", "à la tomate", "au paprika", "au citron", "au pesto", "sauce soja-miel"]
def base_of(r):
    """(clé de la famille, nom de la variante) pour un plat généré en série, ou None."""
    if r["o"] != "compose": return None
    t = r["t"]
    m = re.match(r"^Curry (?:de|d') (.+?) et (.+?) (au lait de coco|à la tomate)$", t)
    if m: return (("curry", m.group(1), m.group(3)), m.group(2))
    m = re.match(r"^Nouilles sautées (?:au|aux) (\S+), (.+?), (sauce soja-miel|soja-gingembre|sauce cacahuète|au curry et lait de coco)$", t)
    if m: return (("nouilles", m.group(1), m.group(3)), m.group(2))
    if r["c"] == "Poêlées":
        for s in SAUCES:
            i = t.find(" " + s + ", ")
            if i > 0: return (("poelee", t[:i], s), t[i + len(s) + 3:])
    m = re.match(r"^Velouté (?:de |d')(.+?)(?:(, | et )(.+))?$", t)
    if m and r["c"] == "Soupes":
        main, rest = m.group(1), m.group(3)
        return (("veloute", main), rest or "Nature")
    return None

def cap(s): return s[:1].upper() + s[1:]

APP = [("cookeo", "Cookeo"), ("thermomix", "Thermomix"), ("air_fryer", "Air fryer"), ("micro-ondes", "Micro-ondes"), ("barbecue", "Barbecue"), ("gaufrier", "Gaufrier"), ("raclette", "Raclette"), ("four", "Four"), ("plaques", "Plaques"), ("mixeur", "Mixeur")]
def app_label(r): return next((n for k, n in APP if k in r["e"]), "Classique")

def link_declinations(out):
    """Variantes de garniture. Si la base d'un plat a déjà des versions d'appareil (« Velouté de potimarron » : plaques, Cookeo,
    Thermomix), elles rejoignent les variantes : une seule carte (Nature, Cookeo, Thermomix, Courgette, Lait de coco…)."""
    app = collections.defaultdict(list)
    for r in out:
        if r.get("vg"): app[r["vg"]].append(r)
    fam = collections.defaultdict(list)
    for r in out:
        if r.get("dup") or (r.get("vg") and r["vg"] != r["id"]): continue
        b = base_of(r)
        if b: fam[b[0]].append((r, b[1]))
    n = 0
    for key, L in fam.items():
        # la base : la variante « nature » s'il y en a une, sinon la plus simple (la moins d'ingrédients)
        L.sort(key=lambda x: (x[1] != "Nature", len(x[0]["i"]), x[0]["t"]))
        members = []
        for r, lab in L:
            members.append((r, cap(lab)))
            if r.get("vg") == r["id"]: members += [(o, app_label(o)) for o in app[r["id"]] if o is not r]
        if len(members) < 2: continue
        for r, lab in members: r["vg"] = L[0][0]["id"]; r["vl"] = lab
        n += 1
    return n

def polish(out):
    probs = []
    by_t = {r["t"]: r for r in out}
    for copy, keep in DUPLICATES:
        if copy not in by_t or keep not in by_t: probs.append(f"doublon introuvable : {copy} / {keep}"); continue
        by_t[copy]["dup"] = by_t[keep]["id"]; by_t[copy].pop("vg", None)
    for r in out:
        r["k"] = fix_cuisine(r)
        rp, rk = rest_time(r)
        if rp: r["rp"], r["rk"] = rp, rk
    groups = link_declinations(out)
    return probs, groups
