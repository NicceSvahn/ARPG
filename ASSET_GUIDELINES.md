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

## Standard vid utökning

1. Läs [ART_DIRECTION.md](ART_DIRECTION.md). Välj mapp efter funktion. Använd engelska sökbara namn med prefixen SM, BP, M, MI, T och NS. Exempelvis `SM_Barrel_Wood_03` eller `SM_Floor_Stone_400x400_04`. Lägg bara till en kategori när den faktiskt används.
2. En Unreal-enhet är en centimeter. Kontrollera skala mot Manny vid 1,1,1. Sätt pivot i markkontakten, väggfästet eller greppet. Placera golvets ovansida vid Z = 0. Delar i en grupp kan dela lokalt origo. Testa snäppning och orientering mot intilliggande delar.
3. Använd enkel kollision på stora föremål. Låt textilier, småprylar och VFX lämna gångvägen fri. Kontrollera kanal för MovementGround på spelbara golv. Befintliga rum har separata kollisionsvolymer. Undvik dubbla hinder där.
4. Skapa en instans av `M_Surface` för vanliga ytor. Välj Albedo, Normal, Tint, Metallic och Roughness. Utgå från Slate, Limestone, Oak, Linen, Oxide eller Brass. Behåll specialmaterial för bland annat eld och rök. Bedöm LOD eller Nanite utifrån faktisk kostnad.
5. Behåll redigerbara källor under `SourceArt` och importera via Unreal. [art_paths.json](Tools/Unreal/art_paths.json) kopplar tidigare källnamn till nuvarande paket. De gamla sökvägarna i manifestet är identifierare. Uppdatera manifestet och kategoriseringen i [art_library.py](Tools/Unreal/art_library.py) för nya modeller. Undvik manuella flyttar av uasset-filer.
6. Kontrollera referenser, material och skala i Unreal, testa kollision och granska i spelkameran. Öppna showroomet igen efter sparning. Starta `Tools/Unreal/art_library.py` i en full Unreal Editor-session för att bygga om showroomet. Det ersätter utställningens placeringar och uppdaterar standardmaterialen. Ange `-VerifyGallery` vid editorstart för enbart verifiering med skriptet.

## Modellregister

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
