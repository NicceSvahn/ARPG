# TestGame – bibliotek för miljögrafik

Öppna [L_AssetGallery](Content/Blueprints/Maps/L_AssetGallery.umap) i Unreal. Välj en modell i vyn och tryck Ctrl+B för att hitta den i Content Browser. Du kan också söka efter exempelvis `Barrel`, `Candle` eller `Pillar` under `Content/Art`. Dra tillgången därifrån till din scen. Då slipper du utställningens höjd och rotation. Manny står för skalan i varje avdelning. Markera en avdelning i Outliner under Exhibits och använd F för att fokusera på ett valt föremål.

## Hitta rätt

| Sökväg under Content/Art | Användning |
|---|---|
| Environment/Architecture | Väggar, bjälkar, pelare, dörrar, fönster och golv. Golv på 400 × 400 cm passar fem i bredd i en WFC-ruta på 2 000 cm. |
| Environment/Furniture | Bord, pallar, hyllor och sängdelar |
| Environment/Props | Flyttbara föremål, böcker, förvaring, mat, husgeråd och rituella föremål |
| Environment/Decorations, Debris | Textilier, baner, golvinlägg och löst stenmaterial |
| Environment/Lighting | Ljus, ljusstakar, eldstad, fackla och rökelse |
| Environment/Assemblies | Placerbara kombinationer med egna komponenter |
| Weapons/Axes | Runyxan, Betrayer och Nexus Reaver |
| Materials/Masters, Materials/Instances | Gemensamma justerbara ytor. Material för särskilda effekter och redan godkända ytor ligger i kategorimappar under Materials. |
| Textures, VFX | Texturer efter råmaterial och effekter efter funktion |

Kartorna ligger kvar under `Content/Blueprints/Maps` så att WFC, spelregler och gamla kartreferenser behåller sina adresser. Miljömodeller får användas i flera kartor. Undvik att skapa kopior per rum. Spelmekanik och karaktärer har egna mappar.

## Avdelning 10 – Assemblies

- Välj `BP_Bed_Dressed_01`, `BP_WritingDesk_01`, `BP_Fireplace_Lit_01` eller `BP_CandleStand_01` för en färdig grupp. Sängkläder, lågor och ljusdelar har gemensamma fästpunkter med sina respektive stommar.
- `BP_ArchedGate_01` och `BP_RoseWindow_01` kombinerar stenvalvet med dörr eller rosettfönster. De är statiska miljödelar. En öppningsbar dörr kräver egen spellogik.
- `BP_Barrel_Grounded_01`, `BP_Wall_Grounded_01` och `BP_Torch_Mounted_01` korrigerar placeringspunkten för de äldre modellerna. Ursprungliga pivoter är bevarade för befintliga användare.
- De tidigare Blueprint-varianterna finns som `BP_Barrel_Wood_02`, `BP_Wall_Dungeon_01`, `BP_Torch_Lit` och `BP_Torch_Unlit`. `BP_Axe_Betrayer` ligger med yxorna.
- Ändra en gemensam Blueprint bara när ändringen ska slå igenom överallt. Skapa annars en egen variant.

## Showroomets nya avdelningar

I Outliner ligger varje rad under **Exhibits** med nummer och namn. Sök på exempelvis `SM_Chest_Treasure` och tryck F med objektet markerat. Små objekt står högre på sockel för inspektion. Alla visas i naturlig skala. De första tio raderna visar grundbiblioteket.

