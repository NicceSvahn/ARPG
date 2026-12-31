# TestGame – visuell riktning

Målet är mörk, målerisk fantasy med trovärdiga material och ett tydligt formspråk från spelkameran. Prioritera kvalitet framför produktionstakt. När en miljö blir stor ska den delas upp i mindre delar som granskas med samma omsorg som ett enskilt föremål.

## Godkända referenser

| Referens | Vad den visar | Källor |
|---|---|---|
| Leahs dagbok | Rött läder, skiktat papper, sömmar, beslag, slitage och relief. Boken ska dra blicken till sig även på spelavstånd. | [Blender](SourceArt/Environment/JournalStudy/JournalStudy.blend) · [Unreal](Content/Blueprints/Maps/Environment/JournalStudy/L_JournalStudy.umap) |
| Stearinljusen | Tre brinnstadier, olika lutning och tjocklek, sammanhängande smält vax, sotiga vekar och varm glöd. | [Blender](SourceArt/Environment/Props/LeahCandles/LeahCandles.blend) · [Unreal](Content/Art/Environment/Lighting/Candles/SM_Candle_Cluster_01.uasset) |

Studera både helheten och närbilden. Lokala Blender-renderingar finns i `SourceArt/Previews` som `JS_Study.png`, `JS_Binding.png`, `LC_Game.png` och `LC_Detail.png`. Förhandsbilderna kan saknas efter utcheckning. Öppna då källfilerna. [Ljusens byggskript](Tools/Blender/leah_candles.py) och [dagbokshörnans byggskript](Tools/Blender/journal_study.py) visar tekniken. Använd [Leahs färdiga rum i Unreal](Content/Blueprints/Maps/Environment/LeahChamber/L_LeahChamber.umap) och [Blender-scenen](SourceArt/Environment/LeahChamber/LeahChamber.blend) som referenser för planlösning, möblering och fria gångvägar. Rummen delar modeller och material i [det gemensamma biblioteket](ASSET_GUIDELINES.md). Behåll de ursprungliga källnamnen i Blender och använd bibliotekets sökvägar i Unreal. Dagbokshörnan och ljusen sätter kvalitetsnivån.

## Form och material

- Börja med silhuett, tyngd och konstruktion. Ge varje viktigt föremål en igenkännbar detalj. Låt ett fåtal stora former bära motivet och spara de finaste detaljerna till närbilden.
- Modellera hur materialet beter sig. Vax samlas, stelnar och rinner över en kant. Tyg vilar mot underlaget, komprimeras under föremål och hänger i veck. Trä har fiberriktning, ändträ, infästningar och ojämnt nötta kanter.
- Variera proportioner, rytm och placering utifrån användning. Undvik upprepade grundformer, perfekta cylindrar, likformiga droppar och mekaniskt jämna veck.
- Bygg färg i flera skalor. Använd stora tonvariationer, lokala skuggor i fördjupningar och sparsamma repor vid kontaktpunkter. Låt grovhet, glans och relief skilja materialen åt. Undvik generellt brus över alla ytor.
- Använd skulptering, sammanfogad geometri, målade färgövergångar eller bakade detaljer där de gör skillnad. Bevara silhuetten vid optimering. Tekniken väljs efter motivet.

## Ljus och komposition

Håll omgivningen dämpad med jordtoner, djupa skuggor och mjukare kallt fyllnadsljus. Varmt ljus hör hemma runt vekar, glöd och eldstäder. Vaxet är ljusast vid lågan och mörknar nedåt. Låt blickfånget ha tydlig lokal kontrast och ge spelaren lugna ytor att röra sig på. Anpassa rök, fladdrande lågor och glöd till motivets skala.

## Granskning före leverans

1. Jämför silhuett, proportioner och fördelning av ljusa och mörka partier med referenserna i rätt kameravinkel.
2. Inspektera närbilder av de viktigaste föremålen. Korrigera genomskärningar, svävande delar, upprepningar, hårda övergångar och felvända fibrer.
3. Återanvänd godkända modeller och material. Behåll källor och redigerbara delar. Undvik att skriva över referenserna vid iteration.
4. Öppna sparade Unreal-tillgångar på nytt och kontrollera material samt skala. För spelbara kartor, testa GameMode, PlayerStart, kamera, rörelse och MovementGround. Kontrollera aktuella WFC-mått i projektet när en tile ingår.
5. Bedöm helst ljus, färg och effekter i renderad spelvy. Märk Blender-bilder och beskriv vad som faktiskt har verifierats. Ett test med NullRHI verifierar inte den visuella upplevelsen.
