# -*- coding: utf-8 -*-
"""Recettes écrites à la main (22) : les versions Cookeo, Thermomix, air fryer, four et barbecue des plats qu'on fait le plus
(regroupées avec leur plat de base dans recipes.py, table VARIANTS), et quelques nouveaux plats."""
from gen_hand1 import H

D = ("Dessert", "Goûter")


def recipes():
    R = []
    P = lambda *a, **k: R.append(H(*a, **k))
    # ---------- Cookeo ----------
    P("Pot-au-feu au Cookeo", "Soupes", 75, ["cookeo"], ["hiver", "familial", "réconfort"],
      [("boeuf", 2.7), ("carotte", 1.4), ("poireau", 1), ("pomme-de-terre", 1.2), ("oignon", 1), ("chou", 1), ("herbes-provence", 1), ("moutarde", 1), ("cornichons", 1)],
      ["Mettre le bœuf en gros morceaux dans la cuve avec l'oignon coupé en deux et les herbes de Provence. Couvrir d'eau (environ 1,5 l), saler et poivrer.",
       "Fermer et lancer la cuisson sous pression 40 min.",
       "Laisser la pression retomber, ouvrir et ajouter les carottes en tronçons, les poireaux en morceaux, les pommes de terre et le chou en quartiers.",
       "Refermer et cuire encore 15 min sous pression.",
       "Servir le bouillon en entrée, puis la viande et les légumes avec la moutarde et les cornichons."], "Française", serv=4)
    P("Navarin d'agneau au Cookeo", "Plats mijotés", 55, ["cookeo"], ["printemps", "familial"],
      [("agneau", 2), ("carotte", 1.2), ("pomme-de-terre", 1), ("petits-pois", 1), ("oignon", 1), ("ail", 1), ("tomate-concassee", 1), ("farine", 0.2), ("bouillon", 0.6), ("herbes-provence", 1), ("huile-olive", 0.5)],
      ["Programme Dorer : faire dorer l'agneau en morceaux dans l'huile d'olive en deux fois, puis ajouter l'oignon émincé 3 min.",
       "Saupoudrer de farine et remuer 1 min, puis verser le bouillon et la tomate concassée. Ajouter l'ail écrasé et les herbes de Provence, saler, poivrer.",
       "Ajouter les carottes en tronçons et les pommes de terre en gros morceaux. Fermer et cuire 25 min sous pression.",
       "Ouvrir, ajouter les petits pois et laisser mijoter 5 min en programme Dorer avant de servir."], "Française", serv=4, diff="Intermédiaire")
    P("Ratatouille au Cookeo", "Plats mijotés", 30, ["cookeo"], ["été", "végétarien", "légumes"],
      [("courgette", 1), ("aubergine", 1), ("poivron", 1), ("tomate", 1), ("oignon", 1), ("ail", 1), ("huile-olive", 1), ("herbes-provence", 1)],
      ["Couper la courgette, l'aubergine, le poivron et les tomates en cubes. Émincer l'oignon et hacher l'ail.",
       "Programme Dorer : faire revenir l'oignon et l'aubergine 5 min dans l'huile d'olive.",
       "Ajouter le reste des légumes, l'ail et les herbes de Provence, saler et poivrer. Fermer et cuire 6 min sous pression.",
       "Ouvrir et laisser réduire 5 min en programme Dorer si c'est trop liquide."], "Provençale")
    P("Bœuf carottes au Cookeo", "Plats mijotés", 60, ["cookeo"], ["hiver", "familial", "réconfort"],
      [("boeuf", 2.5), ("carotte", 2.5), ("oignon", 2), ("vin-blanc", 2), ("bouillon", 0.6), ("herbes-provence", 1), ("huile-olive", 0.5)],
      ["Programme Dorer : faire dorer le bœuf en morceaux dans l'huile d'olive en deux fois, puis ajouter les oignons émincés 3 min.",
       "Verser le vin blanc et gratter le fond, puis ajouter le bouillon, les herbes de Provence et les carottes en rondelles. Saler, poivrer.",
       "Fermer et cuire 40 min sous pression. Laisser la pression retomber avant d'ouvrir."], "Française", serv=4)
    P("Porc au caramel au Cookeo", "Plats mijotés", 35, ["cookeo"], ["asiatique", "familial"],
      [("porc", 1.2), ("sucre", 0.8), ("sauce-soja", 2), ("ail", 1.5), ("oignon", 1), ("oignon-nouveau", 1), ("riz", 1)],
      ["Programme Dorer : faire fondre le sucre avec 2 cuillères d'eau jusqu'à un caramel blond, sans remuer.",
       "Ajouter le porc en cubes, l'oignon émincé et l'ail haché, puis la sauce soja et 10 cl d'eau. Bien mélanger.",
       "Fermer et cuire 15 min sous pression. Pendant ce temps, cuire le riz.",
       "Ouvrir et laisser réduire 5 min en programme Dorer jusqu'à ce que la sauce soit sirupeuse. Parsemer d'oignon nouveau et servir avec le riz."], "Vietnamienne")
    P("Butter chicken au Cookeo", "Curry", 35, ["cookeo"], ["indien", "familial"],
      [("poulet", 1), ("yaourt", 0.5), ("garam-masala", 2), ("tomate-concassee", 1), ("creme", 1), ("beurre", 1.5), ("oignon", 1), ("ail", 1), ("gingembre", 1), ("riz", 1), ("coriandre", 1)],
      ["Mélanger le poulet en morceaux avec le yaourt et la moitié du garam masala.",
       "Programme Dorer : faire fondre le beurre et y faire revenir l'oignon haché 3 min, puis l'ail et le gingembre râpés et le reste du garam masala 1 min.",
       "Ajouter le poulet et sa marinade, puis la tomate concassée. Saler. Fermer et cuire 8 min sous pression. Pendant ce temps, cuire le riz.",
       "Ouvrir, ajouter la crème et laisser épaissir 3 min en programme Dorer. Servir avec le riz et la coriandre ciselée."], "Indienne")
    P("Sauté de porc à la moutarde au Cookeo", "Plats mijotés", 30, ["cookeo"], ["familial", "rapide"],
      [("porc", 1), ("pomme-de-terre", 1), ("oignon", 1), ("creme", 1), ("moutarde", 1.5), ("huile-olive", 0.5)],
      ["Programme Dorer : faire dorer le porc en cubes dans l'huile d'olive 5 min avec l'oignon émincé.",
       "Ajouter les pommes de terre en cubes et 15 cl d'eau, saler et poivrer. Fermer et cuire 10 min sous pression.",
       "Ouvrir, ajouter la crème et la moutarde et laisser épaissir 2 min en programme Dorer."], "Française")
    P("Purée de pommes de terre au Cookeo", "Poêlées", 25, ["cookeo"], ["enfants", "végétarien", "économique"],
      [("pomme-de-terre", 1.2), ("lait", 1), ("beurre", 2)],
      ["Éplucher les pommes de terre et les couper en morceaux. Les mettre dans la cuve avec 25 cl d'eau salée.",
       "Fermer et cuire 10 min sous pression.",
       "Égoutter, écraser au presse-purée en ajoutant le lait chaud petit à petit, puis le beurre. Saler, poivrer."], "Française")
    # ---------- Thermomix ----------
    P("Ratatouille au Thermomix", "Plats mijotés", 40, ["thermomix"], ["été", "végétarien", "légumes"],
      [("courgette", 1), ("aubergine", 1), ("poivron", 1), ("tomate", 1), ("oignon", 1), ("ail", 1), ("huile-olive", 1), ("herbes-provence", 1)],
      ["Mettre l'oignon et l'ail dans le bol, hacher 5 s / vitesse 5, puis rissoler 3 min / 120 °C / vitesse 1 avec l'huile d'olive.",
       "Ajouter l'aubergine, la courgette et le poivron en cubes de 2 cm, les tomates en morceaux et les herbes de Provence. Saler, poivrer.",
       "Cuire 25 min / 100 °C / sens inverse / vitesse mijotage, sans le gobelet (poser le panier sur le couvercle)."], "Provençale")
    P("Houmous au Thermomix", "Salades", 5, ["thermomix"], ["apéro", "végétarien", "sans cuisson"],
      [("pois-chiches", 1), ("citron", 1), ("ail", 0.5), ("huile-olive", 1.5), ("cumin", 0.5)],
      ["Égoutter les pois chiches en gardant 5 cl de leur jus.",
       "Mettre dans le bol les pois chiches, le jus du citron, l'ail, le cumin, l'huile d'olive, du sel et le jus gardé.",
       "Mixer 1 min / vitesse 8, racler les parois, puis encore 30 s : le houmous doit être bien lisse."], "Orientale", meal=("Apéritif", "Entrée", "Goûter"))
    P("Mousse au chocolat au Thermomix", "Desserts", 20, ["thermomix"], ["dessert", "chocolat"],
      [("chocolat", 2), ("oeufs", 1.5), ("sucre", 0.5), ("beurre", 1)],
      ["Mettre le chocolat en morceaux dans le bol, râper 10 s / vitesse 8, puis le faire fondre 3 min / 50 °C / vitesse 2 avec le beurre.",
       "Ajouter les jaunes des œufs et mélanger 20 s / vitesse 3. Transvaser dans un saladier et nettoyer le bol.",
       "Monter les blancs avec le sucre et une pincée de sel avec le fouet, 4 min / vitesse 3.5.",
       "Incorporer les blancs au chocolat délicatement à la spatule, en trois fois. Répartir dans des verrines et réfrigérer au moins 3 h."], "Française", meal=D, serv=4)
    P("Gâteau au yaourt au Thermomix", "Desserts", 45, ["thermomix", "four"], ["goûter", "enfants", "dessert"],
      [("yaourt", 0.5), ("sucre", 2), ("farine", 2), ("levure", 1), ("oeufs", 0.75), ("huile-olive", 1.5)],
      ["Préchauffer le four à 180 °C et beurrer un moule.",
       "Mettre les œufs et le sucre dans le bol et mélanger 1 min / vitesse 4. Ajouter le yaourt et l'huile d'olive, 10 s / vitesse 4.",
       "Ajouter la farine et la levure et mélanger 15 s / vitesse 5, sans plus.",
       "Verser dans le moule et enfourner 35 min : la pointe d'un couteau doit ressortir sèche."], "Française", meal=D, serv=6)
    P("Purée de pommes de terre maison", "Poêlées", 30, ["plaques"], ["enfants", "végétarien", "économique", "réconfort"],
      [("pomme-de-terre", 1.2), ("lait", 1), ("beurre", 2)],
      ["Éplucher les pommes de terre, les couper en morceaux et les cuire 20 min dans une casserole d'eau froide salée portée à ébullition : la pointe d'un couteau doit entrer sans résistance.",
       "Égoutter et écraser aussitôt au presse-purée (pas au mixeur, la purée deviendrait collante).",
       "Ajouter le lait chaud petit à petit en mélangeant, puis le beurre. Saler, poivrer."], "Française")
    P("Soupe de légumes maison", "Soupes", 40, ["plaques", "mixeur"], ["hiver", "végétarien", "économique"],
      [("carotte", 1), ("poireau", 1), ("pomme-de-terre", 0.6), ("courgette", 0.7), ("oignon", 1), ("bouillon", 2), ("huile-olive", 0.5)],
      ["Éplucher et couper en morceaux les carottes, le poireau, les pommes de terre, la courgette et l'oignon.",
       "Faire revenir l'oignon 3 min dans l'huile d'olive dans une grande casserole, puis ajouter les autres légumes et le bouillon.",
       "Porter à ébullition, couvrir et laisser cuire 25 min à feu moyen : les légumes doivent être bien tendres.",
       "Mixer finement, rectifier le sel et le poivre."], "Française", meal=("Entrée", "Déjeuner", "Dîner"))
    P("Soupe de légumes au Thermomix", "Soupes", 35, ["thermomix"], ["hiver", "végétarien", "économique"],
      [("carotte", 1), ("poireau", 1), ("pomme-de-terre", 0.6), ("courgette", 0.7), ("oignon", 1), ("bouillon", 2), ("huile-olive", 0.5)],
      ["Mettre l'oignon dans le bol, hacher 5 s / vitesse 5, puis rissoler 3 min / 120 °C / vitesse 1 avec l'huile d'olive.",
       "Ajouter les carottes, le poireau, les pommes de terre et la courgette en morceaux, et le bouillon.",
       "Cuire 25 min / 100 °C / vitesse 1, puis mixer 1 min en montant progressivement à vitesse 10. Saler, poivrer."], "Française", meal=("Entrée", "Déjeuner", "Dîner"))
    P("Bœuf bourguignon au Thermomix", "Plats mijotés", 120, ["thermomix"], ["hiver", "familial", "réconfort"],
      [("boeuf", 1.4), ("lardons", 0.8), ("carotte", 0.7), ("oignon", 1), ("champignons", 0.6), ("vin-rouge", 2), ("farine", 0.15), ("herbes-provence", 1), ("huile-olive", 0.5)],
      ["Mettre l'oignon dans le bol, hacher 5 s / vitesse 5, puis rissoler 3 min / 120 °C / vitesse 1 avec l'huile d'olive et les lardons.",
       "Ajouter le bœuf en gros cubes et la farine, et cuire 5 min / 120 °C / sens inverse / vitesse 1.",
       "Ajouter le vin rouge, les carottes en rondelles et les herbes de Provence. Saler, poivrer. Cuire 90 min / 98 °C / sens inverse / vitesse mijotage.",
       "Ajouter les champignons émincés pour les 20 dernières minutes."], "Bourguignonne", diff="Intermédiaire")
    # ---------- four et air fryer ----------
    P("Frites maison au four", "Gratins & four", 45, ["four"], ["enfants", "végétarien", "économique"],
      [("pomme-de-terre", 1.2), ("huile-olive", 0.75), ("paprika", 0.5)],
      ["Préchauffer le four à 220 °C. Éplucher les pommes de terre, les couper en frites de 1 cm, les rincer et bien les sécher dans un torchon.",
       "Les mélanger avec l'huile d'olive, le paprika et du sel, puis les étaler sur une plaque couverte de papier cuisson, sans qu'elles se chevauchent.",
       "Enfourner 35 min en les retournant à mi-cuisson, jusqu'à ce qu'elles soient bien dorées."], "Belge")
    P("Poulet rôti et pommes de terre au air fryer", "Gratins & four", 45, ["air_fryer"], ["familial", "poulet"],
      [("poulet", 1.6), ("pomme-de-terre", 1), ("huile-olive", 1), ("herbes-provence", 1), ("paprika", 1)],
      ["Mélanger l'huile d'olive, le paprika, les herbes de Provence, du sel et du poivre. En badigeonner le poulet (cuisses ou hauts de cuisse).",
       "Couper les pommes de terre en quartiers et les enrober du reste du mélange.",
       "Cuire le poulet, peau vers le haut, et les pommes de terre 35 min à 190 °C au air fryer en secouant le panier à mi-cuisson : le jus doit être clair quand on pique la chair."], "Française")
    P("Saumon moutarde-miel au air fryer", "Poisson", 15, ["air_fryer"], ["poisson", "rapide"],
      [("saumon", 1), ("moutarde", 1), ("miel", 1), ("sauce-soja", 0.5)],
      ["Mélanger la moutarde, le miel et la sauce soja.",
       "Badigeonner les pavés de saumon de ce mélange.",
       "Cuire 8 à 10 min à 190 °C au air fryer selon l'épaisseur. Servir avec du riz ou des haricots verts."], "Française")
    P("Camembert rôti au miel et aux noix au four", "Sandwichs", 25, ["four"], ["apéro", "hiver", "fromage"],
      [("brie", 2), ("miel", 1), ("noix", 1), ("pain", 2)],
      ["Préchauffer le four à 200 °C. Retirer le camembert de son emballage et le remettre dans sa boîte en bois, sans le couvercle.",
       "Entailler le dessus en croisillons, arroser de miel et parsemer de noix concassées.",
       "Enfourner 15 min : le cœur doit être coulant. Servir aussitôt avec le pain grillé à tremper."], "Française", meal=("Apéritif", "Entrée", "Dîner"))
    P("Courgettes panées au parmesan à la poêle", "Poêlées", 25, ["plaques"], ["enfants", "végétarien", "apéro"],
      [("courgette", 1), ("oeufs", 0.25), ("chapelure", 1), ("parmesan", 1), ("huile-olive", 1.5)],
      ["Couper les courgettes en bâtonnets.",
       "Les passer dans l'œuf battu, puis dans la chapelure mélangée au parmesan râpé.",
       "Les faire dorer 3 à 4 min de chaque côté dans l'huile d'olive bien chaude, puis les égoutter sur du papier absorbant."], "Italienne", meal=("Déjeuner", "Dîner", "Apéritif"))
    P("Patates douces rôties au four, sauce yaourt", "Gratins & four", 40, ["four"], ["végétarien", "automne"],
      [("patate-douce", 1.2), ("huile-olive", 1), ("paprika", 1), ("yaourt", 0.5), ("ciboulette", 1), ("citron", 1)],
      ["Préchauffer le four à 210 °C. Couper les patates douces en cubes de 2 cm et les mélanger avec l'huile d'olive, le paprika et du sel.",
       "Les étaler sur une plaque et enfourner 30 min en les retournant à mi-cuisson.",
       "Mélanger le yaourt avec la ciboulette ciselée, le jus du citron, du sel et du poivre, et servir avec les patates douces."], "Française")
    P("Ailes de poulet croustillantes au four", "Gratins & four", 45, ["four"], ["apéro", "enfants", "poulet"],
      [("poulet", 2), ("paprika", 2), ("miel", 1), ("sauce-soja", 1), ("ail", 0.5), ("huile-olive", 0.5)],
      ["Préchauffer le four à 210 °C. Mélanger le paprika, le miel, la sauce soja, l'ail écrasé et l'huile d'olive.",
       "Enrober le poulet (ailes) de ce mélange et l'étaler sur une plaque couverte de papier cuisson.",
       "Enfourner 35 min en retournant à mi-cuisson : les ailes doivent être bien dorées et laquées."], "Américaine", meal=("Apéritif", "Déjeuner", "Dîner"))
    P("Ailes de poulet croustillantes au air fryer", "Gratins & four", 30, ["air_fryer"], ["apéro", "enfants", "poulet"],
      [("poulet", 2), ("paprika", 2), ("miel", 1), ("sauce-soja", 1), ("ail", 0.5), ("huile-olive", 0.5)],
      ["Mélanger le paprika, le miel, la sauce soja, l'ail écrasé et l'huile d'olive.",
       "Enrober le poulet (ailes) de ce mélange.",
       "Cuire 22 à 25 min à 200 °C au air fryer en secouant le panier à mi-cuisson, jusqu'à ce que les ailes soient bien dorées."], "Américaine", meal=("Apéritif", "Déjeuner", "Dîner"))
    P("Arancini à la mozzarella au four", "Riz", 60, ["plaques", "four"], ["italien", "apéro", "anti-gaspi"],
      [("riz-risotto", 1), ("bouillon", 1.2), ("oignon", 0.5), ("parmesan", 1), ("mozzarella", 1), ("oeufs", 0.5), ("chapelure", 1.5), ("huile-olive", 1)],
      ["Faire suer l'oignon haché dans un peu d'huile d'olive, ajouter le riz puis le bouillon chaud louche par louche, en remuant, pendant 18 min. Hors du feu, ajouter le parmesan et laisser refroidir (ou utiliser un reste de risotto).",
       "Préchauffer le four à 210 °C. Former des boules de riz avec un dé de mozzarella au centre.",
       "Les passer dans les œufs battus puis dans la chapelure, les poser sur une plaque et les arroser du reste d'huile.",
       "Enfourner 20 min, jusqu'à ce qu'elles soient dorées et croustillantes."], "Italienne", meal=("Apéritif", "Déjeuner", "Dîner"), diff="Intermédiaire")
    P("Arancini à la mozzarella au air fryer", "Riz", 50, ["plaques", "air_fryer"], ["italien", "apéro", "anti-gaspi"],
      [("riz-risotto", 1), ("bouillon", 1.2), ("oignon", 0.5), ("parmesan", 1), ("mozzarella", 1), ("oeufs", 0.5), ("chapelure", 1.5), ("huile-olive", 0.5)],
      ["Faire suer l'oignon haché dans un peu d'huile d'olive, ajouter le riz puis le bouillon chaud louche par louche, en remuant, pendant 18 min. Hors du feu, ajouter le parmesan et laisser refroidir (ou utiliser un reste de risotto).",
       "Former des boules de riz avec un dé de mozzarella au centre.",
       "Les passer dans les œufs battus puis dans la chapelure, et les badigeonner du reste d'huile.",
       "Cuire 12 min à 200 °C au air fryer, en secouant le panier à mi-cuisson."], "Italienne", meal=("Apéritif", "Déjeuner", "Dîner"), diff="Intermédiaire")
    P("Œufs cocotte aux épinards au micro-ondes", "Œufs", 8, ["micro-ondes"], ["rapide", "végétarien"],
      [("oeufs", 0.5), ("epinards", 0.4), ("creme", 0.5), ("parmesan", 0.5)],
      ["Faire tomber les épinards 1 min au micro-ondes dans un bol, puis les répartir dans deux ramequins.",
       "Casser un œuf dans chaque ramequin, ajouter la crème et le parmesan, saler et poivrer. Piquer le jaune avec une pointe de couteau pour qu'il n'éclate pas.",
       "Cuire 1 min 15 à 800 W, puis 15 s de plus si le blanc n'est pas pris."], "Française", meal=("Petit-déjeuner", "Déjeuner", "Dîner"))
    # ---------- barbecue et poêle ----------
    P("Côtes de porc marinées à la poêle", "Grillades", 35, ["plaques"], ["familial", "rapide"],
      [("porc", 1), ("miel", 1), ("moutarde", 1), ("sauce-soja", 1), ("ail", 0.5), ("huile-olive", 0.5)],
      ["Mélanger le miel, la moutarde, la sauce soja et l'ail écrasé. Y laisser mariner le porc (côtes) au moins 30 min.",
       "Cuire 5 à 6 min de chaque côté dans l'huile d'olive bien chaude, en ajoutant la marinade à la fin pour laquer.",
       "Laisser reposer 2 min avant de servir."], "Américaine")
    P("Épis de maïs rôtis au four", "Grillades", 35, ["four"], ["été", "végétarien", "apéro"],
      [("mais", 3.5), ("beurre", 1.5), ("paprika", 0.5), ("persil", 1)],
      ["Préchauffer le four à 220 °C. Badigeonner le maïs (épis) de beurre mou mélangé au paprika et à une pincée de sel.",
       "Envelopper chaque épi dans du papier aluminium et enfourner 25 min.",
       "Ouvrir les papillotes, passer 5 min sous le gril pour colorer, et parsemer de persil."], "Américaine", meal=("Déjeuner", "Dîner"))
    P("Yakitori de poulet à la poêle", "Grillades", 30, ["plaques"], ["asiatique", "apéro", "poulet"],
      [("poulet", 1), ("sauce-soja", 1.5), ("miel", 1.5), ("gingembre", 0.5), ("oignon-nouveau", 1), ("sesame", 1), ("riz", 1)],
      ["Mélanger la sauce soja, le miel et le gingembre râpé dans une petite casserole et faire réduire 3 min : c'est la sauce.",
       "Couper le poulet en cubes et l'enfiler sur des piques en alternant avec l'oignon nouveau en tronçons. Cuire le riz.",
       "Faire dorer les brochettes 8 à 10 min à la poêle en les retournant, puis les napper de sauce la dernière minute.",
       "Parsemer de sésame et servir avec le riz."], "Japonaise")
    P("Yakitori de poulet au barbecue", "Grillades", 30, ["barbecue", "plaques"], ["asiatique", "barbecue", "poulet"],
      [("poulet", 1), ("sauce-soja", 1.5), ("miel", 1.5), ("gingembre", 0.5), ("oignon-nouveau", 1), ("sesame", 1), ("riz", 1)],
      ["Mélanger la sauce soja, le miel et le gingembre râpé dans une petite casserole et faire réduire 3 min : c'est la sauce.",
       "Couper le poulet en cubes et l'enfiler sur des piques en alternant avec l'oignon nouveau en tronçons. Cuire le riz.",
       "Griller les brochettes 8 à 10 min sur les braises en les retournant et en les badigeonnant de sauce.",
       "Parsemer de sésame et servir avec le riz."], "Japonaise")
    return R