| Rad | Samling | Antal | Exempel |
|---|---|---:|---|
| 11 | Light kits | 9 BP | Lyktor, lyktstolpar, glöd, ässja med punktljus |
| 12–13 | Aftermath | 19 | Sköldar, pilar, ben, svepning, brutna vapen |
| 14–15 | Camp | 17 | Tält, sovplatser, ved och belysning |
| 16–17 | Crypt | 17 | Gravstenar, kistor, sarkofager, altare |
| 18–19 | Dungeon | 16 | Galler, fällor, kedjor, bojor, hängbur |
| 20–21 | Forge | 23 | Städ, slipsten, bälg, gårdsredskap |
| 22–23 | Pantry | 24 | Mat, korgar, grytor, serveringsbrädor |
| 24–26 | Tavern | 28 | Bardiskar, möbler, ölkrus och porslin |
| 27–28 | Timber | 18 | Korsvirke, fönster, dörr, tak och gångbryggor |
| 29–30 | Treasury | 21 | Skatter, alkemiredskap, tärningar och brädspel |
| 31–32 | Vault | 16 | Valv, murar, stenläggning, trappor och rasmassor |
| 33–34 | Village | 22 | Brunn, vagnar, marknadsstånd, skyltar och varor |
| 35–36 | Decals | 20 MI | Blod, sot, stövlar och hjulspår |
| 37–39 | Winter | 36 | Taklösa husrester, trä, sten, hjul, snödrivor och bråte |
| 40–41 | Croft | 16 | Stall, gärdesgårdar, hö och foder |
| 42–43 | Taiga | 16 | Granar, enbuskar, stubbar och vindfällen |
| 44–45 | March | 15 | Kallmur, grindar, palissad och befästningar |
| 46–47 | Hearthside | 15 | Mattor, målningar, skåp och sittmöbler |
| 48 | Frostland | 6 | Snögolv med sex par sömlösa färg- och normaltexturer |
| 49 | Walkable | 6 BP | Samma golv med stöd för klickförflyttning |
| 50–51 | Steading | 14 | Härbren, trappa, biodling, duvslag, mejeri, slädar, höhässja och harv |
| 52–53 | Strand | 15 | Klinkbyggda båtar, bryggor, åra, nät, mjärde, fiskställning, vinsch, ankare, flöten, pollare och kaveldun |
| 54 | Jetties | 2 BP | Bryggor med stöd för klickförflyttning |
| 55–56 | Weavery | 16 | Vävstol, väggbonader, färgkar, torkställning, garn, tygrullar och redskap |
| 57–58 | Boreal | 17 | Björkar, vindfällen med tickor, klipphyllor, flyttblock, rassten, ormbunkar, lingonris och svamp |
| 59–60 | Bakehouse | 15 | Valvugnar, bakbänk, torkstång, spannmålslåda, bagarskylt, handkvarn, bakredskap och bakverk |
| 61–62 | Crossing | 14 | Stenvalv, bockbro, täckt bro, brofästen, tullkur, vägbommar och klockor |
| 63 | Bridges | 8 BP | Gångbara brodelar med separata klickytor |
| 64–65 | Herbalist | 16 | Örtbäddar, krukor, torkställning, lådskåp, våg, vikter, växtpress, örtabok och tavlor |
| 66–67 | Bathhouse | 16 | Träkar, bastulavar, bastuugn, björkris, tvättställ, vikskärm och tvättredskap |
| 68–69 | Homestead | 15 | Timmerfack, knutar, gavlar, farstukvistar, torvtak och dörr |
| 70 | Cabins | 2 BP | Öppna timmerstugor med och utan snö |
| 71–72 | Joinery | 16 | Hyvelbänkar, trampsvarv, sågbockar, brädstaplar, verktygslådor och lösa verktyg |
| 73–74 | Brewhouse | 16 | Kopparpanna, maltkvarn, mäskkar, jäskar, humle, fatställ, flaskor, dryckeshorn och skylt |

### Gårdsbryggeri

- Sök efter `Props/Brewing` för bryggutrustning. Placera `SM_Rack_Tuns_Serving_01` bakom disken och `SM_Rack_Tuns_Cellar_01` i förrådet. Flaskstället ligger i `Furniture/Shelves` och provsmakningsbrickan i `Props/Tableware`.
- Båda `Trellis_Hops` har samma kollisionsmått. Placera dem med 200 cm mellan radernas mittlinjer för cirka 167 cm fri passage.

### Snickarverkstad

- `SM_Bench_Joiner_01` har en fri skiva cirka 95 cm över golvet. `SM_Bench_Joiner_Busy_01` har samma mått med fastspänt trä, hyvel och spån. Trampsvarven är en statisk modell.
- Sök efter `Props/Carpentry` för redskap och lådor. Kombinera `SM_Horses_Cutting_01` med `SM_Stack_Sawn_01` eller snövarianten utomhus. `SM_Shavings_Plane_01` under `Debris/Wood` saknar kollision.

### Timmerstuga

- Dra in `BP_Cabin_Turf_01` eller `BP_Cabin_Turf_Snow_01` på befintligt golv. Stugorna har öppen entré och saknar eget golv. Yttermåttet mellan väggarnas mittlinjer är 400 × 400 cm. Lämna extra plats framför farstukvisten.
- För egen planlösning finns delarna i `Architecture/Logwork`. Placera väggar med 400 cm mellan mittpunkterna längs en rak vägg. Placera gaveln 300 cm och taket 250 cm över marken. Förläng längs nocken med 400 cm per takdel. Använd `Door_LogBay_Madder` i mitten av öppningen för en stängd fasad.

### Badstuga

- Sök efter `Props/Bathing` för träkar och lösa föremål. Det tomma karet har separata kollisionsformer för botten och väggarna. Det fyllda karet och tvättbaljan har statiska vattenytor.
- Kombinera `SM_Stove_Sauna_01` med `SM_Bench_Sauna_Tiered_01` och `SM_Screen_Linen_01`. Tvättstället finns även som färdig möbel med kanna, fat och handduk. På `SM_Line_Laundry_01` har bara stolparna kollision.

