# -*- coding: utf-8 -*-
"""Recettes écrites à la main (23) : des classiques du quotidien qui manquaient (légumes d'accompagnement, plats rapides),
et encore quelques versions d'appareil des plats les plus faits (regroupées dans recipes.py, table VARIANTS)."""
from gen_hand1 import H

D = ("Dessert", "Goûter")
SIDE = ("Déjeuner", "Dîner")


def recipes():
    R = []
    P = lambda *a, **k: R.append(H(*a, **k))
    # ---------- plats ----------
    P("Spaghetti aglio e olio", "Pâtes", 15, ["plaques"], ["rapide", "économique", "végétarien"],
      [("pates", 1), ("ail", 2), ("huile-olive", 2), ("persil", 1), ("parmesan", 0.5)],
      ["Cuire les pâtes (spaghetti) dans une grande casserole d'eau bouillante salée, en gardant une tasse d'eau de cuisson.",
       "Pendant ce temps, faire chauffer doucement l'huile d'olive avec l'ail émincé finement, 2 à 3 min : l'ail doit juste blondir, pas brunir.",
       "Ajouter les pâtes égouttées et un peu d'eau de cuisson, mélanger vivement pour lier.",
       "Parsemer de persil haché et de parmesan râpé, poivrer et servir aussitôt."], "Italienne")
    P("Flammekueche", "Tartes & pizzas", 30, ["four"], ["convivial", "apéro"],
      [("pate-pizza", 1), ("creme", 1.5), ("fromage-frais", 1), ("lardons", 1.5), ("oignon", 1)],
      ["Préchauffer le four à 250 °C. Étaler la pâte à pizza très finement sur une plaque.",
       "Mélanger la crème avec le fromage frais, du sel, du poivre et une pincée de muscade, et l'étaler sur la pâte.",
       "Répartir l'oignon émincé très finement et les lardons.",
       "Enfourner 10 à 12 min, jusqu'à ce que les bords soient bien dorés et croustillants."], "Alsacienne", meal=("Déjeuner", "Dîner", "Apéritif"))
    P("Keftas de bœuf, sauce yaourt et pita", "Grillades", 30, ["plaques"], ["épicé", "familial"],
      [("boeuf-hache", 1), ("oignon", 0.5), ("persil", 1), ("cumin", 1), ("coriandre", 0.5), ("yaourt", 0.5), ("citron", 0.5), ("pita", 1)],
      ["Mélanger le bœuf haché avec l'oignon râpé, la moitié du persil haché, le cumin, la coriandre, du sel et du poivre.",
       "Former des petits boudins autour de piques en bois (ou des boulettes).",
       "Les cuire 8 à 10 min à la poêle bien chaude en les retournant, jusqu'à ce qu'ils soient dorés.",
       "Mélanger le yaourt avec le jus du citron, le reste du persil et une pincée de sel. Servir avec les pains pita chauds."], "Marocaine")
    P("Keftas de bœuf au barbecue", "Grillades", 30, ["barbecue"], ["barbecue", "été", "épicé"],
      [("boeuf-hache", 1), ("oignon", 0.5), ("persil", 1), ("cumin", 1), ("coriandre", 0.5), ("yaourt", 0.5), ("citron", 0.5), ("pita", 1)],
      ["Mélanger le bœuf haché avec l'oignon râpé, la moitié du persil haché, le cumin, la coriandre, du sel et du poivre.",
       "Former des petits boudins autour de piques en bois.",
       "Les griller 8 à 10 min sur les braises en les retournant.",
       "Mélanger le yaourt avec le jus du citron, le reste du persil et une pincée de sel. Servir avec les pains pita réchauffés sur la grille."], "Marocaine")
    P("Dos de cabillaud, beurre citronné et pommes vapeur", "Poisson", 30, ["plaques"], ["poisson", "léger"],
      [("cabillaud", 1), ("pomme-de-terre", 1), ("beurre", 1.5), ("citron", 1), ("persil", 1)],
      ["Éplucher les pommes de terre et les cuire 20 min à la vapeur (ou à l'eau salée).",
       "Faire fondre un tiers du beurre dans une poêle et y cuire le cabillaud 4 min côté peau, puis 2 à 3 min de l'autre côté, à feu moyen.",
       "Retirer le poisson, ajouter le reste du beurre, le jus du citron et le persil haché, et laisser mousser 30 s.",
       "Napper le cabillaud de ce beurre citronné et servir avec les pommes de terre."], "Française")
    P("Poulet au gingembre et à la sauce soja", "Poêlées", 25, ["plaques"], ["asiatique", "rapide", "poulet"],
      [("poulet", 1), ("gingembre", 1.5), ("sauce-soja", 1.5), ("miel", 1), ("oignon", 1), ("oignon-nouveau", 1), ("riz", 1), ("huile-olive", 0.5)],
      ["Cuire le riz. Couper le poulet en lamelles, émincer l'oignon et râper le gingembre.",
       "Faire sauter le poulet 5 min à feu vif dans l'huile, puis ajouter l'oignon et le gingembre 2 min.",
       "Ajouter la sauce soja et le miel et laisser caraméliser 2 min en remuant.",
       "Parsemer d'oignon nouveau émincé et servir avec le riz."], "Chinoise")
    P("Pitas au poulet façon gyros", "Sandwichs", 30, ["plaques"], ["grec", "été", "poulet"],
      [("poulet", 1), ("paprika", 1), ("ail", 0.5), ("pita", 1), ("yaourt", 0.5), ("concombre", 0.5), ("tomate", 0.6), ("oignon-rouge", 0.5), ("huile-olive", 0.5)],
      ["Couper le poulet en fines lamelles et le mélanger avec le paprika, l'ail écrasé, l'huile d'olive et du sel.",
       "Râper le concombre, le presser et le mélanger au yaourt avec une pincée de sel : c'est le tzatziki.",
       "Faire dorer le poulet 6 à 8 min à la poêle bien chaude.",
       "Garnir les pains pita chauds de poulet, de tomate en dés, d'oignon rouge émincé et de tzatziki."], "Grecque")
    P("Mini pizzas sur pain de mie", "Tartes & pizzas", 20, ["four"], ["enfants", "rapide", "anti-gaspi"],
      [("pain-mie", 1.5), ("tomate-concassee", 0.3), ("mozzarella", 1), ("jambon", 1), ("herbes-provence", 1)],
      ["Préchauffer le four à 200 °C. Poser les tranches de pain de mie sur une plaque.",
       "Les tartiner de tomate concassée, ajouter le jambon en morceaux et la mozzarella en tranches, et parsemer d'herbes de Provence.",
       "Enfourner 10 min, jusqu'à ce que le fromage soit fondu et doré."], "Italienne", meal=("Déjeuner", "Dîner", "Apéritif"))
    P("Mini pizzas sur pain de mie au air fryer", "Tartes & pizzas", 12, ["air_fryer"], ["enfants", "rapide", "anti-gaspi"],
      [("pain-mie", 1.5), ("tomate-concassee", 0.3), ("mozzarella", 1), ("jambon", 1), ("herbes-provence", 1)],
      ["Tartiner les tranches de pain de mie de tomate concassée.",
       "Ajouter le jambon en morceaux et la mozzarella en tranches, et parsemer d'herbes de Provence.",
       "Cuire 6 min à 180 °C au air fryer, en deux fournées si besoin."], "Italienne", meal=("Déjeuner", "Dîner", "Apéritif"))
    P("Petit-déjeuner anglais", "Petit-déjeuner", 25, ["plaques"], ["brunch", "week-end", "copieux"],
      [("oeufs", 0.5), ("lardons", 1), ("saucisses", 0.6), ("haricots-blancs", 0.8), ("tomate-concassee", 0.3), ("champignons", 0.5), ("pain", 1), ("beurre", 0.5)],
      ["Faire chauffer les haricots blancs égouttés avec la tomate concassée, du sel et du poivre, 10 min à feu doux.",
       "Dans une grande poêle, faire dorer les saucisses 10 min, puis les lardons et les champignons émincés 5 min.",
       "Cuire les œufs au plat dans le beurre.",
       "Servir le tout avec le pain grillé."], "Anglaise", meal=("Petit-déjeuner", "Déjeuner"))
    # ---------- légumes d'accompagnement ----------
    P("Carottes Vichy", "Poêlées", 30, ["plaques"], ["légumes", "enfants", "économique"],
      [("carotte", 1.5), ("beurre", 1), ("sucre", 0.1), ("persil", 0.5)],
      ["Éplucher les carottes et les couper en fines rondelles.",
       "Les mettre dans une sauteuse avec le beurre, le sucre, une pincée de sel, et de l'eau juste à hauteur.",
       "Cuire à découvert 20 à 25 min à feu moyen, jusqu'à ce que l'eau soit évaporée et que les carottes soient brillantes et tendres.",
       "Parsemer de persil haché."], "Française", meal=SIDE)
    P("Petits pois-carottes à la française", "Poêlées", 30, ["plaques"], ["légumes", "printemps", "familial"],
      [("petits-pois", 1.5), ("carotte", 0.7), ("oignon", 1), ("lardons", 0.5), ("salade", 0.5), ("beurre", 1)],
      ["Faire fondre le beurre dans une cocotte et y faire revenir l'oignon émincé et les lardons 3 min.",
       "Ajouter les carottes en rondelles, les petits pois, la salade (laitue) émincée et 10 cl d'eau. Saler, poivrer.",
       "Couvrir et laisser cuire 20 min à feu doux, jusqu'à ce que les carottes soient tendres."], "Française", meal=SIDE)
    P("Épinards à la crème", "Poêlées", 15, ["plaques"], ["légumes", "rapide", "végétarien"],
      [("epinards", 1.5), ("creme", 1), ("beurre", 0.5), ("ail", 0.5)],
      ["Faire fondre le beurre avec l'ail écrasé dans une grande poêle.",
       "Ajouter les épinards et les faire tomber 3 à 4 min en remuant, puis bien les égoutter dans la poêle.",
       "Verser la crème, saler, poivrer, ajouter une pincée de muscade et laisser épaissir 2 min."], "Française", meal=SIDE)
    P("Courgettes sautées à l'ail et au persil", "Poêlées", 15, ["plaques"], ["légumes", "rapide", "été", "végétarien"],
      [("courgette", 1.3), ("ail", 1), ("persil", 1), ("huile-olive", 1)],
      ["Couper les courgettes en demi-rondelles.",
       "Les faire sauter 8 à 10 min à feu vif dans l'huile d'olive, sans trop les remuer, pour qu'elles dorent.",
       "Ajouter l'ail haché et le persil, saler, poivrer et cuire encore 1 min."], "Provençale", meal=SIDE)
    # ---------- encore des versions d'appareil ----------
    P("Chili con carne au Thermomix", "Plats mijotés", 45, ["thermomix", "plaques"], ["épicé", "familial", "batch"],
      [("boeuf-hache", 1), ("haricots-rouges", 1), ("oignon", 1), ("tomate-concassee", 1), ("poivron", 1), ("ail", 1), ("cumin", 1), ("paprika", 1), ("riz", 1), ("huile-olive", 0.5)],
      ["Mettre l'oignon, l'ail et le poivron en morceaux dans le bol et hacher 5 s / vitesse 5. Ajouter l'huile d'olive et rissoler 3 min / 120 °C / vitesse 1.",
       "Ajouter le bœuf haché, le cumin et le paprika, et cuire 5 min / 120 °C / sens inverse / vitesse 1.",
       "Ajouter la tomate concassée et les haricots rouges égouttés, saler, et cuire 20 min / 100 °C / sens inverse / vitesse mijotage. Pendant ce temps, cuire le riz.",
       "Servir le chili sur le riz."], "Tex-Mex")
    P("Blanquette de veau au Thermomix", "Plats mijotés", 100, ["thermomix", "plaques"], ["familial", "réconfort", "hiver"],
      [("veau", 2), ("carotte", 1), ("oignon", 1), ("champignons", 1), ("bouillon", 1.2), ("creme", 2), ("farine", 0.25), ("citron", 0.5), ("riz", 1.5)],
      ["Mettre le veau en morceaux dans le bol avec le bouillon, l'oignon coupé en deux et les carottes en tronçons. Cuire 60 min / 98 °C / sens inverse / vitesse mijotage.",
       "Ajouter les champignons émincés et cuire encore 10 min / 98 °C / sens inverse / vitesse mijotage. Pendant ce temps, cuire le riz.",
       "Délayer la farine dans la crème, l'ajouter dans le bol et cuire 5 min / 90 °C / sens inverse / vitesse 1, jusqu'à ce que la sauce épaississe.",
       "Ajouter le jus du citron, rectifier le sel et servir avec le riz."], "Française", serv=4, diff="Intermédiaire")
    P("Cookies aux pépites de chocolat au air fryer", "Desserts", 20, ["air_fryer"], ["goûter", "enfants", "chocolat"],
      [("farine", 1.5), ("beurre", 5), ("sucre", 1.7), ("oeufs", 0.25), ("chocolat", 1), ("levure", 0.5)],
      ["Mélanger le beurre mou avec le sucre, puis l'œuf.",
       "Ajouter la farine, la levure et le chocolat haché grossièrement.",
       "Former des boules et les cuire en plusieurs fournées sur du papier cuisson, 8 min à 160 °C au air fryer : ils doivent rester mous au centre.",
       "Laisser refroidir 5 min avant de les décoller, ils durcissent en refroidissant."], "Américaine", meal=D, serv=6)
    return R
