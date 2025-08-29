salt_names = [
    'Alunogen', 'Anhydrite', 'Borax', 'Calcite', 'Chalcanthite', 'Cryolite',
    'Epsomite', 'Gypsum', 'Halite', 'Kainite', 'Lye', 'Mendozite', 'Nitratine',
    'Nitrocalcite', 'Pollucite', 'Struvite', 'Sylvite', 'Tschermigite'
]

# List of chemical formulas corresponding to each salt
salt_formulas = [
    'Al2(SO4)3·17H2O', 'CaSO4', 'Na2B4O7·10H2O', 'CaCO3', 'CuSO4·5H2O', 'Na3AlF6',
    'MgSO4·7H2O', 'CaSO4·2H2O', 'NaCl', 'KMg(SO4)2·H2O', 'NaOH or KOH', 'Na3AlF6·H2O', 'NaNO3',
    'Ca(NO3)2·H2O', 'CsAlSi2O6·H2O', 'MgNH4PO4·6H2O', 'KCl', 'MgSO4·H2O'
]

# List of descriptions corresponding to each salt
salt_descriptions = [
    'Alunogen is a sulfate mineral, typically found as an efflorescent white to colorless mineral, formed by the evaporation of acidic waters.',
    'Anhydrite is a mineral consisting of calcium sulfate without water. It forms in evaporitic deposits.',
    'Borax is a boron compound used as a cleaning agent, and in the production of glass and ceramics.',
    'Calcite is a carbonate mineral and the most stable polymorph of calcium carbonate (CaCO3), found in sedimentary rocks.',
    'Chalcanthite is a blue crystalline mineral consisting of copper sulfate pentahydrate, often found in oxidized zones of copper deposits.',
    'Cryolite is a rare mineral containing sodium, aluminum, and fluorine. It was once mined for aluminum extraction.',
    'Epsomite is a hydrated magnesium sulfate mineral, commonly known as Epsom salt, used for medicinal and agricultural purposes.',
    'Gypsum is a soft sulfate mineral composed of calcium sulfate dihydrate, commonly used in the manufacture of plaster.',
    'Halite is the mineral form of sodium chloride (NaCl), commonly known as rock salt, and is often found in evaporite deposits.',
    'Kainite is a mineral consisting of potassium magnesium sulfate, typically found in evaporite deposits and used as a fertilizer.',
    'Lye refers to a strong alkaline solution of sodium hydroxide (NaOH) or potassium hydroxide (KOH), used in soap making and cleaning.',
    'Mendozite is a rare mineral, primarily found in evaporite deposits, with a similar composition to cryolite.',
    'Nitratine is a mineral form of sodium nitrate (NaNO3), commonly found in arid regions and used in fertilizers and explosives.',
    'Nitrocalcite is a mineral consisting of calcium nitrate, formed by the evaporation of saline lakes and used in fertilizers.',
    'Pollucite is a cesium-bearing mineral, often used as a source of cesium and found in pegmatite deposits.',
    'Struvite is a phosphate mineral that contains magnesium, ammonium, and phosphate, commonly formed in wastewater treatment processes.',
    'Sylvite is a potassium chloride mineral used primarily as a fertilizer and found in evaporite deposits.',
    'Tschermigite is a rare sulfate mineral found in evaporite deposits, consisting of magnesium and sulfate with water molecules.'
]

# List of occurrences of each salt
salt_occurrence = [
    'Found in arid regions or areas with high acidic water content, especially in sulfur-rich environments.',
    'Common in evaporite deposits, often associated with gypsum and other salts in arid regions.',
    'Found in arid lake beds, notably in places like California (USA) and Turkey, formed through evaporation.',
    'Common in limestone and marble, formed from the remains of marine organisms or through precipitation from water.',
    'Forms in the oxidation zones of copper ore deposits, commonly found in arid regions or mines.',
    'Found in igneous rocks, particularly in Greenland and some areas in Norway.',
    'Formed through evaporation of saline water, often found in salt lakes and in evaporite deposits.',
    'Found in evaporitic deposits, often associated with gypsum and other salts in arid or saline environments.',
    'Common in evaporite deposits in arid regions, often found alongside other potassium and magnesium salts.',
    'Does not occur naturally; it is produced through industrial processes such as electrolysis of sodium chloride or potassium chloride.',
    'Primarily found in evaporite deposits, with a similar composition to cryolite.',
    'Found in arid regions, typically forming in the oxidation zones of rocks rich in nitrate compounds.',
    'Common in arid climates, especially in regions with high evaporation rates, such as in the Atacama Desert.',
    'Forms in saline environments through the evaporation of water, often found in salt flats or dry lakes.',
    'Found in pegmatite deposits, commonly associated with cesium mineralization.',
    'Forms in wastewater treatment plants and areas with high ammonium and phosphate levels.',
    'Found in evaporite deposits, typically associated with halite in salt-rich regions.',
    'Found in evaporite deposits, often associated with magnesium salts.'
]