### Örthandlare

- Kombinera `SM_Cabinet_HerbDrawers_01` och `SM_Shelf_HerbJars_01` med redskap från `Props/Apothecary`. Sök efter `Print_Botanical` för de två motiven som återkommer i `SM_Book_Herbal_01`.
- I `Nature/Garden` finns odlingsbäddar med och utan snö, krukväxter och vattenkanna. Bäddarna har enkel kollision. Låt det finnas en gång mellan raderna.

### Broar

- Sök efter `BP_Floor_Bridge` under `Environment/Assemblies`. Placera sektionerna med 400 cm mellanrum längs lokala X och Z i nivå med vägen. På en WFC-ruta ryms fem delar, exempelvis två brofästen och tre valv. Vänd det andra brofästet ett halvt varv så att de breda ändarna vetter mot land.
- Gångytan fångar `MovementGround` under taket. Se till att banans navigationsvolym täcker hela bron. För rena modeller i `Architecture/Bridges` ligger pivoten 200 cm under gångytan. Tullbommen är två separata statiska modeller i uppfällt och nedfällt läge.

### Bagarstuga

- Placera `SM_Oven_Vaulted_01` mot en vägg eller använd `SM_Oven_Vaulted_Snow_01` utomhus. Båda ugnarna är kalla och har statisk ved under bakhällen. Lämna utrymme för den drygt två meter långa brödspaden.
- Kombinera `SM_Bench_Kneading_01` med `SM_Rack_Crispbread_01` på väggen. Sök i `Props/Baking` för lösa redskap och `Props/Food` för bakverk. Bagarskylten har motiv på båda sidor.

### Skogsbryn

- Blanda `Birch_Bare`, `Birch_Snow` eller `Birch_Autumn` med granar från Taiga. Stammar och vindfällen har enkel kollision. Låga växter, svampar och rassten är dekorativa.
- Sök efter `Nature/Outcrops` för klipphyllor och block. Sänk ned foten något i sluttningar och dölj möten med `Scree`, `Lingonberry` och `Fern`. Snövarianterna använder samma pudersnö som ruinerna.

### Vävstuga

- Placera `SM_Loom_WarpWeighted_01` vid en vägg med plats framför varptyngderna. Kombinera med `SM_Wheel_Spinning_01` och `SM_Swift_Skein_01`. Sök efter `Props/Weaving` för de mindre redskapen. Sax, skyttel och broderiram går att lägga direkt på en bordsskiva.
- Matcha bonaderna `Hanging_Hearth`, `Hanging_Fjord` och `Hanging_Wheat` med mattorna Hearth, Fjord respektive RunnerReed. De delar material med Hearthside. Bygg Hearthside före Weavery vid nygenerering från källkod.

### Strand och fiske

- Sök efter `BP_Floor_Jetty` i `Environment/Assemblies`. Placera sektionerna med 400 cm mellan mittpunkterna längs lokal X. Sätt pivoten 105 cm under anslutande gångyta. Snö och rep är dekorativa. Lägg navmesh över bryggan i spelbanan.
- Den skadade sektionen `SM_Jetty_Ruined_200_01` är avsedd för en avbruten brygga. Mittpartiet saknar bärande kollision.
- Båtarna är statiska. Sänk kölen cirka 20–30 cm under vattenytan eller dra upp båten på land intill vinschen. Kombinera med fiskeredskap från `Props/Fishing` och kaveldun från `Nature/Wetlands`.

### Snömark och gårdar

- Dra in `BP_Floor_SnowWagon_400_01` från `Environment/Assemblies` för hjulspår. Sök på `BP_Floor_Snow` för alla sex. Snappa med 400 cm mellan mittpunkterna och sätt Z till önskad gånghöjd. Dessa golv har pivot på ovansidan och blockerar `MovementGround`.
- För egen geometri finns materialen i `Materials/Instances/Frostland`. Upprepa samma variant för en sammanhängande yta. Dölj skarvar mellan olika motiv med drivor, låga buskar eller murar.
- Använd `SM_Granary_Raised_01` eller snövarianten som en stängd exteriör. Sätt `SM_Steps_Granary_01` på samma markhöjd framför dörren, ungefär 205 cm från byggnadens mitt. Det översta steget är cirka 84 cm högt.
- Prova att kombinera ett stall från Croft med en trasig kallmur från March. Placera hö och en vattenho under taket och gruppera granarna i olika höjder runt gården.

### Vinterruiner

