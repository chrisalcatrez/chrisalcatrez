# Threads nach der Vorgabe vom 07.10.2026: Hook als Ergebnis (1 Zahl + 1 Kontrast, hoechstens 12 Woerter),
# dann Beleg, eine Erkenntnis, ein Takeaway-Satz (ohne Ich, zum Weiterschicken), zuletzt genau eine Frage.
# MUSTER: Beitraege 15 bis 22 (08. bis 11.10.2026). RESERVE: weitere Varianten je Thema (Fall, These, Story),
# frei ab dem Datum in frei_ab; nach dem Einplanen verwendet='TT.MM.JJJJ' setzen. Neue Reserve-Varianten haengt die
# taegliche Aufgabe hier an. Alle Texte sind mit gen.check_text() geprueft und hoechstens 500 Zeichen lang.
LINK = 'https://chrisalcatrez.de'

MUSTER = [
 dict(n=15, d='2026-10-08', t='09:12', f='Geschichte', feld='Betrug', var='Story',
      thema='Köder-Wallet: fremde Seed-Phrase unter meinem Video, 10 $ TRX-Gebühr nach Minuten weg',
      text="""Fremde Wallet, fünfstellig voll. Meine 10 $ Gebühr: nach Minuten weg.

Die 12 Wörter standen unter einem Video auf meinem alten YouTube-Kanal. „Wallet gefunden, wer hilft mir?“ Ich hab sie eingegeben. Das Guthaben stand da, in USDT.

Zum Auszahlen fehlte Gebühr in TRX. 10 $ rein. Weg. Wieder 10 $. Wieder weg.

Die Wallet war der Köder, die Gebühr sein Verdienst. Bewegen kann das Geld nur er.

Wer eine Seed-Phrase verschenkt, hat die Wallet nie verloren.

Hättest du die 10 $ riskiert?"""),

 dict(n=16, d='2026-10-08', t='18:48', f='Nischenmythos', feld='Betrug', var='Fall',
      thema='Fall aus der Community: „USDT“ in der Wallet, Verkaufswert 0 € (USDTS, USDCF, selbstgebaute Token)',
      text="""„USDT“ in der Wallet. Verkaufswert: 0 €.

Ein Teilnehmer bat mich um Hilfe, seine Coins ließen sich nirgends verkaufen. Sie hießen USDTS und USDCF.

Selbstgebaute Token. Name wie ein Stablecoin, dahinter keine Börse, kein Markt, kein Käufer.

Einen Token baut jeder in Minuten und nennt ihn, wie er will. Der Name im Wallet-Bildschirm beweist null. Die Zahl dahinter auch.

Ohne Börse, die ihn handelt, ist ein Token nur ein Name.

Hattest du schon mal einen Coin, den du nirgends loswurdest?"""),

 dict(n=17, d='2026-10-09', t='08:36', f='Aufzählung', feld='Betrug', var='Fall',
      thema='Vier Sätze des falschen Traders: dieselbe Gebühr zwei-, dreimal an eine Solana-Adresse, null Auszahlung',
      text="""Drei Begründungen, eine Gebühr, null Auszahlung.

Fake-Account eines bekannten Traders, Gebühr für den „Trading-Bot“ an eine Solana-Adresse. Zwei-, dreimal gezahlt.

1. „Netzwerkschwankungen, erneut senden.“
2. „Internetstörung, die Zahlung kam nie an.“
3. „Der Bot verlangt vor dem Trade eine Gebühr.“
4. Als ich ihn Betrüger nannte: „Dann trade ich nie wieder für dich.“

Satz 4 war der erste wahre.

Eine Gebühr, die zweimal fällig wird, ist keine Gebühr.

Bei welchem Satz wärst du ausgestiegen?"""),

 dict(n=18, d='2026-10-09', t='19:07', f='Statement', feld='Psychologie', var='These',
      thema='„Selbst schuld“ unter dem ersten Beitrag: stimmt, Preis 70.000 $, darum steht es hier',
      text="""„Selbst schuld“ stand unter meinem Beitrag. Stimmt. Preis: 70.000 $.

Keiner hat mich gezwungen. Die App hab ich selbst geladen, die Gebühr selbst gezahlt, den Coin selbst gekauft. Jedes Mal mein Finger.

Dazu stand da: erfunden. Erfunden wäre billiger gewesen.

Darum steht das hier. Selbst schuld hat mich 70.000 $ gekostet. Bei dir darf es ein Beitrag bleiben.

Was hat dich dein teuerstes „selbst schuld“ gekostet?"""),

 dict(n=19, d='2026-10-10', t='09:44', f='Erfolgsgeschichte', feld='Einstieg', var='Story',
      thema='Damals–Heute: Influencer-Coins, jeder endete im Rug Pull (einer 5.000 $), heute nur, was ich in zwei Sätzen erklären kann',
      text="""Jeder meiner Influencer-Coins endete im Rug Pull. Einer kostete 5.000 $.

Jedes Mal ein bekanntes Gesicht, jedes Mal dasselbe Ende: Die Macher verkauften auf einmal, der Kurs fiel senkrecht, die Käufer hielten den Rest.

Heute kaufe ich nur, was ich in zwei Sätzen erklären kann. Satz eins: wer den Coin gemacht hat und wie viel er selbst hält.

Reichweite ist kein Beleg. Ein Gesicht hält keinen Kurs.

Würdest du 5.000 € in einen Coin stecken, nur weil jemand mit 100.000 Followern ihn empfiehlt?"""),

 dict(n=20, d='2026-10-10', t='18:53', f='Thread (Schritt-für-Schritt)', feld='Betrug', var='Fall',
      thema='Die Falle mit der öffentlichen Seed-Phrase in vier Schritten (Thread, Link in der vorletzten Antwort, Frage am Ende)',
      text="""Fünfstelliges Guthaben, Seed-Phrase öffentlich im Kommentar. Die Falle in 4 Schritten.""",
      thread=[
        """1. Der Köder. Unter Videos und in Gruppen postet jemand seine 12 Wörter: „Wallet gefunden, wer hilft mir beim Abheben?“ Wer sie eingibt, sieht ein Guthaben in USDT auf dem Tron-Netzwerk.""",
        """2. Die Sperre. Die Wallet gehört weiter dem Betrüger. Auf Tron lassen sich die Rechte am Konto auf einen anderen Schlüssel übertragen. Deine 12 Wörter öffnen die Tür. Bewegen darf nur er.""",
        """3. Die Gebühr. Fürs Auszahlen braucht das Konto TRX. Du zahlst ein paar Dollar ein, ein Bot räumt sie in Minuten ab. Du zahlst wieder. Das ist das ganze Geschäft, mit vielen Leuten gleichzeitig.""",
        """4. Der Trick. Die Falle fängt nur Leute, die fremdes Geld wollen. Ich wollte. Zweimal 10 $. Wer eine Seed-Phrase öffentlich postet, hat die Wallet nie verloren.""",
        """Die Köder-Wallet war mein billigster Fehlgriff. Die drei teuren zeige ich im kostenlosen Training: https://chrisalcatrez.de""",
        """Hättest du die 12 Wörter eingegeben?""",
      ]),

 dict(n=21, d='2026-10-11', t='09:23', f='Chat (Bild)', feld='Sicherheit', var='Story',
      thema='Nachgestellt: der Anruf, bei dem ich zwölf erfundene Wörter vorgelesen hab',
      bild='https://raw.githubusercontent.com/chrisalcatrez/chrisalcatrez/main/threads/t-21.png', alt='Nachgestellter Chat eines Anrufs: Ein angeblicher Support verlangt die 12 Wörter, Chris liest ausgedachte vor, der Anrufer rastet aus.',
      text="""Er wollte meine 12 Wörter. Bekam zwölf. Alle erfunden.

Anruf aus der Community eines Mining-Anbieters: Meine Wallet müsse „synchronisiert“ werden, dafür brauche er sie. Ich hab Wörter vorgelesen, die mir gerade einfielen. Nachgestellt im Bild.

Als er es merkte, ist er ausgerastet. Weil die Wörter die Wallet sind. Mit echten hätte er alles abgeräumt, ohne Handy, ohne PIN, ohne mich.

Wer deine 12 Wörter will, will dein Geld.

Hat dich schon mal jemand nach deinen 12 Wörtern gefragt?"""),

 dict(n=22, d='2026-10-11', t='19:14', f='Frage an die Zielgruppe', feld='Einstieg', var='Frage',
      thema='Admin bei einem Coin-Projekt, Entwicklerteam null Antwort. Frage: Coin gekauft, ohne zu wissen, wer ihn gemacht hat?',
      text="""Admin bei einem Coin-Projekt. Entwicklerteam: null Antwort.

Ich war in der Telegram-Gruppe des Projekts Admin und hab nach dem Entwicklerteam gefragt. Es kam nie eine Antwort. Die Mitglieder hatten gekauft, ohne ein einziges Gesicht zu kennen.

Ein Team, das sich versteckt, hat einen Grund.

Hand aufs Herz: Hast du schon mal einen Coin gekauft, ohne zu wissen, wer ihn gemacht hat? Ja oder Nein."""),

]