# List of uses for each salt
salt_uses = [
    'Used in the production of aluminum and sulfuric acid, and also as a study subject in mineralogy and crystallization.',
    'Used in the production of Portland cement, as a drying agent, and in desulfurization processes in power plants.',
    'Used as a cleaning agent, in cosmetics, as a fire retardant, and in glass-making. Also serves as a buffer in chemical reactions.',
    'Used in the construction industry (lime production), as a soil conditioner, and in the manufacturing of cement and glass.',
    'Used in the extraction of copper and in the preparation of copper salts. Also used as a fungicide.',
    'Historically used in aluminum production as a flux to lower the melting point of aluminum oxide. Also used in the production of fluorine compounds.',
    'Used as a laxative, in bath salts for muscle relaxation, and as a magnesium supplement for plants.',
    'Used in the production of plaster and in the manufacturing of drywall. Also used in cement and fertilizer production.',
    'Used as a seasoning in food, for de-icing roads, and in industrial applications like the production of chlorine and sodium hydroxide.',
    'Used as a fertilizer, providing both potassium and magnesium to plants, especially in arid agricultural regions.',
    'Used in soap making, cleaning, and in chemical manufacturing processes like biodiesel production.',
    'Used in the production of aluminum and fluorine compounds, primarily in the aluminum industry.',
    'Used in fertilizers, explosives, and historically in the preservation of food and in gunpowder.',
    'Used as a source of calcium nitrate, mainly in fertilizers.',
    'Primarily used as a source of cesium for commercial and industrial applications.',
    'Used in wastewater treatment and as a slow-release fertilizer.',
    'Used as a source of potassium in fertilizers and other industrial applications.',
    'Mainly used in scientific studies, due to its rare and unique sulfate composition.'
]

# List of physical properties for each salt
salt_physical_properties = [
    'Colorless to white, soft with a Mohs hardness of 2, easily soluble in water, typically forms needle-like crystals.',
    'Colorless to white, hardness of 3 to 3.5 on the Mohs scale, low solubility in water, can be translucent or opaque.',
    'Colorless or white, crystalline, dissolves easily in water, with a slightly alkaline taste. Hardness of 2.5 on the Mohs scale.',
    'Colorless or white, has a Mohs hardness of 3, reacts with hydrochloric acid to produce carbon dioxide gas.',
    'Blue, soluble in water, has a Mohs hardness of 2.5, can form large, transparent crystals.',
    'Colorless to white, very hard (Mohs hardness of 5), has a low solubility in water.',
    'Colorless, white, or transparent crystals, soluble in water, with a Mohs hardness of 2.',
    'Colorless to white, crystalline, with a Mohs hardness of 2, commonly forms prismatic crystals.',
    'Colorless or white, cubic crystals, highly soluble in water, has a hardness of 2.5 on the Mohs scale.',
    'Colorless to white, crystalline, soluble in water, hardness of 2.5 to 3 on the Mohs scale.',
    'Colorless, highly caustic, has a strong alkaline nature, soluble in water, and has a corrosive effect on organic matter.',
    'Colorless to white, translucent, crystalline, slightly soluble in water, with a hardness of 3.',
    'Colorless, white, or transparent crystals, highly soluble in water, with a hardness of 2.5.',
    'Colorless to white, soluble in water, with a hardness of 2.5 on the Mohs scale.',
    'Colorless, crystalline, soluble in water, with a hardness of 2.5 to 3 on the Mohs scale.',
    'Colorless or white, cubic crystals, very hard (Mohs hardness of 6), highly soluble in water.',
    'Colorless or white, crystalline, with a hardness of 3 on the Mohs scale.'
]