- Sök efter `Snow` under `Content/Art/Environment`. Använd `SM_House_Snow_Hearth_01` för en taklös stuga med härd eller börja med `SM_Corner_Snow_Cabin_01` och `SM_Corner_Snow_Stone_01`. De är fristående modeller med öppna passager. Lägg dem direkt i en befintlig WFC-ruta.
- Bygg vidare längs en 400 cm linje med `Wall_Snow_Logs`, `Wall_Snow_Breach` och `Wall_Snow_Shutter`. Måtten anger bygglinjen. Snödrivor, stenar och utstickande ändar får överlappa vid skarvarna. Dörr och karm har separata pivoter i mitten av nederkanten.
- Småhjul, drivor och löst bråte saknar blockerande kollision. Sänk en lös snödriva någon centimeter i marken för att dölja skarven. Välj mellan helt hjul, knäckt hjul och större kvarnhjul.
- Kombinera `Window_Snow_Lancet`, `Pillar_Snow_Cinquefoil` och `Door_Snow_Fallen` för en kapellruin. Reliefen återkommer på vägaltaret. Klockan är statisk. [winter_relief.py](Tools/Blender/winter_relief.py) körs automatiskt av [winter.py](Tools/Blender/winter.py).
- Snön är modellerad för upprätt placering. Rotera kring Z för variation. [Winter](SourceArt/Environment/Winter) innehåller Blender-filen, FBX-filer, texturer och exakta yttermått. `-Pack=Winter` uppdaterar modellerna. Importera om ändrade texturer separat.

### När du bygger

- Sök efter funktion under `Content/Art/Environment`. Exempelvis finns mat från både marknaden och värdshuset i `Props/Food`. Samlingsnamnen används i showroomet och i [källbiblioteket](SourceArt/Environment).
- Snäpp timmer- och stenväggar i steg om 100 cm. Fem sektioner på 400 cm täcker en WFC-ruta. Våningshöjden för Timber är 320 cm och för Vault 400 cm. Kombinera `Wall_Passage_400` med `Door_Ironbound_160` eller lämna öppet. Taknocken går längs Y. Takets 400/200 anger längden, med taksprång på sidorna.
- De första 257 tilläggen har pivot på underkant. För golven i de första 257 tilläggen anger du negativt Z motsvarande höjden i respektive `catalog.json` för att lägga högsta punkten vid noll. Stenarnas ytor varierar något. Sätt sarkofaglocket 88 cm över basens origo och kistlocket cirka 46 cm över träkistans.
- `BP_*_Lit_01` i Assemblies ger lokalt ljus. Motsvarande SM är fristående modeller. Eldstäderna i Camp visar glöd eller aska. Fällorna, kistorna, dörrarna och spåren är statisk scenografi utan skade-, öppnings- eller annan spelmekanik.
- Dra en `MI_Decal_*` från `Environment/Decals` till en yta. Rikta projektionen in mot underlaget. Börja med Decal Size X runt 5–10 cm för att minska genomslag på närliggande objekt. Y och Z styr utbredningen. För mindre märken som handavtryck kan 14 cm i Y och Z passa. Välj Fresh eller Dried för blod. Maskerna finns under `Textures/Decals`.
- De större föremålen har förenklad kollision. Kontrollera passager i din egen karta och välj NoCollision för ren dekor vid behov.

### Återskapa en samling

1. Kör exempelvis `blender -b --factory-startup --python-exit-code 1 -P Tools/Blender/collection_builder.py -- Tavern --preview` från projektroten. Detta ersätter samlingens blend, FBX och catalog.json. Spara egna modelländringar separat först. Förhandsbilderna normaliserar objektstorlek. Maskerna byggs separat med [battle_marks.py](Tools/Blender/battle_marks.py).
2. Kör [import_collections.py](Tools/Unreal/import_collections.py) via Unreal Editors ExecutePythonScript. Standardläget importerar saknade modeller och kontrollerar alla manifest. Startargumentet `-Pack=Tavern` importerar om hela den angivna samlingen. Måtten är i cm. En lista i collision anger separata konvexa kroppar i meter. Behåll UCX vid återimport.
3. Kör [projected_traces.py](Tools/Unreal/projected_traces.py) för dekalernas master och instanser. Redan importerade masktexturer kräver egen Reimport om bildfilerna ändras.
4. Kör [art_library.py](Tools/Unreal/art_library.py) för att ersätta showroomet från manifesten. Spara egna utställningar som separata kartor.

## Standard vid utökning

