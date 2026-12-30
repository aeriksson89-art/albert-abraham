# Rutin: 10 avsnitt per dag, i två körningar med 5 i varje

Facebook-sidan Albert & Abraham. Allt tittaren ser och hör är på engelska.

1. Hämta main. Nästa avsnitt är de lägsta numren i `avsnitt.md` som inte har `ko/<nr>/video.mp4`. Ta fem. Listan slutar på 127 (ett avsnitt lades till 30 december 2026), så den är klar först när 127 finns, även om det står 126 någon annanstans.
   Läs också `statistik.md` om den finns: den visar hur publicerade avsnitt har gått och kan ge idéer till krok och upplägg. Dra inga slutsatser av avsnitt med under 100 visningar och ändra inte ordningen i listan på egen hand.
2. Sök och kontrollera varje påstående mot minst två bra källor. Det som inte går att belägga tas bort. Skriv källorna i meta.json.
3. Skriv `motor/ep<nr>/script.json` (som ep18): 190-215 ord, 8-9 scener, en fråga som krok, de tre traditionerna, vetenskapen, öppet slut. Filmen måste bli under 88 sekunder, annars tar Facebook inte emot den som Reel. Svåra namn får ljudstavning i "say": {"Namn": "uttal"}.
   Säg vad traditionerna lär ("In Islam...", "Christians believe...") och vad forskningen visar. Ta aldrig ställning, håna ingen och sätt inga påhittade ord i någons mun. Citat: korta och belagda.
4. Skriv `motor/ep<nr>/scenes.js` (som ep18, hjälpfunktioner i engine.js). En egen bildidé per scen, inte kopior av ep18. Rubriker y 380-540, bild y 560-1250, text i bild sköts av motorn. Inga ansikten. Avbilda aldrig profeter eller Gud, och rita inga verkliga personer: använd symboler, föremål och platser.
5. Lägg omslag i `motor/mall.py`: funktion + raden 'E<nr>' i AVSNITT.
6. `BARA_ROST=1 bash motor/bygg.sh <nr>`, sedan stillbilder: `python3 motor/rec.py ep<nr> still 3 12 ...` (en per scen). Titta på dem och på omslaget. Rätta överlapp, avklippt text och fel. Kör sedan `BARA_FILM=1 bash motor/bygg.sh <nr>`.
7. `ko/<nr>/meta.json` som i ko/18: godkand true, publiceras = nästa lediga tid i svensk tid (format 2026-12-27T09:00). Dagens tio tider: 09:00, 10:30, 12:00, 13:30, 15:00, 16:30, 18:00, 19:30, 21:00, 22:30. Utgå från den senaste `publiceras` i alla `ko/*/meta.json` och fortsätt med tiderna direkt efter den, i nummerordning, även över till nästa dag. Första tiden ska ligga minst 3 timmar framåt. Titel högst 90 tecken och slutar med "| Episode <nr>".
8. Committa och pusha till main efter varje avsnitt. Då schemalägger GitHub det på Facebook.
9. Kontrollera att `status.json` på main har fått avsnitten. Rapportera kort på svenska: vilka som gjorts, när de går ut, länkar till källor och om något stoppade.

Klarar du inte ett avsnitt med godkänd kvalitet eller belagda fakta: hoppa inte över i tysthet, säg vilket och varför. Rör aldrig nycklar eller hemligheter. Ändra inte gamla avsnitt eller status.json.