RESERVE = [
 dict(thema='Köder-Wallet (öffentliche Seed-Phrase)', feld='Betrug', var='These', frei_ab='2026-10-22', verwendet='25.11.2026',
      text="""Wer seine 12 Wörter öffentlich postet, verschenkt kein Geld. Er sammelt welches.

Unter meinen alten Videos stand das ständig: „Wallet gefunden, hier die Seed-Phrase.“ Dahinter fünfstellige Guthaben in USDT auf Tron. Zweimal hab ich 10 $ Gebühr eingezahlt, zweimal war sie nach Minuten weg.

Die Rechte am Konto liegen beim Betrüger. Die Gebühr ist sein Umsatz.

Eine verschenkte Wallet ist ein Köder mit Preisschild.

Hast du so einen Kommentar schon mal gesehen?"""),

 dict(thema='Köder-Wallet (öffentliche Seed-Phrase)', feld='Betrug', var='Fall', frei_ab='2026-10-22', verwendet='09.11.2026',
      text="""Zwei fremde Wallets, zweimal 10 $ eingezahlt, zweimal nach Minuten leer.

Beide Seed-Phrasen standen unter meinen alten Videos. Beide zeigten fünfstellige USDT-Guthaben auf Tron. Beide verlangten TRX fürs Auszahlen.

Auf Tron liegen die Rechte am Konto bei einem anderen Schlüssel. Die 12 Wörter zeigen dir das Geld, bewegen darf es nur er. Ein Bot räumt das TRX ab (Quelle: Kaspersky-Blog).

Wer fremdes Geld abheben will, zahlt.

Was hättest du nach der ersten weggebuchten Gebühr gemacht?"""),

 dict(thema='Selbstgebaute Token mit Stablecoin-Namen (USDTS, USDCF)', feld='Betrug', var='These', frei_ab='2026-10-22', verwendet='12.11.2026',
      text="""Der Name eines Coins ist Werbung, kein Wert.

Ein Teilnehmer hatte „USDT“ in der Wallet und fand keine Börse, die ihn nahm. Beim Hinsehen hießen die Coins USDTS und USDCF. Selbstgebaut, Verkaufswert 0 €.

Jeder kann in Minuten einen Token erstellen und ihn nennen, wie er will. Der Wallet-Bildschirm zeigt den Namen, den der Macher gewählt hat.

Was sich nirgends verkaufen lässt, war nie Geld.

Prüfst du vor dem Kauf, auf welcher Börse du den Coin wieder loswirst?"""),

 dict(thema='Selbstgebaute Token mit Stablecoin-Namen (USDTS, USDCF)', feld='Betrug', var='Story', frei_ab='2026-10-22', verwendet='27.10.2026',
      text="""Ich wollte beim Verkaufen helfen. Käufer auf der Welt: null.

Die Wallet eines Teilnehmers zeigte „USDT“. Keine Börse nahm die Coins. Sie hießen USDTS und USDCF, zwei selbstgebaute Token mit Stablecoin-Namen. Wert: 0 €.

Mir ging es früher genauso, nur mit einem Memecoin. Die Zahl in der Wallet sah nach Geld aus. Geld wurde sie nie.

Ein Guthaben ist erst Geld, wenn jemand es dir abkauft.

Hast du schon mal etwas gehalten, das sich nirgends verkaufen ließ?"""),

 dict(thema='Gebühr vor der Auszahlung (falscher Trader, Solana-Adresse)', feld='Betrug', var='These', frei_ab='2026-10-23', verwendet='23.10.2026',
      text="""Eine Gebühr vor der Auszahlung ist die Auszahlung. Für ihn.

Fake-Account eines bekannten Traders, Gebühr für den „Trading-Bot“ an eine Solana-Adresse. Zwei-, dreimal gezahlt, jedes Mal mit neuer Begründung: Netzwerkschwankungen, Internetstörung, der Bot verlangt es. Ausgezahlt wurde nie.

Eine echte Börse zieht Gebühren vom Guthaben ab. Vorkasse auf das eigene Geld verlangt nur einer.

Wer vor dem Auszahlen kassiert, zahlt danach nie aus.

Welche der drei Begründungen hättest du geglaubt?"""),

 dict(thema='Gebühr vor der Auszahlung (falscher Trader, Solana-Adresse)', feld='Betrug', var='Story', frei_ab='2026-10-23', verwendet='07.11.2026',
      text="""Ich nannte ihn Betrüger. Antwort: „Dann trade ich nie wieder für dich.“

Davor hatte ich die Gebühr für seinen „Trading-Bot“ zwei-, dreimal an eine Solana-Adresse gezahlt. Netzwerkschwankungen. Internetstörung. Der Bot verlangt es. Die Auszahlung kam nie.

Der Satz war der erste wahre im ganzen Chat. Er hat nie getradet. Er hat kassiert.

Wer dich nach einer Gebühr bedroht, hatte nie vor zu zahlen.

Bei welcher Begründung hättest du aufgehört zu überweisen?"""),

 dict(thema='„Erfunden“ und „selbst schuld“ unter dem ersten Beitrag', feld='Psychologie', var='Fall', frei_ab='2026-10-23', verwendet='25.10.2026',
      text="""Mein erster Beitrag hier: 1.657 Aufrufe, 21 Antworten, 2 Likes.

Die häufigsten Antworten: erfunden. Und: selbst schuld. Thema war die gefälschte Wallet-App, die mich 70.000 $ gekostet hat.

Erfunden wäre billiger gewesen. Selbst schuld stimmt, jede Entscheidung war mein Finger.

Die 21 Antworten haben mehr Leute erreicht als die 2 Likes. Spott verteilt Warnungen weiter als Zustimmung.

Was hat dich dein teuerstes „selbst schuld“ gekostet?"""),

 dict(thema='„Erfunden“ und „selbst schuld“ unter dem ersten Beitrag', feld='Psychologie', var='Story', frei_ab='2026-10-23', verwendet='12.12.2026',
      text="""Drei Entscheidungen, drei Mal mein Finger, zusammen weit über 70.000 $.

App geladen, weil sie echt aussah. Gebühr gezahlt, weil die Auszahlung angeblich wartete. Coin gekauft, weil ein bekanntes Gesicht dahinterstand.

Keiner hat mich gezwungen. Das war das Teure daran: Jede Tür hab ich selbst aufgemacht.

Heute prüfe ich vor jedem Finger auf dem Bildschirm, wer auf der anderen Seite verdient.

Welche deiner Entscheidungen würdest du mit heutigem Wissen zurückholen?"""),

 dict(thema='Influencer-Coins, Rug Pull (einer 5.000 $)', feld='Einstieg', var='These', frei_ab='2026-10-24', verwendet=None,
      text="""100.000 Follower halten keinen Kurs.

Meine Influencer-Coins endeten alle im Rug Pull. Die Macher verkauften ihre Coins auf einmal, der Kurs fiel senkrecht, die Käufer hielten den Rest. Einer davon hat mich 5.000 $ gekostet.

Reichweite sagt, wie viele zuschauen. Über den Coin sagt sie null.

Wer den Coin gemacht hat und wie viel er selbst hält, zählt mehr als jede Followerzahl.

Würdest du 5.000 € in einen Coin stecken, nur weil jemand mit 100.000 Followern ihn empfiehlt?"""),

 dict(thema='Influencer-Coins, Rug Pull (einer 5.000 $)', feld='Einstieg', var='Fall', frei_ab='2026-10-24', verwendet='24.10.2026',
      text="""5.000 $ rein, Kurs senkrecht runter, Käufer halten den Rest.

So läuft ein Rug Pull: Ein bekanntes Gesicht bringt einen Coin raus. Die Macher halten den Großteil. Fans kaufen, der Kurs steigt. Dann verkaufen die Macher alles auf einmal. Der Kurs fällt senkrecht, die Fans sitzen auf Coins ohne Käufer.

Bei mir ging das zwei-, dreimal so. Einer kostete 5.000 $.

Ein Coin, dessen Macher den Großteil hält, gehört ihm. Nie dir.

Hast du schon mal gekauft, weil ein bekannter Name dahinterstand?"""),

 dict(thema='Seed-Phrase am Telefon („synchronisieren“)', feld='Sicherheit', var='These', frei_ab='2026-10-25', verwendet='08.11.2026',
      text="""Kein Support der Welt braucht deine 12 Wörter. Keiner.

Mich hat mal einer angerufen, aus der Community eines Mining-Anbieters. Meine Wallet müsse „synchronisiert“ werden. Ich hab ihm zwölf erfundene Wörter vorgelesen. Er ist ausgerastet.

Die 12 Wörter sind kein Passwort. Sie sind die Wallet. Wer sie hat, räumt ab, ohne Handy, ohne PIN, ohne dich.

Synchronisieren, verifizieren, aktualisieren: drei Wörter, eine Bitte, dein Geld.

Welches Wort hat dir ein „Support“ zuletzt angeboten?"""),

 dict(thema='Seed-Phrase am Telefon („synchronisieren“)', feld='Sicherheit', var='Fall', frei_ab='2026-10-25', verwendet='02.11.2026',
      text="""Vier Leute aus meiner Community, ein „AML-Supporter“, vier leere Wallets.

Elena, Markus, Leon und Sabine, Namen geändert. Alle vier bekamen dieselbe Nachricht: Wegen neuer Geldwäscheregeln müsse die Wallet aktualisiert und verifiziert werden. Dafür brauche er die Seed-Phrase.

Alle vier gaben sie heraus. Danach war das Geld weg.

Geldwäscheregeln gelten für Börsen. Eine Wallet verifiziert niemand per Chat.

Wer deine 12 Wörter will, will dein Geld.

Hättest du bei „Geldwäscheregeln“ gezögert?"""),

 dict(thema='Coin ohne Entwicklerteam (Admin in der Telegram-Gruppe)', feld='Einstieg', var='These', frei_ab='2026-10-25', verwendet='05.12.2026',
      text="""Ein Entwicklerteam, das sich versteckt, hat einen Grund.

Ich war Admin in der Telegram-Gruppe eines Coin-Projekts und hab nach dem Entwicklerteam gefragt. Antwort: keine. Viele Mitglieder, kein einziges Gesicht hinter dem Coin.

Wer einen Coin baut und dafür Geld einsammelt, kann seinen Namen nennen. Wer das verweigert, plant mit deinem Vertrauen, nie mit seinem Ruf.

Kein Name, kein Kauf.

Würdest du jemandem Geld geben, der dir seinen Namen verschweigt?"""),

 dict(thema='Coin ohne Entwicklerteam (Admin in der Telegram-Gruppe)', feld='Betrug', var='Story', frei_ab='2026-10-25', verwendet=None,
      text="""Admin bei einem Coin, Team unbekannt. Dann gab es mich doppelt.

In der Telegram-Gruppe hatte ich nach dem Entwicklerteam gefragt. Antwort: keine. Später schrieb ein zweiter Account mit meinem Namen Mitglieder privat an. Danach waren Wallets leer, geschätzt 4.000 bis 5.000 €.

Ein Projekt ohne Gesichter ist ein Projekt ohne Verantwortung. Dort gedeiht jeder Fake-Account.

Wer die Macher kennt, weiß, wen er fragt.

Schreibt dich in Krypto-Gruppen öfter mal ein „Admin“ privat an?"""),

 dict(thema='Rückhol-Betrug nach dem ersten Verlust (Fall Thomas, Name geändert)', feld='Betrug', var='These', frei_ab='2026-10-26', verwendet='26.10.2026',
      text="""Nach dem Verlust kommt der Retter. Er ist Betrüger Nummer zwei.

Thomas (Name geändert) verlor nach eigener Aussage rund 40.000 $ beim Online-Trading. Seitdem schreiben ihm eine Londoner Kanzlei, ein „BaFin Team“ und ein „Blockchain Support“.

Die echte BaFin holt kein verlorenes Geld zurück und beauftragt damit keine Dritten (Quelle: BaFin, 04.05.2026).

Ungefragte Hilfe nach einem Verlust ist die nächste Rechnung.

Würdest du einer Kanzlei antworten, die dich von sich aus anschreibt?"""),

 dict(thema='Rückhol-Betrug nach dem ersten Verlust (Fall Thomas, Name geändert)', feld='Betrug', var='Story', frei_ab='2026-10-26', verwendet=None,
      text="""Vier Absender, ein Postfach, unter jeder Mail ein Wort: echt?

So leitet mir Thomas (Name geändert) seine Post weiter. Er verlor nach eigener Aussage rund 40.000 $ beim Online-Trading. Seitdem melden sich „Helfer“. Einer will Ausweis und Stromrechnung sehen.

Die Antwort steht bei der BaFin selbst. Sie holt kein verlorenes Geld zurück (Quelle: BaFin, 04.05.2026).

Nach einem Verlust greift man nach jeder Hand. Dort wartet die zweite Rechnung.

Wem hättest du nach 40.000 $ Verlust geglaubt?"""),

 dict(thema='Memecoin-Verlust (Chat gegen Konto, kleine Coins)', feld='Psychologie', var='These', frei_ab='2026-10-26', verwendet=None,
      text="""Ein Chat hat mit deinem Coin nie Geld verloren. Du schon.

In Krypto-Gruppen heißt es, Bitcoin sei langweilig und das große Geld liege in kleinen Coins. Mein Memecoin hat mich Geld gekostet. Die Gruppe schreibt am Tag danach über den nächsten.

Das Minus steht am Ende nur auf einem Konto. Deinem.

Wer einen Coin laut empfiehlt, trägt dein Minus nie mit.

Zählt für dich, was eine Gruppe schreibt, oder was du selbst prüfen kannst?"""),

 dict(thema='Memecoin-Verlust (Chat gegen Konto, kleine Coins)', feld='Einstieg', var='Fall', frei_ab='2026-10-26', verwendet='24.11.2026',
      text="""Ein Memecoin im Depot. Erklären konnte ich ihn keinem. Ergebnis: Minus.

Was der Coin kann und wer ihn gemacht hat, wusste ich kaum. In der Wallet stand trotzdem eine schöne Zahl.

Am Ende stand da ein Verlust. Die schöne Zahl war nie Geld, sie sah nur so aus.

Was du keinem erklären kannst, gehört dir nur auf dem Papier.

Könntest du deinen letzten Kauf in zwei Sätzen erklären?"""),

 dict(thema='Bestätigungssuche (Fremde entscheiden über mein Geld)', feld='Psychologie', var='These', frei_ab='2026-10-27', verwendet='24.11.2026',
      text="""Wer fragt, was er kaufen soll, sucht einen Schuldigen für später.

Ich hab das lange gemacht. Vor einem Kauf brauchte ich einen, der nickt. Genickt haben vor allem Leute, die mein Geld haben wollten. Gezahlt hab ich jedes Minus allein.

Ruhig wurde es, als ich selbst verstand, was ich kaufe. Heute sind es vier Schritte.

Eine Entscheidung, die du abgibst, bezahlst du trotzdem selbst.

Hast du schon mal gekauft, nur weil ein anderer es für richtig hielt?"""),

 dict(thema='Bestätigungssuche (Fremde entscheiden über mein Geld)', feld='Betrug', var='Fall', frei_ab='2026-10-27', verwendet=None,
      text="""„Laura“ handelte für Peter. Schaden laut Anzeige: rund 62.000 €.

Peter, Name geändert, kam über eine Werbung auf Instagram dorthin. „Laura“ hatte angeblich zehn Jahre Erfahrung. Sie rief mehrmals täglich an und handelte für ihn. Sein Handelskonto zeigte 83.000 €. Ausgezahlt wurden 5 €.

Handeln lassen klingt bequem. Die 62.000 € stehen heute in seiner Anzeige.

Wer für dich handelt, handelt zuerst für sich.

Würdest du jemanden für dich handeln lassen, den du nur vom Telefon kennst?"""),

 dict(thema='Mythos: Auf dem Konto ist mein Geld sicher (Kaufkraft seit 2020)', feld='Geldentwertung', var='Fall', frei_ab='2026-10-27', verwendet='30.10.2026',
      text="""100 € Einkauf von 2020 kosten 2025 rund 122 €.

Das ist der Durchschnitt aller Verbraucherpreise in Deutschland. Nahrungsmittel und alkoholfreie Getränke: plus 36,2 %. Quelle: Statistisches Bundesamt, Verbraucherpreisindex.

Wer 2020 seine 100 € aufs Konto legte, hat heute weiter 100 €. Der Einkaufswagen dafür ist leichter geworden.

Dein Geld schrumpft leise, der Kontostand bleibt höflich.

Bei welchem Preis ist dir die Inflation zum ersten Mal aufgefallen?"""),

 dict(thema='Mythos: Auf dem Konto ist mein Geld sicher (Kaufkraft seit 2020)', feld='Geldentwertung', var='Story', frei_ab='2026-10-27', verwendet='17.11.2026',
      text="""Ich lebe in Venezuela. Preise stehen hier in Dollar.

Die Landeswährung rechnet kaum einer um. Jeder Einkauf zeigt mir, was Inflation mit Erspartem macht. Krypto ist hier Alltag. Ich bezahle damit digital über das Internet.

In Deutschland läuft dasselbe langsamer. Von 2020 bis 2025 stiegen die Preise um 21,9 % (Quelle: Statistisches Bundesamt).

Inflation fragt nie, in welchem Land dein Konto liegt.

Wie viel teurer ist dein Wocheneinkauf seit 2020 geworden?"""),

 dict(thema='Phishing (Frist, Drohung, Link)', feld='Betrug', var='These', frei_ab='2026-10-28', verwendet='28.10.2026',
      text="""Jede Frist in einer Sicherheitsmail arbeitet für den Absender.

„Ihre Wallet wird in 24 Stunden gesperrt.“ So fangen diese Mails an. Dann kommt ein Link, dann ein Feld für deine Daten.

Angeblich dringender Handlungsbedarf plus Drohung: Daran erkennt man Phishing laut Verbraucherzentrale.

Unter Zeitdruck prüft man weniger. Dafür ist die Frist da.

Wer dir 24 Stunden gibt, hofft auf deine ersten fünf Minuten.

Wie schnell klickst du, wenn eine Mail mit Sperre droht?"""),

 dict(thema='Phishing (Frist, Drohung, Link)', feld='Sicherheit', var='Story', frei_ab='2026-10-30', verwendet=None,
      text="""Die App sah echt aus. Geprüft hab ich null. Preis: 70.000 $.

Sie hieß wie eine bekannte Wallet. Den Anbieter gab es als Handy-App nie. Ich hab sie trotzdem geladen und benutzt.

Phishing arbeitet genauso. Etwas sieht vertraut aus, und der Finger ist schneller als der Kopf. Bei einer Mail kostet das ein Passwort. Bei mir kostete es eine Wallet.

Echt aussehen kostet einen Betrüger fast null.

Woran prüfst du, ob eine App oder eine Mail echt ist?"""),

 dict(thema='FAQ: Wie viel Geld für den Anfang (kleine Beträge)', feld='Einstieg', var='These', frei_ab='2026-10-28', verwendet='04.11.2026',
      text="""Wer mit 10.000 € anfängt, zahlt für jeden Anfängerirrtum das Hundertfache.

Verglichen mit 100 €. Der Irrtum ist derselbe, der Kurs fällt gleich tief. Nur die Rechnung wächst mit.

Bei mir waren es 5.000 $ in einem einzigen Influencer-Coin. Er endete im Rug Pull.

Die ersten Käufe sind Übung. Übung bezahlt man klein.

Welcher Betrag wäre dir für einen Übungskauf zu viel?"""),

 dict(thema='FAQ: Wie viel Geld für den Anfang (kleine Beträge)', feld='Einstieg', var='Story', frei_ab='2026-10-28', verwendet='21.11.2026',
      text="""5.000 $ in einem Coin. Gewusst hab ich über ihn fast null.

Ein bekanntes Gesicht stand dahinter, das hat mir gereicht. Dann verkauften die Macher ihre Coins auf einmal. Der Kurs fiel senkrecht.

Mit 100 $ wäre es dasselbe Ende gewesen, nur 4.900 $ billiger. Die Höhe des Einsatzes hat mir null zusätzliches Wissen gebracht.

Der Einsatz bestimmt den Schaden, nie die Einsicht.

Wie viel hat dich dein erster Krypto-Kauf gekostet?"""),

 dict(thema='Anlagebetrug in WhatsApp-Gruppen (ungefragt hinzugefügt, Chatbots als Mitglieder)', feld='Betrug', var='These', frei_ab='2026-10-29', verwendet='15.11.2026',
      text="""19,6 Mio. € Schaden. In der WhatsApp-Gruppe gewinnt trotzdem jeder.

Die Zahl meldet Österreichs Finanzaufsicht FMA für 2025, bei 843 Betrugsmeldungen. Als neue Masche nennt sie WhatsApp-Gruppen. Die jubelnde „Community“ spielen laut FMA oft Chatbots.

Manchmal zeigt die Plattform anfangs kleine Gewinne, schreibt die Verbraucherzentrale. Danach steigt der Druck, mehr einzuzahlen.

Lauter Gewinner in einem Chat sind ein Warnsignal.

Würdest du einer Gruppe trauen, in der nie jemand verliert?"""),

 dict(thema='Anlagebetrug in WhatsApp-Gruppen (ungefragt hinzugefügt, Chatbots als Mitglieder)', feld='Betrug', var='Story', frei_ab='2026-10-29', verwendet='29.11.2026',
      text="""Aus der Gruppe ans Telefon. Dort wollte er meine 12 Wörter.

Ich war in der Community eines Mining-Anbieters. Einer von dort rief mich an, meine Wallet müsse „synchronisiert“ werden. Er bekam zwölf ausgedachte. Dann ist er ausgerastet.

In der Gruppe lesen alle mit. Am Telefon war ich mit ihm allein. So läuft es laut Finanzaufsicht FMA auch in WhatsApp-Gruppen.

Betrüger suchen dich in der Gruppe und kassieren unter vier Augen.

Wann hat dich zuletzt jemand aus einer Gruppe privat angeschrieben?"""),

 dict(thema='Zu spät für Bitcoin? (fester Kauftag statt richtigem Moment)', feld='Einstieg', var='These', frei_ab='2026-10-29', verwendet=None,
      text="""Timing ist Glücksspiel mit Kalender. Meins endete Ende 2024 bei null Bitcoin.

Ich hab damals alles in Panik verkauft. Einen richtigen Tag dafür gab es nie.

„Zu spät für Bitcoin?“ ist dieselbe Wette, nur andersherum. Wer so fragt, will den perfekten Tag erraten.

Heute läuft ein Sparplan mit festem Tag und fester Summe. Raten muss ich seitdem nie.

Wer den perfekten Einstieg sucht, findet meistens gar keinen.

Was hält dich eher ab, der Kurs oder die Angst vor dem falschen Tag?"""),

 dict(thema='Zu spät für Bitcoin? (fester Kauftag statt richtigem Moment)', feld='Einstieg', var='Fall', frei_ab='2026-10-29', verwendet=None,
      text="""1 Verkauf, 100 % meiner Bitcoin, 0 Plan. Ende 2024.

So sah mein Timing aus. Verkauft hat die Panik, einen Plan hatte ich keinen.

Heute hat der Kauf einen festen Tag und eine feste Summe. Ob der Kurs hoch oder tief steht, ändert daran null.

„Zu spät?“ fragt nach dem richtigen Tag. Ein Sparplan braucht keinen.

Ein fester Kauftag nimmt der Angst die Entscheidung ab.

Kaufst du nach Gefühl oder nach Kalender?"""),

 dict(thema='Börse gegen eigene Wallet (FTX; Zahlen vor Verwendung per Websuche bestätigen)', feld='Sicherheit', var='Fall', frei_ab='2026-10-30', verwendet='31.10.2026',
      text="""Über 8 Mrd. $ Kundengeld gestohlen. Die Schlüssel hatte nie ein Kunde.

FTX brach im November 2022 zusammen. Der Gründer bekam 25 Jahre Haft (Quelle: US-Justizministerium, 28.03.2024).

Auf einer Börse liegen deine Coins in der Wallet der Börse. Du siehst einen Kontostand. Ausgezahlt wird, solange die Börse zahlen kann.

Wer den Schlüssel hält, entscheidet über die Auszahlung.

Hast du schon mal getestet, ob deine Börse eine Auszahlung in deine eigene Wallet durchlässt?"""),

 dict(thema='Börse gegen eigene Wallet (gefälschte Wallet-App, 70.000 $)', feld='Sicherheit', var='Story', frei_ab='2026-10-30', verwendet=None,
      text="""Ich wollte eine Wallet aufs Handy. Bekommen hab ich 70.000 $ Verlust.

Die App sah echt aus, also hab ich sie geladen. Herausgebracht hatte der Anbieter nie eine. Gemerkt hab ich es, als das Geld weg war.

Bei einer Börse vertraust du der Börse. Bei der eigenen Wallet vertraust du dir. Geprüft hatte ich vorher nur das Aussehen.

Eigene Wallet heißt eigene Prüfung, vor dem ersten Cent.

Wie prüfst du eine App, bevor du ihr Geld anvertraust?"""),

 dict(thema='BaFin-Erhebung zum Krypto-Wissen (Besitzer 57 % richtig)', feld='Einstieg', var='These', frei_ab='2026-10-30', verwendet='19.11.2026',
      text="""57 % richtige Antworten. Mit so viel Wissen besitzen Deutsche Krypto.

Die BaFin stellte 1.000 Leuten 16 Wissensfragen zu Kryptowerten. Wer selbst welche besitzt, beantwortete 57 % richtig (Quelle: BaFin, 25.08.2026).

Bei der Führerscheinprüfung reicht das kaum. Beim Geld reicht ein Klick auf Kaufen.

Wer kauft, bevor er versteht, zahlt das Verstehen später mit.

Sollte man vor dem ersten Kauf erklären können, was man da kauft?"""),

 dict(thema='BaFin-Erhebung zum Krypto-Wissen (Besitzer 57 % richtig)', feld='Einstieg', var='Fall', frei_ab='2026-10-30', verwendet='09.12.2026',
      text="""1.000 Befragte, 16 Fragen zu Krypto. Richtig waren 36 % der Antworten.

So lief eine Erhebung der BaFin im April 2026. Bei 45 % der Fragen mussten die Befragten passen. Dabei besitzen rund 13 % der Erwachsenen Kryptowerte (Quelle: BaFin, 25.08.2026).

Ich hab früher gekauft, bevor ich verstand, was. Das Verstehen kam Schritt für Schritt danach.

Eine Wissenslücke kostet erst Geld, wenn man mit ihr kauft.

Welche Frage zu Krypto traust du dich kaum zu stellen?"""),

 dict(thema='„Krypto ist doch alles Betrug“ (vier Menschen, null Netzwerk)', feld='Betrug', var='These', frei_ab='2026-10-31', verwendet='31.10.2026',
      text="""„Alles Betrug“ stimmt zur Hälfte. Betrogen haben Menschen, nie das Netzwerk.

Vier Mal hab ich Geld verloren: gefälschte Wallet-App, „Netzwerkgebühr“ vor der Auszahlung, Cloud-Mining mit fester Rendite, Coin mit bekanntem Gesicht. Zusammen weit über 70.000 $.

Jedes Mal saß am anderen Ende ein Mensch mit einer Geschichte. Bitcoin hat mir nie geschrieben.

Ein Netzwerk macht keine Versprechen. Versprechen machen Menschen.

Was hat dich bisher mehr Geld gekostet, ein Mensch oder eine Technik?"""),

 dict(thema='„Krypto ist doch alles Betrug“ (vier Menschen, null Netzwerk)', feld='Betrug', var='Story', frei_ab='2026-10-31', verwendet='26.11.2026',
      text="""Der Mann, der mich betrog, hatte einen Namen. Den eines anderen.

Auf Instagram schrieb mir der Account eines bekannten Traders. Vor der Auszahlung seines „Trading-Bots“ kam eine „Netzwerkgebühr“ an eine Solana-Adresse. Zwei-, dreimal hab ich gezahlt. Ausgezahlt wurde nie.

Das Netzwerk hat die Gebühr nur transportiert. Verlangt hat sie ein Mensch, unter falschem Namen.

Betrug braucht ein Gesicht. Technik hat keins.

Hat dich schon mal jemand unter dem Namen eines anderen angeschrieben?"""),

 dict(thema='Informationsflut (voller Feed gegen festen Kauftag)', feld='Psychologie', var='Fall', frei_ab='2026-10-31', verwendet='01.11.2026',
      text="""1.000 Befragte, 16 Krypto-Fragen, 45 % der Antworten: weiß ich nie.

So lief eine Erhebung der BaFin im April 2026 (Quelle: BaFin, 25.08.2026). Dabei war Krypto nie so laut wie heute. Jeder Feed ist voll davon.

Bei mir war es damals genauso. Viel gelesen, wenig verstanden, gekauft nach der lautesten Stimme. Preis: 5.000 $ in einem Coin, der im Rug Pull endete.

Lautstärke im Feed ersetzt kein Verstehen.

Was weißt du über den letzten Coin, den dir jemand empfohlen hat?"""),

 dict(thema='Informationsflut (voller Feed gegen festen Kauftag)', feld='Psychologie', var='These', frei_ab='2026-10-31', verwendet='16.11.2026',
      text="""Zehn Krypto-Kanäle im Feed sind zehn Verkäufer im Wohnzimmer.

Jeder verdient, wenn du handelst. Keiner, wenn du wartest. Darum jeden Tag ein neuer Coin, jeden Abend eine neue Meinung.

Ich hab damals nach der lautesten gekauft. 5.000 $ in einen Coin, von dem ich null verstand. Die Macher verkauften auf einmal.

Heute entscheidet ein fester Kauftag. Der Feed läuft weiter, ohne Stimmrecht.

Wer vom Handeln lebt, rät dir nie zum Warten.

Welcher Kanal hat dich zuletzt zu einem Kauf gebracht?"""),

 dict(thema='Venezuela: 468 % Inflation, Preisschilder in Dollar', feld='Geldentwertung', var='Fall', frei_ab='2026-11-01', verwendet=None,
      text="""468 % Inflation. Höchster Wert in Lateinamerika, laut IWF.

Das ist die Prognose für Venezuela 2026 (Quelle: IWF, Oktober 2026). Ich lebe hier.

Im Alltag heißt das: Preise in Dollar, die Landeswährung rechnet kaum einer um. Krypto ist Alltag.

Deutschland 2020 bis 2025: plus 21,9 % (Quelle: Statistisches Bundesamt). Gleicher Weg, anderes Tempo.

Inflation ändert zuerst die Preisschilder, dann die Gewohnheiten.

Ab welcher Zahl würdest du anfangen, in einer anderen Währung zu rechnen?"""),

 dict(thema='Venezuela: 468 % Inflation, Preisschilder in Dollar', feld='Geldentwertung', var='These', frei_ab='2026-11-01', verwendet='05.11.2026',
      text="""Inflation ist kein Prozentsatz. Sie ist ein neues Preisschild.

In Venezuela, wo ich lebe, rechnet der IWF für 2026 mit 468 % (Quelle: IWF, World Economic Outlook, Oktober 2026). Im Laden merkt man die Zahl kaum. Man merkt, dass alle Preise in Dollar stehen.

Die Leute haben das nie beschlossen. Sie haben gezählt, was ihr Geld nach einem Monat kauft.

Geld, das schrumpft, wird zuerst im Einkaufswagen sichtbar.

Welches Produkt hat dir zuletzt gezeigt, dass dein Geld weniger wert ist?"""),

 dict(thema='Mythos: Bitcoin ist mir zu teuer (100 Millionen Satoshi)', feld='Einstieg', var='Fall', frei_ab='2026-11-01', verwendet='01.11.2026',
      text="""100.000.000 Satoshi sind ein Bitcoin. Kaufen kannst du jede Menge dazwischen.

Ein Bitcoin teilt sich in 100 Millionen Satoshi. Bruchteile kaufst du bei jeder Börse (Quelle: Bitpanda Academy). Für den Einstieg braucht keiner einen ganzen.

Ich hab damals das Gegenteil gemacht: einen Memecoin gekauft, weil er pro Stück nach fast null aussah. Am Ende stand ein Minus.

Die Stückzahl in der Wallet sagt null über den Wert.

Zählst du beim Kauf Stücke oder Euro?"""),

 dict(thema='Mythos: Bitcoin ist mir zu teuer (100 Millionen Satoshi)', feld='Einstieg', var='Story', frei_ab='2026-11-01', verwendet='02.12.2026',
      text="""Memecoin pro Stück fast null. Mein Verlust: echt.

Die Stückzahl in der Wallet sah nach viel aus. Bitcoin kam mir damals zu teuer vor, ein ganzer war außer Reichweite.

Dabei teilt sich ein Bitcoin in 100 Millionen Satoshi, Bruchteile gibt es bei jeder Börse (Quelle: Bitpanda Academy). Die große Stückzahl beim Memecoin war nur eine große Zahl.

Ein niedriger Stückpreis ist kein Schnäppchen, nur eine kleine Einheit.

Hast du schon mal gekauft, weil ein Coin pro Stück billig aussah?"""),

 dict(thema='BaFin-Warnung: 23 fast gleiche Finanz- und Krypto-Seiten ohne Erlaubnis', feld='Betrug', var='These', frei_ab='2026-11-02', verwendet='13.11.2026',
      text="""Eine Erlaubnis sieht man keiner Webseite an. Man schlägt sie nach.

Die BaFin warnt seit dem 14.10.2026 vor 23 fast gleich gebauten Seiten für Finanz- und Kryptodienste. Andere Namen, derselbe Werbesatz, keine Erlaubnis (Quelle: BaFin).

Mein Cloud-Mining sah auch seriös aus. Gefragt hab ich Fremde, keine Behörde. 4.000 bis 5.000 $ weg.

Wer ohne Erlaubnis arbeitet, hat keinen, der ihm auf die Finger schaut.

Prüfst du einen Anbieter, bevor du ihm Geld schickst, oder danach?"""),

 dict(thema='BaFin-Warnung: 23 fast gleiche Finanz- und Krypto-Seiten ohne Erlaubnis', feld='Betrug', var='Story', frei_ab='2026-11-02', verwendet=None,
      text="""4.000 bis 5.000 $ in ein Angebot, das ich nie nachgeschlagen hab.

Cloud-Mining mit fester Rendite. Ich hab Fremde gefragt, ob das seriös ist. Die BaFin hab ich nie gefragt.

Seit dem 14.10.2026 warnt sie vor 23 fast gleichen Seiten ohne Erlaubnis (Quelle: BaFin). Mein Anbieter hätte in die Liste gepasst.

Eine Nachfrage bei der Aufsicht kostet Minuten, ein Anbieter ohne Erlaubnis alles.

Wen fragst du, bevor du irgendwo Geld einzahlst?"""),

 dict(thema='Falscher „Community Support“ nach Hilferuf in einer Gruppe (Fall Lena, Name geändert)', feld='Betrug', var='These', frei_ab='2026-11-03', verwendet='03.12.2026',
      text="""Wer in einer Krypto-Gruppe um Hilfe bittet, ruft zuerst die Betrüger.

Lena (Name geändert) hat es so erlebt. Nach ihrem Hilferuf meldete sich ein „Community Support“. Sie folgte seinen Anweisungen, währenddessen wurde ihre Wallet leergeräumt. Rund 1.000 € aus zwei Wallets.

Der echte Support schreibt dich nie zuerst an. Der falsche wartet darauf, dass du fragst.

Wer sich als Erster meldet, hat das größte Interesse an deinem Geld.

Wem hast du in einer Krypto-Gruppe zuletzt vertraut?"""),

 dict(thema='Falscher „Community Support“ nach Hilferuf in einer Gruppe (Fall Lena, Name geändert)', feld='Betrug', var='Story', frei_ab='2026-11-03', verwendet=None,
      text="""„Sie werden sicherlich Ihr gesamtes Geld zurückbekommen.“ Zurück kam null.

So beruhigte ein „Community Support“ Lena (Name geändert). Sie hatte in einer Gruppe um Hilfe gebeten. Er wollte einen Screenshot, „damit ich sehen kann“. Während sie seinen Anweisungen folgte, leerte sich ihre Wallet. Rund 1.000 € aus zwei Wallets.

Jede Nachricht klang nach Hilfe, jede kostete Geld.

Je beruhigender der Ton, desto schneller verschwindet das Geld.

Welcher Satz hätte dich stutzig gemacht?"""),

 dict(thema='FAQ: Bin ich als Anfänger bei Krypto überhaupt richtig? (vier Schritte, kein Genie)', feld='Einstieg', var='Fall', frei_ab='2026-11-02', verwendet=None,
      text="""1.000 Befragte, 16 Fragen zu Krypto. Wer besitzt, weiß 57 %.

So lief eine Erhebung der BaFin (Quelle: BaFin, 25.08.2026). Die meisten kaufen also, ohne alles zu verstehen. Ich hab das auch so gemacht, mit weit über 70.000 $ Lehrgeld.

Mein System hat heute vier Schritte, und der erste heißt verstehen, was ich kaufe. Erst danach kommt Geld ins Spiel.

Anfänger sein ist kein Hindernis. Kaufen ohne Verstehen ist eins.

Was würdest du über Bitcoin gern verstehen, bevor du den ersten Euro einsetzt?"""),

 dict(thema='FAQ: Bin ich als Anfänger bei Krypto überhaupt richtig? (vier Schritte, kein Genie)', feld='Psychologie', var='Story', frei_ab='2026-11-02', verwendet='10.11.2026',
      text="""Ich bin kein Genie. Mein Lehrgeld: weit über 70.000 $.

Ich hab lange geglaubt, die anderen wüssten mehr. Also hab ich Fremde gefragt, wohin mit meinem Geld. Bestätigung gab es reichlich, Verstehen null.

Verstanden hab ich erst allein, Schritt für Schritt. Daraus wurden vier Schritte, die ich jedem erklären kann.

Ein Anfänger, der versteht, schlägt jeden Fortgeschrittenen, der rät.

Was war dein erster Krypto-Moment, in dem du dich dumm gefühlt hast?"""),

 dict(thema='Fake-Account mit meinem Namen in der Telegram-Gruppe (Damals–Heute)', feld='Betrug', var='Fall', frei_ab='2026-11-03', verwendet='18.11.2026',
      text="""Zwei Accounts mit meinem Namen. Einer davon räumte Wallets leer.

In der Telegram-Gruppe eines Coin-Projekts war ich Admin. Ein zweiter Account mit meinem Namen schrieb Mitglieder privat an. Danach fehlten geschätzt 4.000 bis 5.000 €. Entwicklerteam: keine Antwort.

Ein Fake-Account braucht nur einen bekannten Namen und ein Projekt, in dem keiner nachfragt.

Der Admin, der dir privat schreibt, ist selten der Admin.

Prüfst du, ob ein „Admin“ echt ist, bevor du ihm antwortest?"""),

 dict(thema='Fake-Account mit meinem Namen in der Telegram-Gruppe (Damals–Heute)', feld='Sicherheit', var='These', frei_ab='2026-11-03', verwendet='03.11.2026',
      text="""Ein Name beweist null. Meiner hat andere 4.000 bis 5.000 € gekostet.

Als Admin in der Telegram-Gruppe eines Coin-Projekts gab es mich plötzlich zweimal. Der zweite schrieb Mitglieder privat an. Danach waren Wallets leer.

Niemand hat nachgefragt, ob ich das bin. Der Name reichte.

Vertrauen in einen Namen ist Vertrauen in jeden, der ihn benutzt.

Hast du schon mal einem Account geglaubt, nur weil der Name vertraut war?"""),

 dict(thema='Gefälschte Wallet-App (26 Apps im App Store laut Kaspersky, April 2026; meine 70.000 $)', feld='Betrug', var='These', frei_ab='2026-11-06', verwendet='21.11.2026',
      text="""Eine App, die echt aussieht, ist kein Beleg. Sie ist die Masche.

Kaspersky fand im April 2026 bei Apple 26 gefälschte Wallet-Apps, mit Namen und Logos bekannter Wallets. Meine sah genauso aus. Geld rein, Geld weg, 70.000 $. Den Anbieter gab es als Handy-App nie.

Je echter eine Fälschung aussieht, desto mehr Arbeit steckt drin. Die Arbeit gilt dir.

Ein Logo kopiert jeder. Einen Link gibt nur der Anbieter.

Prüfst du vor dem Download, wer die App gemacht hat?"""),

 dict(thema='Gefälschte Wallet-App (26 Apps im App Store laut Kaspersky, April 2026; meine 70.000 $)', feld='Sicherheit', var='Story', frei_ab='2026-11-06', verwendet='06.11.2026',
      text="""Ein Download, 70.000 $. Mehr brauchte es bei mir nie.

Ich hab eine Wallet-App geladen, weil sie echt aussah. Geprüft hab ich sonst null. Geld rein, Geld weg. Den Anbieter gab es als Handy-App nie.

Kaspersky fand im April 2026 allein bei Apple 26 solcher Apps. Die Masche lebt von Leuten wie mir damals. Leuten, die Aussehen für Sicherheit halten.

Wer eine App am Logo erkennt, erkennt auch jede Kopie.

Wie oft hast du eine App geladen, ohne zu wissen, wer dahintersteht?"""),

 dict(thema='Cloud-Mining mit fester Rendite (4.000 bis 5.000 $)', feld='Betrug', var='These', frei_ab='2026-11-07', verwendet=None,
      text="""Eine feste Rendite ist kein Angebot. Sie ist ein Preisschild.

Cloud-Mining, fester Betrag pro Monat, so stand es da. Ich hab 4.000 bis 5.000 $ eingezahlt. Das Geld war weg. Die Rechner hab ich nie gesehen.

Der Kurs schwankt, der Strom schwankt, das Schürfen schwankt. Fest bleibt nur, was der Verkäufer von dir will.

Je fester die Zahl, desto sicherer ist nur der Verkäufer.

Welche Rendite hat dir zuletzt jemand fest versprochen?"""),

 dict(thema='Cloud-Mining mit fester Rendite (4.000 bis 5.000 $)', feld='Psychologie', var='Story', frei_ab='2026-11-07', verwendet='23.11.2026',
      text="""Ich wollte ein Mal keine Schwankung. Das kostete 4.000 bis 5.000 $.

Cloud-Mining versprach einen festen Betrag im Monat. Keine roten Tage, kein Chart. Ich hab eingezahlt, weil ich Ruhe kaufen wollte. Bekommen hab ich keine Ruhe und keinen Cent zurück.

Die Ruhe kam später, ohne feste Zahl. Fester Tag, feste Summe, mehr Plan steckt heute dahinter.

Ruhe kauft man sich mit einem Plan, nie mit einem Versprechen.

Was hat dich der Wunsch nach Sicherheit schon gekostet?"""),

 dict(thema='Bitcoin oder Altcoins? (3,7 Mio. tote Coins laut CoinGecko, Memecoin)', feld='Einstieg', var='These', frei_ab='2026-11-10', verwendet='10.11.2026',
      text="""Der lauteste Coin im Chat hat die kürzeste Lebenserwartung.

Seit 2021 haben 3,7 Millionen Coins den Handel eingestellt, über die Hälfte aller gelisteten. Allein im ersten Quartal 2025 waren es 1,8 Millionen (Quelle: CoinGecko, 30.04.2025).

Mein Memecoin kam aus so einem Chat. Was er konnte, wusste keiner dort. Gekostet hat er trotzdem, nur mich.

Ein Coin muss zuerst überleben, bevor er steigen kann.

Was zählt für dich mehr, die Kurschance oder dass es den Coin in fünf Jahren gibt?"""),

 dict(thema='Bitcoin oder Altcoins? (3,7 Mio. tote Coins laut CoinGecko, Memecoin)', feld='Einstieg', var='Story', frei_ab='2026-11-10', verwendet='13.12.2026',
      text="""Ein Memecoin, null Erklärung, ein Minus. Mein ganzer Altcoin-Ausflug.

Gekauft hab ich ihn aus dem Chat heraus. Bitcoin konnte ich wenigstens in zwei Sätzen erklären. Den Memecoin nie, beim Kauf so wenig wie beim Absturz.

Seit 2021 haben 3,7 Millionen Coins den Handel eingestellt (Quelle: CoinGecko, 30.04.2025). Meiner gehörte zu den vielen, die ich nie verstanden hab.

Heute kaufe ich zuerst das Verstehen, dann den Coin.

Verstehen kostet Zeit, Raten kostet Geld.

Welchen Coin hast du gekauft, ohne ihn erklären zu können?"""),

 dict(thema='Venezuela: 14 Nullen seit 2008, drei Währungsschnitte (Preise in Dollar)', feld='Geldentwertung', var='Fall', frei_ab='2026-11-16', verwendet='22.11.2026',
      text="""Aus einer Million Bolívar wurde ein Bolívar. Über Nacht.

Oktober 2021, der dritte Währungsschnitt in Venezuela seit 2008. Sechs Nullen weg, zusammen 14 (Quelle: AFP, 01.10.2021; BTC-ECHO, 18.08.2021).

Ich lebe hier. Wer 2007 eine Million Bolívar gespart hatte, besitzt heute auf dem Papier 0,00000001 Bolívar. Darum stehen die Preise in Dollar, darum ist Krypto Alltag.

Ein Währungsschnitt ändert die Scheine, nie den Wert.

Was würdest du mit Erspartem tun, wenn dein Land Nullen streicht?"""),

 dict(thema='Venezuela: 14 Nullen seit 2008, drei Währungsschnitte (Preise in Dollar)', feld='Geldentwertung', var='These', frei_ab='2026-11-16', verwendet=None,
      text="""Inflation streicht keine Nullen. Sie druckt welche dazu.

Venezuela hat seit 2008 drei Mal Nullen von der Währung geschnitten, 14 insgesamt (Quelle: AFP, 01.10.2021). Nach jedem Schnitt waren sie wenige Jahre später wieder da.

Ich lebe hier. Die Preise stehen in Dollar, die Landeswährung rechnet kaum einer um.

Ein Schnitt ist Kosmetik. Die Druckmaschine läuft weiter.

Ein Währungsschnitt repariert die Scheine, nie das Geld.

Glaubst du, dem Euro kann so etwas nie passieren?"""),

 dict(thema='Hardware-Wallet (Briefe mit Hologramm und QR-Code an Trezor- und Ledger-Nutzer, Februar 2026)', feld='Sicherheit', var='Fall', frei_ab='2026-11-19', verwendet='19.11.2026',
      text="""Zwei Hersteller, ein Brief, eine Frist: 15. Februar 2026.

Trezor- und Ledger-Kunden fanden Post im Briefkasten. Hologramm, QR-Code, „Authentication Check“ bis zum 15. Februar, sonst werde das Gerät eingeschränkt. Der Code führte auf eine nachgebaute Einrichtungsseite, dort sollte man die Wiederherstellungswörter eingeben (Quelle: Cointelegraph, 17.02.2026).

Ein Brief leert keine Wallet. Die Wörter im Formular schon.

Hast du schon mal Post von deinem Wallet-Hersteller bekommen?"""),

 dict(thema='Hardware-Wallet (Briefe mit Hologramm und QR-Code an Trezor- und Ledger-Nutzer, Februar 2026)', feld='Sicherheit', var='Story', frei_ab='2026-11-19', verwendet=None,
      text="""Er wollte meine Wallet „synchronisieren“. Ein Gerät hat er nie verlangt.

Anruf aus der Community eines Mining-Anbieters. Für die Synchronisierung brauche er meine 12 Wörter. Ich hab ihm zwölf erfundene vorgelesen. Er ist ausgerastet.

Eine Hardware-Wallet hätte an dem Anruf null geändert. Das Gerät schützt den Schlüssel vor Schadsoftware, nie vor einem Anruf.

Das beste Gerät verliert gegen einen freundlichen Anruf.

Wem hast du zuletzt am Telefon etwas vorgelesen, das geheim bleiben sollte?"""),

 dict(thema='Cloud-Mining am Fall HashFlare (über 577 Mio. $ Verträge 2015 bis 2019, gefälschte Dashboards, Quelle US-Justizministerium 13.02.2025 und 12.08.2025)', feld='Betrug', var='Fall', frei_ab='2026-11-21', verwendet='12.12.2026',
      text="""Über 577 Mio. $ für Rechenleistung. Die Rechner fehlten für den Großteil.

HashFlare verkaufte von 2015 bis 2019 Cloud-Mining-Verträge. Das Dashboard zeigte Gewinne, die Daten waren gefälscht. Für den Großteil des versprochenen Schürfens gab es keine Rechner (Quelle: US-Justizministerium, 13.02.2025). 2025 bekannten sich die Betreiber schuldig, Vermögen über 450 Mio. $ wurde eingezogen.

Mein Anbieter war kleiner. 4.000 bis 5.000 $, feste Rendite, Rechner nie gesehen.

Ein Zähler auf einer Webseite schürft null.

Hast du schon mal Gewinne gesehen, die nur auf einem Bildschirm existierten?"""),

 dict(thema='Cybertrading-Betrug am Fall Peter (Name geändert; gut 250 € Start, 83.000 € auf dem Handelskonto, 5 € ausgezahlt, Schaden rund 62.000 €)', feld='Betrug', var='These', frei_ab='2026-11-23', verwendet='09.12.2026',
      text="""Ein Berater, der täglich anruft, lebt von deinem Geld.

Peter (Name geändert) aus meiner Community: „Laura“ rief mehrmals am Tag an und handelte für ihn. Gut 250 € zum Start, dann 5.000 € Bargeld von der Kreditkarte. Das Handelskonto zeigte 83.000 €, ausgezahlt wurden 5 €.

Wer anruft, damit du mehr einzahlst, sitzt laut Polizei im Callcenter (Quelle: dpa, 13.10.2025).

Je öfter das Telefon klingelt, desto leerer das Konto.

Wie oft dürfte dich ein Anbieter anrufen, bevor du misstrauisch wirst?"""),

 dict(thema='Cybertrading-Betrug am Fall Peter (Name geändert; gut 250 € Start, 83.000 € auf dem Handelskonto, 5 € ausgezahlt, Schaden rund 62.000 €)', feld='Betrug', var='Story', frei_ab='2026-11-23', verwendet=None,
      text="""Vor jeder Überweisung ein Videoanruf. Drei Girokonten geschlossen, 5 € ausgezahlt.

Peter (Name geändert) erzählte mir seinen Fall. Statt Auszahlung landete Geld von Fremden auf seinem Girokonto. Er sollte es über eine Krypto-Börse an ein „Sicherheitskonto“ schicken, bei geteiltem Bildschirm. Zum Schluss Mails einer falschen „Europäischen Zentralbank“ mit Frist.

Wer dir fremdes Geld aufs Konto legt, macht dich zum Kurier.

Hättest du das fremde Geld weitergeschickt oder die Bank angerufen?"""),

 dict(thema='Address Poisoning (fast 50 Mio. $ in USDT an eine ähnliche Adresse aus dem eigenen Verlauf, Quelle BTC-ECHO 20.12.2025)', feld='Sicherheit', var='These', frei_ab='2026-11-25', verwendet='01.12.2026',
      text="""Eine Adresse liest man in der Mitte. Den Rand kopiert der Betrüger.

Dezember 2025: fast 50 Mio. $ in USDT an eine falsche Adresse. Vorn drei und hinten vier Zeichen stimmten, der Rest war fremd (Quelle: BTC-ECHO, 20.12.2025).

Address Poisoning lebt davon, dass Menschen Adressen nur am Rand vergleichen. Der Betrüger legt dir per Kleinstzahlung eine ähnliche in den Verlauf.

Was im Verlauf steht, hat jemand dort hingelegt.

Vergleichst du vor dem Senden den Anfang, das Ende oder alles?"""),

 dict(thema='Address Poisoning (fast 50 Mio. $ in USDT an eine ähnliche Adresse aus dem eigenen Verlauf, Quelle BTC-ECHO 20.12.2025)', feld='Sicherheit', var='Story', frei_ab='2026-11-25', verwendet=None,
      text="""Ich zahle digital mit Krypto. Jede Zahlung beginnt mit Kopieren.

In Venezuela stehen die Preise in Dollar, Krypto ist Alltag. Also kopiere ich Adressen, oft.

Im Dezember 2025 gingen fast 50 Mio. $ in USDT an eine Adresse, die nur vorn und hinten stimmte. Kopiert aus dem Verlauf, vorher sogar ein Testbetrag an die richtige (Quelle: BTC-ECHO, 20.12.2025).

Der Testbetrag schützt nur die Adresse, die du danach wieder nimmst.

Schickst du vor großen Beträgen einen Testbetrag, Ja oder Nein?"""),

 dict(thema='Rückhol-Betrug ohne Fall aus der Community (Bank, Polizei, BaFin-Taskforce, Anwalt mit Vorkasse; Quellen Verbraucherzentrale laut dpa 07.05.2026, BaFin laut Börse Online 27.10.2025, web.de 24.01.2025)', feld='Betrug', var='These', frei_ab='2026-11-25', verwendet=None,
      text="""Die BaFin ruft nie an. Als BaFin ruft nur ein Betrüger an.

Betrüger melden sich als „Taskforce der BaFin“ und versprechen, Verluste aus Anlagebetrug zurückzuholen. Die BaFin dazu: Sie kontaktiert generell keine Verbraucher (Quelle: BaFin laut Börse Online, 27.10.2025).

Der zweite Betrug lebt vom ersten. Die Täter kennen Summe, Namen und Hoffnung.

Ein Anruf, der dein Geld zurückbringt, kommt nie von selbst.

Wem würdest du nach einem Verlust zuerst glauben, Bank, Polizei oder Anwalt?"""),

 dict(thema='Rückhol-Betrug ohne Fall aus der Community (Bank, Polizei, BaFin-Taskforce, Anwalt mit Vorkasse; Quellen Verbraucherzentrale laut dpa 07.05.2026, BaFin laut Börse Online 27.10.2025, web.de 24.01.2025)', feld='Betrug', var='Story', frei_ab='2026-11-25', verwendet='2026-12-10',
      text="""Nach 70.000 $ Verlust hätte ich jedem geglaubt, der sie zurückholt.

Ich kenne den Zustand danach. Man sucht Bestätigung, bei jedem, der sie anbietet.

Dieselben Täter melden sich als Bank, Polizei oder Behörde. Das Geld sei „sichergestellt“, vorher fallen „Gebühren“ an (Quelle: Verbraucherzentrale laut dpa, 07.05.2026). Oder ein „Anwalt“ will Vorkasse (Quelle: web.de).

Wer nach dem Verlust hilft und vorher kassiert, ist der Verlust.

Was würdest du zahlen, um dein Geld zurückzubekommen?"""),

 dict(thema='Nebenjob als „Finanzagent“ oder „Crypto-Assistent“ (fremdes Geld auf dem eigenen Konto, Bitcoin kaufen und weiterleiten; Quelle Verbraucherzentrale 07.08.2026)', feld='Betrug', var='Fall', frei_ab='2026-11-26', verwendet=None,
      text="""Drei Girokonten geschlossen. Das Geld darauf war nie seins.

Peter (Name geändert): Statt Auszahlung kam Geld von Fremden auf sein Girokonto, weiter an ein „Sicherheitskonto“. Drei Konten zu, Schaden laut Anzeige rund 62.000 €.

So werben Betrüger „Finanzagenten“ an: fremdes Geld annehmen, Bitcoin kaufen, weiterleiten. Strafbar als Geldwäsche (Verbraucherzentrale, 07.08.2026).

Wer fremdes Geld weiterschickt, wird vom Opfer zum Verdächtigen.

Was hätte dich gestoppt?"""),

 dict(thema='Nebenjob als „Finanzagent“ oder „Crypto-Assistent“ (fremdes Geld auf dem eigenen Konto, Bitcoin kaufen und weiterleiten; Quelle Verbraucherzentrale 07.08.2026)', feld='Betrug', var='Story', frei_ab='2026-11-26', verwendet='04.12.2026',
      text="""Meine Gebühr: dreimal gezahlt, null bekommen. Beim „Nebenjob“ zahlst du anders.

Ich hab Geld geschickt, um Geld zu bekommen. Beim Job als „Finanzagent“ läuft es umgekehrt: Fremdes Geld landet auf deinem Konto, du kaufst Bitcoin und leitest ihn weiter (Verbraucherzentrale, 07.08.2026).

Beide Male verdient nur einer. Beim Nebenjob kommt die Anzeige wegen Geldwäsche dazu.

Geld, das nur durch dein Konto läuft, kommt als Anzeige zurück.

Würdest du fremdes Geld über dein Konto laufen lassen?"""),

 dict(thema='Panikverkauf Ende 2024 (Damals–Heute, fester Tag statt Panikknopf)', feld='Psychologie', var='These', frei_ab='2026-11-27', verwendet=None,
      text="""Wer ohne Plan kauft, verkauft mit Panik.

Ende 2024 hab ich alle Bitcoin verkauft. Der Kurs fiel, und ich hatte für diesen Tag keine Regel. Am 07.10.2025 stand ein Bitcoin über 126.000 $ (Quelle: Börse Express).

Ein Sparplan mit festem Tag und fester Summe kennt keinen Panikknopf.

Die Regel für rote Tage schreibt man an einem grünen.

Hast du eine Regel für den Tag, an dem dein Depot 30 % im Minus steht?"""),
 dict(thema='Panikverkauf Ende 2024 (Damals–Heute, fester Tag statt Panikknopf)', feld='Psychologie', var='Fall', frei_ab='2026-11-27', verwendet='03.12.2026',
      text="""Ende 2024 alles verkauft. Oktober 2025 ein Rekord über 126.000 $.

Mein Fall, mit Zahlen. Verkauft in Panik, an einem Tag, an dem der Kurs fiel. Zehn Monate später meldete Börse Express am 07.10.2025 ein Allzeithoch über 126.000 $.

Verpasst hab ich das Hoch, weil ich ohne Regel im Markt war. Nie wegen des Kurses.

Wer ohne Regel kauft, verkauft am schlechtesten Tag.

Was war dein teuerster Verkauf?"""),
 dict(thema='Phishing mit Frist (Phishing-Radar der Verbraucherzentrale, 03.11. und 06.11.2026)', feld='Betrug', var='These', frei_ab='2026-11-28', verwendet=None,
      text="""Eine Bank sperrt dein Konto nie per Mail um 23:59 Uhr.

Genau das drohte eine Phishing-Mail am 03.11.2026, Betreff „Zugang läuft heute ab“, Knopf „Zugang sofort entsperren“ (Quelle: Phishing-Radar der Verbraucherzentrale). Am 06.11. folgte eine mit 14 Tagen Frist und Bitte um Ausweiskopie.

Je kürzer die Frist, desto kleiner die Prüfung. Bei Krypto gibt es danach keine Rückbuchung.

Wer dir eine Frist setzt, will deine Prüfung abkürzen.

Welche Frist hat dich zuletzt zum Klicken gebracht?"""),
 dict(thema='Phishing mit Frist (Phishing-Radar der Verbraucherzentrale, 03.11. und 06.11.2026)', feld='Betrug', var='Fall', frei_ab='2026-11-28', verwendet='02.12.2026',
      text="""Zwei Mails, eine Woche, zwei Fristen. Heute 23:59 Uhr und 14 Tage.

Phishing-Radar der Verbraucherzentrale, 03.11.2026: „Zugang läuft heute ab“, Sperre um 23:59 Uhr. 06.11.2026: „Dokumentenprüfung zur Geldwäscheverordnung“, Ausweiskopie hochladen, Sperre ab Tag 15.

Beide im Namen echter Banken, beide mit Knopf und Frist. Bei Krypto-Konten dieselbe Masche, ohne Rückbuchung.

Eine Frist in einer Mail ist ein Werkzeug, kein Service.

Hättest du bei 14 Tagen Frist eher geklickt als bei 24 Stunden?"""),
 dict(thema='Binance-Hack 29.10.2026 (6,3 Mrd. $, gefälschtes Vorstellungsgespräch; Guthaben auf der Börse ist ein Versprechen)', feld='Sicherheit', var='These', frei_ab='2026-11-28', verwendet=None,
      text="""Auf der Börse besitzt du ein Login, keinen Bitcoin.

Am 29.10.2026 flossen bei Binance über 6,3 Mrd. $ ab. Der Einstieg im September: ein gefälschtes Vorstellungsgespräch für einen Entwickler (Quelle: it-daily, 04.11.2026). Binance ersetzte 98 % aus eigener Kasse.

Diesmal reichte die Kasse. Das Guthaben der Kunden hing an ihr, keine Sekunde an einem eigenen Schlüssel.

Ein Login ist ein Zugang, kein Besitz.

Wie lange liegt dein Krypto schon auf einer Börse, ohne dass du es je bewegt hast?"""),
 dict(thema='Binance-Hack 29.10.2026 (6,3 Mrd. $, gefälschtes Vorstellungsgespräch; Guthaben auf der Börse ist ein Versprechen)', feld='Sicherheit', var='Fall', frei_ab='2026-11-28', verwendet='2026-12-10',
      text="""6,34 Mrd. $ in vier Stunden. Acht Wochen Vorbereitung.

Binance, 29.10.2026, 20:05 UTC, Eindämmung 00:10 UTC (Quelle: cryptoticker, 03.11.2026). Der Einstieg im September: ein gefälschtes Vorstellungsgespräch mit Schadsoftware in der Programmieraufgabe. Am 20.10. zwei Rechner von Wallet-Ingenieuren (Quelle: bitcoinbasis, 07.11.2026).

Binance ersetzte 98 % aus eigener Kasse.

Die sicherste Börse ist eine Firma mit Mitarbeitern.

Weißt du aus dem Kopf, wie viel davon auf einer Börse liegt?"""),
 dict(thema='Venezuela: Bolívar verlor 2025 82,7 % gegen den Dollar (52 auf 301 Bolívar je Dollar, Quelle BCV laut EFE 31.12.2025); Schwankung gegen Entwertung', feld='Geldentwertung', var='Fall', frei_ab='2026-11-29', verwendet=None,
      text="""52 Bolívar je Dollar im Januar. 301 im Dezember.

So stand der offizielle Kurs der Zentralbank Venezuelas 2025, ein Minus von 82,7 % in einem Jahr (Quelle: BCV laut EFE, 31.12.2025). Der Mindestlohn blieb bei 130 Bolívar.

Ich lebe hier. Darum stehen alle Preise in Dollar, und Krypto ist Alltag.

Bitcoin schwankt. Ein Bolívar fällt.

Wie viel Prozent dürfte dein Geld im Jahr verlieren, bevor du es wechselst?"""),
 dict(thema='Venezuela: Bolívar verlor 2025 82,7 % gegen den Dollar (52 auf 301 Bolívar je Dollar, Quelle BCV laut EFE 31.12.2025); Schwankung gegen Entwertung', feld='Psychologie', var='These', frei_ab='2026-11-29', verwendet='06.12.2026',
      text="""Bitcoin hat rote Tage. Der Bolívar hatte 2025 ein rotes Jahr.

Minus 82,7 % gegen den Dollar, von 52 auf 301 (Quelle: BCV laut EFE, 31.12.2025). Ich lebe in Venezuela, Preise stehen hier in Dollar.

Bitcoin fiel vom Rekord über 126.000 $ auf unter 60.000 $ (Quellen: Börse Express; dpa-AFX). Geld mit nur einer Richtung tut jeden Tag weh.

Wer Schwankung fürchtet, sollte Entwertung fürchten.

Was wäre dir lieber: ein Kurs, der schwankt, oder Geld, das jedes Jahr weniger kauft?"""),
 dict(thema='Promi-Deepfake-Werbung für Trading-Plattformen (Datensatz 1.350 $ laut OCCRP/test.de 14.10.2025; „10.000 € pro Woche“, kein Impressum, Quelle Verbraucherzentrale Thüringen 09.07.2025; Rentner 251 € Start, 193.000 € am Bildschirm, Kredite 83.000 €, Quelle Verbraucherzentrale Sachsen-Anhalt 24.08.2026)', feld='Betrug', var='These', frei_ab='2026-11-30', verwendet=None,
      text="""Ein bekanntes Gesicht in der Werbung senkt den Preis für dein Vertrauen.

1.350 $ zahlt ein Callcenter laut OCCRP für den Datensatz eines Opfers (Quelle: test.de, 14.10.2025). Davor ein Video: Bild echt, Stimme von einer KI ersetzt, dazu „10.000 € pro Woche“ (Quelle: Verbraucherzentrale Thüringen, 09.07.2025).

Mich hat ein bekanntes Gesicht 5.000 $ gekostet, in einem Coin.

Wer dir aus einem Video Geld verspricht, verdient an deinem Klick.

Welchem Gesicht hast du zuletzt im Netz geglaubt?"""),
 dict(thema='Promi-Deepfake-Werbung für Trading-Plattformen (Datensatz 1.350 $ laut OCCRP/test.de 14.10.2025; „10.000 € pro Woche“, kein Impressum, Quelle Verbraucherzentrale Thüringen 09.07.2025; Rentner 251 € Start, 193.000 € am Bildschirm, Kredite 83.000 €, Quelle Verbraucherzentrale Sachsen-Anhalt 24.08.2026)', feld='Betrug', var='Story', frei_ab='2026-11-30', verwendet='06.12.2026',
      text="""Ein Gesicht, dem ich vertraut hab, kostete mich 5.000 $.

Kein Video, ein Coin. Ein bekanntes Gesicht warb dafür, ich kaufte. Die Macher verkauften auf einmal.

Heute tauscht eine KI die Stimme eines Politikers gegen Werbung für eine Trading-Plattform (Quelle: test.de, 14.10.2025). Ein Rentner startete so mit 251 € und endete mit Krediten über 83.000 € (Quelle: Verbraucherzentrale Sachsen-Anhalt, 24.08.2026).

Ein Gesicht ist Werbung, kein Beleg.

Welchem Gesicht hättest du Geld anvertraut?"""),
 dict(thema='Wallet-Drainer und Fake-Airdrop (494 Mio. $ 2024, über 300.000 Wallet-Adressen, 56,7 % per Permit-Unterschrift, Quelle Scam Sniffer laut BleepingComputer 05.01.2025)', feld='Sicherheit', var='These', frei_ab='2026-12-01', verwendet='04.12.2026',
      text="""Gratis-Coins kosten mehr als jeder Kauf.

Wallet-Drainer holten 2024 rund 494 Mio. $ von über 300.000 Wallet-Adressen (Quelle: Scam Sniffer laut BleepingComputer, 05.01.2025). Der Köder war fast immer ein Geschenk: ein Airdrop mit Frist.

Gestohlen wurde kein Passwort. Jeder hat auf „Bestätigen“ gedrückt und der Seite den Zugriff erlaubt.

Wer dir Coins schenkt, will deine Unterschrift.

Hast du schon mal eine Wallet mit einer Seite verbunden, weil es dort etwas gratis gab?"""),
 dict(thema='Wallet-Drainer und Fake-Airdrop (494 Mio. $ 2024, über 300.000 Wallet-Adressen, 56,7 % per Permit-Unterschrift, Quelle Scam Sniffer laut BleepingComputer 05.01.2025)', feld='Sicherheit', var='Story', frei_ab='2026-12-01', verwendet=None,
      text="""Eine App, die echt aussah, kostete mich 70.000 $. Heute reicht eine Seite.

Die Wallet-App hab ich geladen, weil sie echt aussah. Den Anbieter gab es als App nie.

Heute verspricht eine Seite einen Airdrop, du verbindest die Wallet und drückst „Bestätigen“. So gingen 2024 rund 494 Mio. $ weg (Quelle: Scam Sniffer laut BleepingComputer, 05.01.2025).

Echt aussehen ist die ganze Arbeit des Betrügers.

Liest du, was du in der Wallet bestätigst, oder drückst du durch?"""),
 dict(thema='Love Scam mit Krypto-Plattform (rund 14 Mio. € in zwölf Monaten, fast tausend Fälle in Baden-Württemberg, Quelle Stuttgarter Zeitung nach dpa 20.02.2026)', feld='Betrug', var='These', frei_ab='2026-12-02', verwendet='08.12.2026',
      text="""Wer dich liebt, schickt dir keine Wallet-Adresse.

Love Scam, Baden-Württemberg: rund 14 Mio. € in zwölf Monaten, fast tausend Fälle (Quelle: Stuttgarter Zeitung nach dpa, 20.02.2026). Erst Zuneigung, dann „meine Plattform“, dann die Gebühr vor der Auszahlung.

Die Gebühr kenne ich. Meine „Netzwerkgebühr“ hab ich zwei-, dreimal gezahlt, ausgezahlt wurde nie.

Zuneigung mit Einzahlung ist ein Verkaufsgespräch.

Würdest du Geld auf eine Plattform legen, die dir dein Chat-Partner empfiehlt?"""),
 dict(thema='Love Scam mit Krypto-Plattform (rund 14 Mio. € in zwölf Monaten, fast tausend Fälle in Baden-Württemberg, Quelle Stuttgarter Zeitung nach dpa 20.02.2026)', feld='Betrug', var='Story', frei_ab='2026-12-02', verwendet=None,
      text="""Mein Betrüger brauchte keinen Schatz. Ein bekannter Name reichte.

Auf Instagram schrieb mir der Account eines Traders. Gewinn auf dem Bildschirm, dann die „Netzwerkgebühr“ vor der Auszahlung. Zwei-, dreimal gezahlt, ausgezahlt nie.

Beim Love Scam läuft dasselbe mit Herz statt Name: rund 14 Mio. € in zwölf Monaten in Baden-Württemberg (Quelle: Stuttgarter Zeitung nach dpa, 20.02.2026).

Der Köder wechselt, die Gebühr bleibt.

Welcher Köder hätte bei dir gezogen: Name oder Herz?"""),
 dict(thema='Gefälschte AML-Verifizierung der Wallet (Fall Elena, Markus, Leon, Sabine, Namen geändert; Travel Rule seit 30.12.2024, Verordnung (EU) 2023/1113; gefälschte AML-Check-Seiten, Quelle Malwarebytes 19.08.2026)', feld='Sicherheit', var='These', frei_ab='2026-12-04', verwendet=None,
      text="""Eine Prüfung, die deine 12 Wörter braucht, prüft nur dein Guthaben.

Vier aus meiner Community, Elena, Markus, Leon und Sabine (Namen geändert), bekamen vom „AML-Supporter“ dieselbe Nachricht: Wallet verifizieren, neue Geldwäscheregeln. Alle vier gaben die Seed-Phrase heraus. Danach war das Geld weg.

Echte Regeln gibt es seit dem 30.12.2024, sie treffen die Börse (Verordnung (EU) 2023/1113).

Behördenwort plus Wörter-Abfrage ergibt eine leere Wallet.

Welches Wort hätte dich stutzig gemacht?"""),
 dict(thema='Gefälschte AML-Verifizierung der Wallet (Fall Elena, Markus, Leon, Sabine, Namen geändert; Travel Rule seit 30.12.2024, Verordnung (EU) 2023/1113; gefälschte AML-Check-Seiten, Quelle Malwarebytes 19.08.2026)', feld='Sicherheit', var='Story', frei_ab='2026-12-04', verwendet=None,
      text="""Ein Anrufer wollte meine 12 Wörter. Ich gab ihm zwölf erfundene.

Er sprach von „synchronisieren“. Bei vier Leuten aus meiner Community, Elena, Markus, Leon und Sabine (Namen geändert), hieß es „verifizieren“ wegen Geldwäscheregeln. Sie gaben die echten heraus. Danach war das Geld weg.

Mein Anrufer ist ausgerastet, als er es merkte.

Das Wort wechselt. Die Forderung bleibt dieselbe.

Zwölf Wörter, die ein Fremder hört, sind keine Wallet mehr.

Wie hättest du auf „verifizieren“ reagiert?"""),

 dict(thema='Bitcoin-Automat: Anruf von „Polizei“ oder „Behörde“, Bargeld abheben, QR-Code (FBI: über 388 Mio. $ 2025)', feld='Betrug', var='These', frei_ab='2026-12-07', verwendet='2026-12-11',
      text="""Wer dein Geld „in Sicherheit bringen“ will, bringt es zu sich.

2025 meldeten Opfer in den USA über 388 Mio. $, verschwunden über Bitcoin-Automaten. Über 13.400 Meldungen, mehr als die Hälfte von Menschen über 50 (Quelle: FBI, 15.05.2026). Der Ablauf ist immer gleich: Anruf, Bargeld abheben, Automat, QR-Code.

Die Rettung kommt vom Anrufer. Das Geld landet beim Anrufer.

Eine Behörde mit QR-Code ist ein Anrufer mit Wallet.

Würdest du Bargeld abheben, weil ein Anrufer dein Konto retten will?"""),

 dict(thema='Bitcoin-Automat: Anruf von „Polizei“ oder „Behörde“, Bargeld abheben, QR-Code (FBI: über 388 Mio. $ 2025)', feld='Betrug', var='Story', frei_ab='2026-12-07', verwendet=None,
      text="""Mein Anrufer wollte 12 Wörter. Andere schicken dich zum Bitcoin-Automaten.

Aus der Community eines Mining-Anbieters rief einer an: Wallet „synchronisieren“, dafür die 12 Wörter. Ich las zwölf erfundene vor. Er rastete aus.

Die Variante ohne Wallet: Bargeld abheben, zum Bitcoin-Automaten, QR-Code scannen. 2025 in den USA über 388 Mio. $ (Quelle: FBI, 15.05.2026).

Wer am Telefon einen Weg zu deinem Geld sucht, hat ihn schon.

Welchen Satz hat ein Anrufer bei dir zuletzt versucht?"""),

 dict(thema='Mt. Gox: größte Börse, rund 850.000 Bitcoin weg 2014, Rückzahlungen ab 5. Juli 2024 (Quelle The Block, 18.07.2024)', feld='Sicherheit', var='These', frei_ab='2026-12-10', verwendet='13.12.2026',
      text="""Die größte Börse der Welt war zehn Jahre lang eine Warteschlange.

Mt. Gox, Anfang 2013 über 70 % aller Bitcoin-Transaktionen. Februar 2014 Insolvenz, rund 850.000 Bitcoin fehlten. Erste Rückzahlung am 5. Juli 2024 (Quelle: The Block, 18.07.2024).

Größe zeigt, wie viele mitwarten. Sicherheit zeigt sie nie.

Wer den Schlüssel hält, braucht keine Warteschlange.

Welche Börse hältst du heute für zu groß zum Scheitern?"""),

 dict(thema='Mt. Gox: größte Börse, rund 850.000 Bitcoin weg 2014, Rückzahlungen ab 5. Juli 2024 (Quelle The Block, 18.07.2024)', feld='Psychologie', var='Story', frei_ab='2026-12-10', verwendet=None,
      text="""Mt.-Gox-Kunden warteten zehn Jahre auf Bitcoin. Meine hab ich freiwillig hergegeben.

Februar 2014: Insolvenz, rund 850.000 Bitcoin fehlten. Erste Rückzahlung am 5. Juli 2024 (Quelle: The Block, 18.07.2024).

Ende 2024 hatte ich Zugriff, jederzeit. Ich hab alle Bitcoin in Panik verkauft.

Denen nahm die Börse den Zugriff. Mir nahm ihn mein Puls.

Der Schlüssel in der Hand schützt vor fremden Fehlgriffen, nie vor eigenen.

Hast du schon mal verkauft, nur weil du es konntest?"""),

 dict(thema='Betrug als Mietprodukt: Eurojust-Aktion vom 03.11.2026 (17 Orte, über 100 Server, sieben Festnahmen, Schaden über 4 Mio. €; Firma in Zypern und Israel lieferte Plattformen an Callcenter in Albanien, Kosovo und Nordmazedonien; Anzeige eines Ehepaars aus Deutschland 2022)', feld='Betrug', var='These', frei_ab='2026-12-15', verwendet=None,
      text="""Betrug braucht keinen Betrüger mehr. Nur einen Mietvertrag.

Eurojust, 03.11.2026: Eine Firma in Zypern und Israel lieferte Plattformen an Callcenter in Albanien, Kosovo und Nordmazedonien. Über 100 Server, sieben Festnahmen, Schaden über 4 Mio. €.

Die Seite ist Ware. Das Callcenter mietet sie. Du zahlst.

Mein Cloud-Mining: 4.000 bis 5.000 $ für ein Dashboard ohne Rechner.

Eine Handelsplattform aus dem Katalog handelt nur mit dir.

Erkennst du eine Plattform, die es hundertfach gibt?"""),

 dict(thema='Betrug als Mietprodukt: Eurojust-Aktion vom 03.11.2026 (17 Orte, über 100 Server, sieben Festnahmen, Schaden über 4 Mio. €; Firma in Zypern und Israel lieferte Plattformen an Callcenter in Albanien, Kosovo und Nordmazedonien; Anzeige eines Ehepaars aus Deutschland 2022)', feld='Betrug', var='Story', frei_ab='2026-12-15', verwendet=None,
      text="""Ein Ehepaar zeigte 2022 an. Vier Jahre später fielen über 100 Server.

Ihr Erspartes lag auf einer Handelsplattform, der Gewinn kam nie raus. Ihre Anzeige führte zu 17 Durchsuchungen und sieben Festnahmen, Schaden insgesamt über 4 Mio. € (Quelle: Eurojust, 03.11.2026).

Nach meinen Verlusten hab ich lange andere gefragt, ob das Betrug war. Das Ehepaar fragte die Polizei.

Eine Anzeige rettet selten das eigene Geld, oft das nächste.

Hast du einen Verlust je gemeldet oder lieber geschwiegen?"""),

 dict(thema='FAQ: Kann man Bitcoin hacken? (2025 rund 3,4 Mrd. $ gestohlen, rund 158.000 Fälle bei privaten Wallets, Quelle Chainalysis laut The Block 18.12.2025; gestohlen wird an Börse, App und Mensch)', feld='Sicherheit', var='These', frei_ab='2026-12-12', verwendet=None,
      text="""Die Angst vor dem Hacker schützt dich vor dem falschen Dieb.

2025 wurden rund 3,4 Mrd. $ Krypto gestohlen, rund 158.000 Fälle trafen private Wallets (Quelle: Chainalysis, laut The Block, 18.12.2025).

Die Börse hält den Schlüssel. Die App zeigt eine Zahl. Der Mensch fragt nach deinen 12 Wörtern. Durch diese drei Türen ging das Geld.

Wer den Schlüssel hält, hat das Geld, Hack hin oder her.

Weißt du, wer gerade den Schlüssel zu deinem Krypto hält?"""),

 dict(thema='FAQ: Kann man Bitcoin hacken? (2025 rund 3,4 Mrd. $ gestohlen, rund 158.000 Fälle bei privaten Wallets, Quelle Chainalysis laut The Block 18.12.2025; gestohlen wird an Börse, App und Mensch)', feld='Sicherheit', var='Story', frei_ab='2026-12-12', verwendet=None,
      text="""Meine 70.000 $ hat kein Hacker geholt. Ich hab sie selbst rausgetragen.

„Kann man Bitcoin hacken?“ Ich hab auf die Technik geschaut. Gestohlen wurde woanders: Ich hab eine Wallet-App geladen, weil sie echt aussah. Den Anbieter gab es als Handy-App nie. 70.000 $ weg.

2025 wurden rund 3,4 Mrd. $ Krypto gestohlen (Quelle: Chainalysis, laut The Block, 18.12.2025).

Die Tür zur Wallet öffnet meistens der Besitzer selbst.

Woher kam der Download-Link deiner Wallet-App?"""),

 dict(thema='FAQ: Kann man Bitcoin hacken? (2025 rund 3,4 Mrd. $ gestohlen, rund 158.000 Fälle bei privaten Wallets, Quelle Chainalysis laut The Block 18.12.2025; gestohlen wird an Börse, App und Mensch)', feld='Sicherheit', var='Fall', frei_ab='2026-11-28', verwendet='05.12.2026',
      text="""3,4 Mrd. $ Krypto gestohlen 2025. Gehackt wurde Bitcoin dabei nie.

FAQ: „Kann man Bitcoin hacken?“ Rund 3,4 Mrd. $ weg, rund 158.000 Fälle trafen private Wallets (Quelle: Chainalysis, laut The Block, 18.12.2025).

Bei mir: Ein Anrufer wollte meine 12 Wörter, zum „Synchronisieren“. Ich las ihm zwölf erfundene vor. Er rastete aus. Gehackt hätte er null, eingegeben alles.

Wer deine 12 Wörter hat, braucht keinen Hack.

Wer hat deine 12 Wörter schon mal gesehen, außer dir?"""),

 dict(thema='Operation Herakles: 843 potenzielle Opfer in zwei Wochen, Ehepaar kurz vor 50.000 € (Quelle LKA Baden-Württemberg, 19.11.2026)', feld='Betrug', var='These', frei_ab='2026-12-13', verwendet=None,
      text="""843 Namen auf einer Liste der Polizei, alle mitten im Betrug.

These: Eine Frist am Telefon ist ein Werkzeug, kein Angebot.

Das LKA Baden-Württemberg fand in zwei Wochen 843 Menschen mitten im Anlagebetrug. Ein Ehepaar stand kurz vor 50.000 € (Quelle: LKA BW, 19.11.2026).

Meine „Netzwerkgebühr“ kam auch mit Frist. Zwei-, dreimal gezahlt, Auszahlung nie.

Wer heute zahlen muss, zahlt für den Druck.

Welche Frist hat dich zuletzt zu einer Zahlung gedrängt?"""),
 dict(thema='Operation Herakles: 843 potenzielle Opfer in zwei Wochen, Ehepaar kurz vor 50.000 € (Quelle LKA Baden-Württemberg, 19.11.2026)', feld='Betrug', var='Story', frei_ab='2026-12-13', verwendet=None,
      text="""843 Namen in zwei Wochen. Die Polizei rief vor der Überweisung an.

Bei mir rief keiner an. Ein Instagram-Kontakt handelte angeblich per Bot für mich. Vor der Auszahlung fehlte eine „Netzwerkgebühr“. Ich zahlte, dann wieder. Die Auszahlung kam nie.

Das LKA Baden-Württemberg fand 843 Menschen mitten im Anlagebetrug. Ein Ehepaar kurz vor 50.000 € behielt sein Geld (Quelle: LKA BW, 19.11.2026).

Wer vor der Überweisung einen fragt, braucht danach keine Polizei.

Wen fragst du, bevor du überweist?"""),
 dict(thema='OneCoin: Kurs von der Firma festgelegt, keine öffentliche Blockchain, über 4 Mrd. $ von 3,5 Millionen Menschen, Mitgründer 20 Jahre Haft (Quelle US-Justizministerium, 12.09.2023)', feld='Betrug', var='Fall', frei_ab='2026-12-14', verwendet=None,
      text="""3,5 Millionen Käufer, 4 Mrd. $, Blockchain nie öffentlich.

OneCoin nannte seinen Kurs Angebot und Nachfrage. Festgelegt hat ihn die Firma. Mitgründer Greenwood: 20 Jahre Haft, über 300 Mio. $ für sich (Quelle: US-Justizministerium, 12.09.2023).

Mein Influencer-Coin war kleiner, das Prinzip gleich. 5.000 $ weg, als die Macher auf einmal verkauften.

Wer den Kurs stellt, stellt auch den Ausgang.

Woher weißt du, dass fremde Käufer den Kurs deines Coins machen?"""),
 dict(thema='OneCoin: Kurs von der Firma festgelegt, keine öffentliche Blockchain, über 4 Mrd. $ von 3,5 Millionen Menschen, Mitgründer 20 Jahre Haft (Quelle US-Justizministerium, 12.09.2023)', feld='Psychologie', var='Story', frei_ab='2026-12-14', verwendet=None,
      text="""4 Mrd. $ Jubel, null Antwort auf die Frage nach dem Team.

Als Admin einer Coin-Gruppe fragte ich nach dem Entwicklerteam. Keine Antwort, nur Kurs-Jubel. Ein Fake mit meinem Namen räumte derweil Wallets leer, geschätzt 4.000 bis 5.000 €.

OneCoin war die große Version: Kurs von der Firma, über 4 Mrd. $ von 3,5 Millionen Menschen (Quelle: US-Justizministerium, 12.09.2023).

Ein steigender Kurs beantwortet keine Frage.

Wer antwortet in deiner Gruppe, wenn du nach den Machern fragst?"""),
 dict(thema='FaceStealer: Videocall mit abgespieltem Video eines Bekannten, Befehl einfügen, Wallet Monate später leer, über 400 Mio. $ in 18 Monaten (Quelle cryptoticker.io, 13.11.2026, nach FBI und US-Justizministerium)', feld='Sicherheit', var='These', frei_ab='2026-12-14', verwendet=None,
      text="""Über 400 Mio. $ weg, ohne eine Frage nach den 12 Wörtern.

These: Der Videocall ist die neue Seed-Abfrage.

FaceStealer, laut FBI aus Nordkorea: gekapertes Konto eines Bekannten, Zoom-Kopie, Video eines früheren Opfers, dann „Dein Ton ist aus, füg den Befehl ein“ (Quelle: cryptoticker.io, 13.11.2026).

Mein Anrufer fragte mich nach den 12 Wörtern. Der Befehl fragt nie.

Ein Befehl im Call ist eine Seed-Phrase-Abfrage ohne Frage.

Würdest du im Call einen Befehl einfügen, wenn alle drängen?"""),
 dict(thema='FaceStealer: Videocall mit abgespieltem Video eines Bekannten, Befehl einfügen, Wallet Monate später leer, über 400 Mio. $ in 18 Monaten (Quelle cryptoticker.io, 13.11.2026, nach FBI und US-Justizministerium)', feld='Sicherheit', var='Story', frei_ab='2026-12-14', verwendet=None,
      text="""Ein Fake mit meinem Namen räumte Wallets leer. Heute reicht ein Video.

In einer Coin-Gruppe schrieb ein Account mit meinem Namen Mitglieder an. Geschätzt 4.000 bis 5.000 € weg.

FaceStealer: Im gefälschten Videocall läuft ein Video des echten Bekannten. Deins wird dabei aufgenommen und lädt danach deine Kontakte ein. Über 400 Mio. $ in 18 Monaten (Quelle: cryptoticker.io, 13.11.2026).

Ein Gesicht im Call ist ein Video, kein Mensch.

Woran erkennst du im Call, dass der andere live ist?"""),

 dict(thema='Pump and Dump in Telegram-Gruppen (438 Drahtzieher, rund 250 Mio. $ im Jahr, 3,2 Billionen $ künstliches Volumen, Forscher des University College London, Quelle TechRadar 02.04.2025)', feld='Betrug', var='These', frei_ab='2026-12-21', verwendet=None,
      text="""438 Leute, 3,2 Billionen $ Handel. Echt war davon null.

These: Ein Kaufsignal mit Uhrzeit ist ein Verkaufssignal für den Absender.

Forscher des University College London zählten 438 Drahtzieher hinter den meisten Pump-and-Dump-Runden, rund 250 Mio. $ im Jahr, meist über Telegram (Quelle: TechRadar, 02.04.2025). Verkauft wird, sobald genug Käufer drin sind.

Wer den Startschuss gibt, steht längst am Ziel.

Hast du schon mal auf ein Signal mit Uhrzeit gekauft, und wie ging es aus?"""),

 dict(thema='Pump and Dump in Telegram-Gruppen (438 Drahtzieher, rund 250 Mio. $ im Jahr, 3,2 Billionen $ künstliches Volumen, Forscher des University College London, Quelle TechRadar 02.04.2025)', feld='Einstieg', var='Story', frei_ab='2026-12-21', verwendet=None,
      text="""Zwei Tage Thema im Chat. Mein Konto: ein Minus in echten Dollar.

Mein Memecoin kam aus einem Chat. Alle redeten, alle kauften, ich auch. Was der Coin kann: keine Ahnung.

Heute weiß ich, wie solche Runden laufen: 438 Drahtzieher stecken laut University College London hinter den meisten, rund 250 Mio. $ im Jahr (Quelle: TechRadar, 02.04.2025). Der Chat war die Verkaufsstelle.

Ein Chat, in dem alle kaufen, braucht jemanden, der verkauft.

Wer in deinem Chat hat den letzten Coin zuerst genannt?"""),

 dict(thema='Fake-Admin mit meinem Namen in der Telegram-Gruppe eines Coin-Projekts (Mitglieder privat angeschrieben, Wallets leergeräumt, geschätzt 4.000 bis 5.000 €)', feld='Betrug', var='Fall', frei_ab='2026-12-22', verwendet=None,
      text="""Geschätzt 4.000 bis 5.000 €. Gestohlen mit meinem Namen.

Telegram-Gruppe eines Coin-Projekts, ich als Admin. Ein Fake-Account mit meinem Namen schrieb Mitglieder privat an. Wer antwortete, verlor seine Wallet. Auf meine Fragen nach dem Entwicklerteam: keine Antwort.

Der Betrüger brauchte keinen Hack. Er brauchte einen Namen, dem die Gruppe vertraut, und ein privates Fenster.

Vertrauen in einen Namen ist Vertrauen in ein Textfeld.

Wie prüfst du, ob der Admin, der dir schreibt, der echte ist?"""),

 dict(thema='Fake-Admin mit meinem Namen in der Telegram-Gruppe eines Coin-Projekts (Mitglieder privat angeschrieben, Wallets leergeräumt, geschätzt 4.000 bis 5.000 €)', feld='Betrug', var='These', frei_ab='2026-12-22', verwendet=None,
      text="""Der Admin-Titel ist drei Buchstaben, die jeder haben kann.

In der Telegram-Gruppe eines Coin-Projekts war ich Admin. Ein zweiter Account mit meinem Namen schrieb die Mitglieder privat an, geschätzt 4.000 bis 5.000 € weg. Mein Name, mein Titel, seine Wallet.

Telegram zeigt dir einen Namen. Die Blockchain zeigt dir, wohin das Geld ging. Nur eins davon lässt sich frei wählen.

Ein Name im Chat ist keine Identität.

Würdest du einem Admin dein Wallet-Bild schicken, wenn er dich privat darum bittet?"""),
 dict(thema='Angst vor Wertverlust und Bestätigungssuche (Bitkom, 20.05.2025: 1.004 Befragte, 71 % lehnen einen Kauf derzeit ab, 76 % davon aus Angst vor Wertverlust, 50 % fürchten den Verlust des Zugriffs, 26 % wissen nie, wie man kauft)', feld='Psychologie', var='Fall', frei_ab='2026-12-25', verwendet=None,
      text="""71 von 100 wollen keine Krypto. 76 % davon aus Angst vor dem Verlust.

Von denen, die einen Kauf ablehnen, fürchten 76 % den Wertverlust, 50 % den Verlust des Zugriffs (Quelle: Bitkom, 20.05.2025, 1.004 Befragte).

Mein Verlust kam aus keiner dieser Richtungen. Weit über 70.000 $ gingen an Betrüger und an Coins, die ich nie verstanden hab.

Die Angst zeigt auf den Kurs. Das Geld geht durch die Hintertür.

Wovor hast du beim Thema Krypto am meisten Angst?"""),
 dict(thema='Angst vor Wertverlust und Bestätigungssuche (Bitkom, 20.05.2025: 1.004 Befragte, 71 % lehnen einen Kauf derzeit ab, 76 % davon aus Angst vor Wertverlust, 50 % fürchten den Verlust des Zugriffs, 26 % wissen nie, wie man kauft)', feld='Psychologie', var='These', frei_ab='2026-12-25', verwendet=None,
      text="""Angst vor dem Verlust schützt vor keinem Verlust.

76 % derer, die Krypto ablehnen, fürchten den Wertverlust (Quelle: Bitkom, 20.05.2025, 1.004 Befragte). Die Angst hatte ich auch. Gekauft hab ich trotzdem, nach dem Ja von Fremden.

Angst bremst den ersten Schritt und keinen Betrüger. Meine 70.000 $ nahm eine Wallet-App, die echt aussah. Angst war da.

Wer aus Angst fremde Bestätigung sucht, kauft am Ende fremde Fehlgriffe.

Hat dich Angst schon mal vor einem Kauf bewahrt, oder nur verzögert?"""),
]