1. Läs [ART_DIRECTION.md](ART_DIRECTION.md). Välj mapp efter funktion. Använd engelska sökbara namn med prefixen SM, BP, M, MI, T och NS. Exempelvis `SM_Barrel_Wood_03` eller `SM_Floor_Stone_400x400_04`. Lägg bara till en kategori när den faktiskt används.
2. En Unreal-enhet är en centimeter. Kontrollera skala mot Manny vid 1,1,1. Sätt pivot i markkontakten, väggfästet eller greppet. Placera golvets ovansida vid Z = 0. Delar i en grupp kan dela lokalt origo. Testa snäppning och orientering mot intilliggande delar.
3. Använd enkel kollision på stora föremål. Låt textilier, småprylar och VFX lämna gångvägen fri. Kontrollera kanal för MovementGround på spelbara golv. Befintliga rum har separata kollisionsvolymer. Undvik dubbla hinder där.
4. Skapa en instans av `M_Surface` för vanliga ytor. Välj Albedo, Normal, Tint, Metallic och Roughness. Utgå från Slate, Limestone, Oak, Linen, Oxide eller Brass. Behåll specialmaterial för bland annat eld och rök. Bedöm LOD eller Nanite utifrån faktisk kostnad.
5. Behåll redigerbara källor under `SourceArt` och importera via Unreal. [art_paths.json](Tools/Unreal/art_paths.json) kopplar tidigare källnamn till nuvarande paket. De gamla sökvägarna i manifestet är identifierare. Nya samlingar läses från sina egna catalog.json. Undvik manuella flyttar av uasset-filer.
6. Kontrollera referenser, material och skala i Unreal, testa kollision och granska i spelkameran. Öppna showroomet igen efter sparning. Starta `Tools/Unreal/art_library.py` i en full Unreal Editor-session för att bygga om showroomet. Det ersätter utställningens placeringar och återanvänder standardmaterialen. Ange `-RebuildSurfaces` för att även bygga om standardmaterialen. Ange `-VerifyGallery` vid editorstart för enbart verifiering med skriptet.

## Modellregister för grundbiblioteket

Mått är avrundade lokala yttermått före placering och rotation. Gamla namn hjälper vid sökning i källfilerna.

### 01 Tabletop

| Modell | Tidigare namn | Mått X × Y × Z i cm | Under Art |
|---|---|---|---|
| [SM_Basket_Fruit_01](Content/Art/Environment/Props/Food/SM_Basket_Fruit_01.uasset) | `SM_CH_Harvest` | 88 × 85 × 61 | `Environment/Props/Food` |
| [SM_Book_Journal_01](Content/Art/Environment/Props/Books/SM_Book_Journal_01.uasset) | `SM_JS_Codex` | 51 × 62 × 21 | `Environment/Props/Books` |
| [SM_Books_Stack_01](Content/Art/Environment/Props/Books/SM_Books_Stack_01.uasset) | `SM_CH_Stack` | 113 × 46 × 43 | `Environment/Props/Books` |
| [SM_Bowl_Wood_01](Content/Art/Environment/Props/Tableware/SM_Bowl_Wood_01.uasset) | `SM_JS_Bowl` | 35 × 35 × 13 | `Environment/Props/Tableware` |
| [SM_Bread_Loaves_01](Content/Art/Environment/Props/Food/SM_Bread_Loaves_01.uasset) | `SM_CH_Bread` | 69 × 51 × 22 | `Environment/Props/Food` |
| [SM_Cups_Clay_01](Content/Art/Environment/Props/Tableware/SM_Cups_Clay_01.uasset) | `SM_CH_Cups` | 42 × 62 × 16 | `Environment/Props/Tableware` |
| [SM_Fruit_Mixed_01](Content/Art/Environment/Props/Food/SM_Fruit_Mixed_01.uasset) | `SM_CH_Fruit` | 34 × 31 × 28 | `Environment/Props/Food` |
| [SM_Jug_Clay_01](Content/Art/Environment/Props/Pottery/SM_Jug_Clay_01.uasset) | `SM_CH_Decanter` | 50 × 43 × 50 | `Environment/Props/Pottery` |
| [SM_Letters_Writing_01](Content/Art/Environment/Props/Books/SM_Letters_Writing_01.uasset) | `SM_CH_Letters` | 173 × 64 × 17 | `Environment/Props/Books` |
| [SM_Pot_Incense_01](Content/Art/Environment/Props/Pottery/SM_Pot_Incense_01.uasset) | `SM_JS_Porcelain` | 24 × 23 × 58 | `Environment/Props/Pottery` |

### 02 Props

| Modell | Tidigare namn | Mått X × Y × Z i cm | Under Art |
|---|---|---|---|
| [SM_Bag_Tied_01](Content/Art/Environment/Props/Containers/SM_Bag_Tied_01.uasset) | `SM_JS_Satchel` | 88 × 56 × 39 | `Environment/Props/Containers` |
| [SM_Barrel_Wood_01](Content/Art/Environment/Props/Barrels/SM_Barrel_Wood_01.uasset) | `SM_CH_Cask` | 106 × 105 × 126 | `Environment/Props/Barrels` |
| [SM_Barrel_Wood_02](Content/Art/Environment/Props/Barrels/SM_Barrel_Wood_02.uasset) | `Barrel` | 108 × 108 × 121 | `Environment/Props/Barrels` |
| [SM_Bucket_Wood_01](Content/Art/Environment/Props/Containers/SM_Bucket_Wood_01.uasset) | `SM_CH_Pail` | 76 × 76 × 116 | `Environment/Props/Containers` |
| [SM_Chest_Wood_01](Content/Art/Environment/Props/Chests/SM_Chest_Wood_01.uasset) | `SM_CH_Coffer` | 181 × 101 × 109 | `Environment/Props/Chests` |
| [SM_Firewood_Stack_01](Content/Art/Environment/Props/Tools/SM_Firewood_Stack_01.uasset) | `SM_CH_Logs` | 120 × 66 × 59 | `Environment/Props/Tools` |
| [SM_Rack_Spears_01](Content/Art/Environment/Props/Tools/SM_Rack_Spears_01.uasset) | `SM_EV_Spears` | 211 × 93 × 259 | `Environment/Props/Tools` |
| [SM_Rope_Coil_01](Content/Art/Environment/Props/Tools/SM_Rope_Coil_01.uasset) | `SM_JS_Cord` | 56 × 52 × 119 | `Environment/Props/Tools` |
| [SM_Sack_Grain_01](Content/Art/Environment/Props/Containers/SM_Sack_Grain_01.uasset) | `SM_CH_Grain` | 71 × 71 × 75 | `Environment/Props/Containers` |

### 03 Furniture

| Modell | Tidigare namn | Mått X × Y × Z i cm | Under Art |
|---|---|---|---|
| [SM_Bed_Frame_01](Content/Art/Environment/Furniture/Beds/SM_Bed_Frame_01.uasset) | `SM_CH_BedFrame` | 193 × 325 × 169 | `Environment/Furniture/Beds` |
| [SM_Bed_Mattress_01](Content/Art/Environment/Furniture/Beds/SM_Bed_Mattress_01.uasset) | `SM_CH_Mattress` | 170 × 294 × 37 | `Environment/Furniture/Beds` |
| [SM_Bed_Pillows_01](Content/Art/Environment/Furniture/Beds/SM_Bed_Pillows_01.uasset) | `SM_CH_Pillows` | 152 × 71 × 41 | `Environment/Furniture/Beds` |
| [SM_Bed_Quilt_01](Content/Art/Environment/Furniture/Beds/SM_Bed_Quilt_01.uasset) | `SM_CH_Quilt` | 199 × 246 × 87 | `Environment/Furniture/Beds` |
| [SM_Bench_Wood_01](Content/Art/Environment/Furniture/Benches/SM_Bench_Wood_01.uasset) | `SM_EV_Bench` | 284 × 67 × 72 | `Environment/Furniture/Benches` |
| [SM_Bookshelf_Filled_01](Content/Art/Environment/Furniture/Shelves/SM_Bookshelf_Filled_01.uasset) | `SM_CH_Books` | 216 × 78 × 280 | `Environment/Furniture/Shelves` |
| [SM_Shelf_Wall_Long_01](Content/Art/Environment/Furniture/Shelves/SM_Shelf_Wall_Long_01.uasset) | `SM_JS_LongShelf` | 184 × 31 × 51 | `Environment/Furniture/Shelves` |
| [SM_Shelf_Wall_Short_01](Content/Art/Environment/Furniture/Shelves/SM_Shelf_Wall_Short_01.uasset) | `SM_JS_Shelf` | 122 × 36 × 39 | `Environment/Furniture/Shelves` |
| [SM_Stool_Wood_01](Content/Art/Environment/Furniture/Chairs/SM_Stool_Wood_01.uasset) | `SM_JS_Stool` | 51 × 51 × 62 | `Environment/Furniture/Chairs` |
| [SM_Table_Writing_01](Content/Art/Environment/Furniture/Tables/SM_Table_Writing_01.uasset) | `SM_JS_Desk` | 295 × 107 × 101 | `Environment/Furniture/Tables` |

### 04 Lighting

| Modell | Tidigare namn | Mått X × Y × Z i cm | Under Art |
|---|---|---|---|
| [SM_Candelabrum_Iron_01](Content/Art/Environment/Lighting/Candles/SM_Candelabrum_Iron_01.uasset) | `SM_CH_Candelabrum` | 88 × 88 × 165 | `Environment/Lighting/Candles` |
| [SM_Candle_Cluster_01](Content/Art/Environment/Lighting/Candles/SM_Candle_Cluster_01.uasset) | `SM_LC_Votive` | 37 × 24 × 50 | `Environment/Lighting/Candles` |
| [SM_Candle_Short_01](Content/Art/Environment/Lighting/Candles/SM_Candle_Short_01.uasset) | `SM_JS_Stub` | 22 × 18 × 14 | `Environment/Lighting/Candles` |
| [SM_Candle_Tall_01](Content/Art/Environment/Lighting/Candles/SM_Candle_Tall_01.uasset) | `SM_JS_Pillar` | 23 × 18 × 30 | `Environment/Lighting/Candles` |
| [SM_Fireplace_Flames_01](Content/Art/Environment/Lighting/Fireplaces/SM_Fireplace_Flames_01.uasset) | `SM_CH_Flames` | 97 × 52 × 114 | `Environment/Lighting/Fireplaces` |
| [SM_Fireplace_Stone_01](Content/Art/Environment/Lighting/Fireplaces/SM_Fireplace_Stone_01.uasset) | `SM_CH_Fireplace` | 375 × 177 × 218 | `Environment/Lighting/Fireplaces` |
| [SM_Smoke_Incense_01](Content/Art/Environment/Lighting/Incense/SM_Smoke_Incense_01.uasset) | `SM_JS_Vapour` | 16 × 9 × 58 | `Environment/Lighting/Incense` |
| [SM_Torch_Wood_01](Content/Art/Environment/Lighting/Torches/SM_Torch_Wood_01.uasset) | `Torch` | 41 × 24 × 73 | `Environment/Lighting/Torches` |
| [SM_Wax_Drips_01](Content/Art/Environment/Lighting/Candles/SM_Wax_Drips_01.uasset) | `SM_JS_Runoff` | 14 × 8 × 23 | `Environment/Lighting/Candles` |

### 05 Decorations

| Modell | Tidigare namn | Mått X × Y × Z i cm | Under Art |
|---|---|---|---|
| [SM_Banner_Hanging_01](Content/Art/Environment/Decorations/Banners/SM_Banner_Hanging_01.uasset) | `SM_EV_Pennon` | 286 × 30 × 384 | `Environment/Decorations/Banners` |
| [SM_Cloth_Table_01](Content/Art/Environment/Decorations/Textiles/SM_Cloth_Table_01.uasset) | `SM_JS_Pall` | 140 × 90 × 8 | `Environment/Decorations/Textiles` |
| [SM_Curtain_Red_01](Content/Art/Environment/Decorations/Curtains/SM_Curtain_Red_01.uasset) | `SM_CH_Curtain` | 152 × 18 × 293 | `Environment/Decorations/Curtains` |
| [SM_Inlay_Compass_01](Content/Art/Environment/Decorations/Inlays/SM_Inlay_Compass_01.uasset) | `SM_EV_Seal` | 528 × 528 × 6 | `Environment/Decorations/Inlays` |
| [SM_Map_Framed_01](Content/Art/Environment/Decorations/WallArt/SM_Map_Framed_01.uasset) | `SM_CH_Map` | 173 × 11 × 139 | `Environment/Decorations/WallArt` |
| [SM_Rubble_Stone_01](Content/Art/Environment/Debris/Stone/SM_Rubble_Stone_01.uasset) | `SM_EV_Scree` | 214 × 80 × 19 | `Environment/Debris/Stone` |
| [SM_Rug_Round_01](Content/Art/Environment/Decorations/Rugs/SM_Rug_Round_01.uasset) | `SM_JS_Medallion` | 300 × 300 × 4 | `Environment/Decorations/Rugs` |
| [SM_Rug_Runner_01](Content/Art/Environment/Decorations/Rugs/SM_Rug_Runner_01.uasset) | `SM_CH_Runner` | 343 × 600 × 6 | `Environment/Decorations/Rugs` |
| [SM_Rug_Woven_01](Content/Art/Environment/Decorations/Rugs/SM_Rug_Woven_01.uasset) | `SM_CH_HearthMat` | 302 × 170 × 4 | `Environment/Decorations/Rugs` |

### 06 Weapons

| Modell | Tidigare namn | Mått X × Y × Z i cm | Under Art |
|---|---|---|---|
| [SM_Axe_Betrayer](Content/Art/Weapons/Axes/SM_Axe_Betrayer.uasset) | `SM_Betrayer` | 159 × 24 × 86 | `Weapons/Axes` |
| [SM_Axe_NexusReaver](Content/Art/Weapons/Axes/SM_Axe_NexusReaver.uasset) | `SM_NexusReaver` | 143 × 14 × 69 | `Weapons/Axes` |
| [SM_Axe_Runic_01](Content/Art/Weapons/Axes/SM_Axe_Runic_01.uasset) | `axeRune_low` | 66 × 10 × 142 | `Weapons/Axes` |

### 07 Ritual

| Modell | Tidigare namn | Mått X × Y × Z i cm | Under Art |
|---|---|---|---|
| [SM_Longship_Funeral_01](Content/Art/Environment/Props/Ritual/SM_Longship_Funeral_01.uasset) | `SM_EV_Longship` | 980 × 274 × 394 | `Environment/Props/Ritual` |
| [SM_Plinth_Stone_01](Content/Art/Environment/Props/Ritual/SM_Plinth_Stone_01.uasset) | `SM_EV_Bier` | 899 × 373 × 57 | `Environment/Props/Ritual` |
| [SM_Sword_Ceremonial_01](Content/Art/Environment/Props/Ritual/SM_Sword_Ceremonial_01.uasset) | `SM_EV_Oathblade` | 266 × 150 × 30 | `Environment/Props/Ritual` |

### 08 Floors

| Modell | Tidigare namn | Mått X × Y × Z i cm | Under Art |
|---|---|---|---|
| [SM_Floor_Stone_400x400_01](Content/Art/Environment/Architecture/Floors/SM_Floor_Stone_400x400_01.uasset) | `SM_EV_Flags0` | 400 × 400 × 18 | `Environment/Architecture/Floors` |
| [SM_Floor_Stone_400x400_02](Content/Art/Environment/Architecture/Floors/SM_Floor_Stone_400x400_02.uasset) | `SM_EV_Flags1` | 400 × 400 × 18 | `Environment/Architecture/Floors` |
| [SM_Floor_Stone_400x400_03](Content/Art/Environment/Architecture/Floors/SM_Floor_Stone_400x400_03.uasset) | `SM_EV_Flags2` | 400 × 400 × 18 | `Environment/Architecture/Floors` |
| [SM_Floor_Study_01](Content/Art/Environment/Architecture/Floors/SM_Floor_Study_01.uasset) | `SM_JS_Floor` | 1072 × 800 × 24 | `Environment/Architecture/Floors` |
| [SM_Floor_Wood_400x400_01](Content/Art/Environment/Architecture/Floors/SM_Floor_Wood_400x400_01.uasset) | `SM_CH_Boards` | 400 × 400 × 25 | `Environment/Architecture/Floors` |

### 09 Architecture

| Modell | Tidigare namn | Mått X × Y × Z i cm | Under Art |
|---|---|---|---|
| [SM_Beam_Truss_01](Content/Art/Environment/Architecture/Beams/SM_Beam_Truss_01.uasset) | `SM_CH_Truss` | 61 × 204 × 307 | `Environment/Architecture/Beams` |
| [SM_Door_Wood_01](Content/Art/Environment/Architecture/Doors/SM_Door_Wood_01.uasset) | `SM_CH_Door` | 338 × 71 × 310 | `Environment/Architecture/Doors` |
| [SM_Gate_Arched_01](Content/Art/Environment/Architecture/Doors/SM_Gate_Arched_01.uasset) | `SM_EV_Gate` | 425 × 53 × 498 | `Environment/Architecture/Doors` |
| [SM_Pillar_Masonry_01](Content/Art/Environment/Architecture/Pillars/SM_Pillar_Masonry_01.uasset) | `SM_JS_PillarBase` | 50 × 52 × 362 | `Environment/Architecture/Pillars` |
| [SM_Pillar_Stone_01](Content/Art/Environment/Architecture/Pillars/SM_Pillar_Stone_01.uasset) | `SM_EV_Pier` | 179 × 181 × 572 | `Environment/Architecture/Pillars` |
| [SM_Wall_Arched_01](Content/Art/Environment/Architecture/Walls/SM_Wall_Arched_01.uasset) | `SM_EV_Bay` | 646 × 101 × 605 | `Environment/Architecture/Walls` |
| [SM_Wall_Dungeon_01](Content/Art/Environment/Architecture/Walls/SM_Wall_Dungeon_01.uasset) | `Dungeon_Full_Wall_1` | 430 × 59 × 405 | `Environment/Architecture/Walls` |
| [SM_Wall_Plaster_01](Content/Art/Environment/Architecture/Walls/SM_Wall_Plaster_01.uasset) | `SM_JS_Plaster` | 649 × 35 × 364 | `Environment/Architecture/Walls` |
| [SM_Wall_StoneLow_400_01](Content/Art/Environment/Architecture/Walls/SM_Wall_StoneLow_400_01.uasset) | `SM_CH_Low` | 400 × 49 × 74 | `Environment/Architecture/Walls` |
| [SM_Window_Rose_01](Content/Art/Environment/Architecture/Windows/SM_Window_Rose_01.uasset) | `SM_EV_Wheel` | 404 × 48 × 405 | `Environment/Architecture/Windows` |
