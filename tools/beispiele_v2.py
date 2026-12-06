# Beispiele nach Abschnitt 3a (Hook -> Retain -> Reward, Vorgabe vom 07.10.2026): Beitraege 17 bis 19.
# Aufbau je Karussell: Hook mit Zahl plus Konsequenz plus Luecke -> Beleg auf Folie 2 -> ein Punkt je Folie mit Sog-Zeile
# -> Merkzettel zum Speichern -> ein CTA. Aufruf wie beispiele.py; NM und OUT als Umgebungsvariablen setzen.
import sys, json, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gen import *

A = lambda t: '<span class="acc">%s</span>' % t
D = lambda t: (t, 'dim')
TAGS = '#krypto #kryptowährung #kryptowährungen #bitcoindeutschland #bitcoinkaufen #bitcoinfüranfänger #kryptofüranfänger #kryptobetrug #anlagebetrug #onlinebetrug #betrugsmasche #kryptosicherheit #kryptowallet #finanzbildung #geldanlage #vermögensaufbau'
TRAINING = 'Die 3 Fehlgriffe, an denen Krypto-Anfänger ihr Geld verlieren, zeige ich dir im %s' % A('kostenlosen Training.')

POSTS = {}

# ---------- Beitrag 17: Schritt-fuer-Schritt (4 Fragen vor jedem Coin-Kauf) ----------
POSTS['beitrag-17'] = dict(
    date='2026-10-12', fmt='Schritt-für-Schritt-Anleitung', topic='Mein Vorgehen vor jedem Coin-Kauf: 4 Fragen (Influencer-Coin, 5.000 $, Rug Pull)',
    slides=[
        s_hook('SCHRITT FÜR SCHRITT', '5.000 $ für einen Coin, den ich keinem erklären konnte. %s stelle ich seitdem vor jedem Kauf.' % A('4 Fragen'),
               sub='Mein Vorgehen, bevor Geld fließt. Grob, der Rest im Training.', cue='Zuerst, was mich 5.000 $ gekostet hat &#8594;', size=''),
        s_proof('MEIN LEHRGELD', 'Ein Influencer-Coin. Bekanntes Gesicht, unbekanntes Team.',
                big='5.000 $', big_sub='weg, als die Macher ihre Coins auf einmal verkauften. Rug Pull.',
                cue='Die erste Frage hätte das verhindert &#8594;'),
        s_point('FRAGE 1', 'Wer hat den Coin gemacht?',
                ['Ein Name, ein Gesicht, ein Team, das antwortet.', D('Kein Team, kein Kauf. Ein Gesicht mit Reichweite zählt dafür null.')],
                cue='Frage 2 trennt Hype von Substanz &#8594;'),
        s_point('FRAGE 2', 'Wie viel halten die Macher selbst?',
                ['Halten sie den Großteil, gehört der Coin ihnen. Sie entscheiden, wann der Kurs fällt.', D('Beim Rug Pull verkaufen sie alles auf einmal. Die Käufer halten den Rest.')],
                cue='Frage 3 kostet dich 30 Sekunden &#8594;'),
        s_point('FRAGE 3', 'Welche Börse handelt ihn?',
                ['Eine Börse mit Namen, die ihn auch wieder zurücknimmt.', D('Ein Token, den keine Börse handelt, ist nur ein Name im Wallet-Bildschirm.')],
                cue='Die letzte Frage stelle ich mir selbst &#8594;'),
        s_point('FRAGE 4', 'Kann ich ihn in zwei Sätzen erklären?',
                ['Was er tut und warum ihn jemand braucht.', D('Bleibe ich stecken, bleibt das Geld, wo es ist.')],
                cue='Dein Merkzettel für den nächsten Kauf &#8594;'),
        s_memo('ZUM SPEICHERN', 'Die 4 Fragen, %s' % A('bevor Geld fließt.'), 'Dein Merkzettel', [
            'Wer hat den Coin gemacht? Name, Gesicht, Team.',
            'Wie viel halten die Macher selbst?',
            'Welche Börse handelt ihn?',
            'Kann ich ihn in zwei Sätzen erklären?',
        ], 'Speichere dir das für den nächsten Coin, den dir jemand empfiehlt.'),
        s_point('KOSTENLOSES TRAINING', TRAINING, ['Link in meiner Bio.'], meta=True, size='m'),
    ],
    alts=['Schritt für Schritt: 5.000 $ für einen Coin, den ich keinem erklären konnte. 4 Fragen stelle ich seitdem vor jedem Kauf',
          'Mein Lehrgeld: 5.000 $ weg, als die Macher eines Influencer-Coins ihre Coins auf einmal verkauften, Rug Pull',
          'Frage 1: Wer hat den Coin gemacht? Ein Name, ein Gesicht, ein Team, das antwortet. Kein Team, kein Kauf',
          'Frage 2: Wie viel halten die Macher selbst? Halten sie den Großteil, gehört der Coin ihnen',
          'Frage 3: Welche Börse handelt ihn? Ein Token ohne Börse ist nur ein Name im Wallet-Bildschirm',
          'Frage 4: Kann ich ihn in zwei Sätzen erklären? Bleibe ich stecken, bleibt das Geld, wo es ist',
          'Merkzettel, die 4 Fragen, bevor Geld fließt: Wer hat den Coin gemacht, wie viel halten die Macher, welche Börse handelt ihn, kann ich ihn erklären. Speichere dir das',
          'Die 3 Fehlgriffe, an denen Krypto-Anfänger ihr Geld verlieren, zeige ich dir im kostenlosen Training, Link in meiner Bio'],
    caption='''Ein bekanntes Gesicht hat mich 5.000 $ gekostet. Heute stelle ich vier Fragen, bevor ich einen Coin kaufe.

Der Coin kam von einem Influencer. Ich hab gekauft, ohne zu wissen, wer dahintersteht und wie viel die Macher selbst halten. Dann verkauften sie alles auf einmal, der Kurs fiel senkrecht, die Käufer hielten den Rest. Rug Pull heißt das.

Mein Vorgehen seitdem, grob:
1. Wer hat den Coin gemacht? Name, Gesicht, ein Team, das antwortet. Kein Team, kein Kauf.
2. Wie viel halten die Macher selbst? Halten sie den Großteil, gehört der Coin ihnen.
3. Welche Börse handelt ihn? Ein Token ohne Börse ist nur ein Name im Wallet-Bildschirm.
4. Kann ich ihn in zwei Sätzen erklären? Bleibe ich stecken, bleibt das Geld, wo es ist.

Vier Fragen, 5.000 $ billiger als meine Version. Wie das in mein System aus vier Schritten passt, zeige ich im Training.

Für alle, die mit Krypto und Bitcoin anfangen und gerade einen Coin empfohlen bekommen haben.

Die 3 Fehlgriffe, an denen Krypto-Anfänger ihr Geld verlieren, zeige ich dir im kostenlosen Training. Link in meiner Bio.''')

# ---------- Beitrag 18: FAQ (zu spaet fuer Bitcoin?) ----------
POSTS['beitrag-18'] = dict(
    date='2026-10-13', fmt='FAQ beantworten', topic='FAQ: „Zu spät für Bitcoin?“ (Panikverkauf Ende 2024, Sparplan statt Timing)',
    slides=[
        s_hook('FAQ', '„Zu spät für Bitcoin?“ Die Frage hat mich Ende 2024 %s' % A('alle Bitcoin gekostet.'),
               sub='Was ich Anfängern heute darauf antworte.', cue='Zuerst, was damals passierte &#8594;', size=''),
        s_proof('WAS PASSIERTE', 'Ich wollte den perfekten Moment treffen und traf den schlechtesten.',
                big='Ende 2024', big_sub='alle Bitcoin verkauft. In Panik, auf der Suche nach dem richtigen Zeitpunkt.',
                cue='Der Haken an der Frage &#8594;'),
        s_point('DER HAKEN', 'Zu spät war ich nie. %s' % A('Zu hastig schon.'),
                ['Die Frage „zu spät?“ sucht einen Moment. Der Markt kennt keinen.', D('Wer auf den richtigen Tag wartet, kauft oder verkauft in Panik. Bei mir war es der Verkauf.')],
                size='m', cue='Was ich stattdessen mache &#8594;'),
        s_point('MEINE ANTWORT', 'Sparplan statt Timing.',
                ['Ein fester Tag, eine feste Summe. Der Kurs entscheidet nie.', D('Keine Kursprognose, keine Gewinnzusage. Meine Erfahrung nach 70.000 $ Lehrgeld.')],
                cue='Dazu zwei Regeln für den Anfang &#8594;'),
        s_point('ZWEI REGELN', 'Klein anfangen. %s' % A('Verstehen, was du kaufst.'),
                ['Mit 100 € siehst du denselben Kurs wie mit 10.000 €. Nur billiger.', D('Jeder Kauf, den du erklären kannst, hält Panik aus.')],
                size='m', cue='Dein Merkzettel &#8594;'),
        s_memo('ZUM SPEICHERN', 'Die Antwort auf „zu spät?“ %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Es gibt keinen richtigen Tag. Nur einen festen.',
            'Fester Tag, feste Summe, egal wo der Kurs steht.',
            'Klein anfangen, bis du verstehst, was du kaufst.',
            'Panik verkauft immer zum schlechtesten Zeitpunkt.',
        ], 'Speichere dir das, bevor der nächste Kurs-Alarm kommt.'),
        s_point('KOSTENLOSES TRAINING', TRAINING, ['Link in meiner Bio.'], meta=True, size='m'),
    ],
    alts=['FAQ: Zu spät für Bitcoin? Die Frage hat mich Ende 2024 alle Bitcoin gekostet. Was ich Anfängern heute darauf antworte',
          'Was passierte: Ende 2024 alle Bitcoin verkauft, in Panik, auf der Suche nach dem richtigen Zeitpunkt',
          'Der Haken: Zu spät war ich nie, zu hastig schon. Die Frage sucht einen Moment, der Markt kennt keinen',
          'Meine Antwort: Sparplan statt Timing. Ein fester Tag, eine feste Summe, der Kurs entscheidet nie. Keine Kursprognose, keine Gewinnzusage',
          'Zwei Regeln: Klein anfangen, verstehen, was du kaufst. Mit 100 Euro siehst du denselben Kurs wie mit 10.000 Euro',
          'Merkzettel, die Antwort auf zu spät in vier Zeilen: kein richtiger Tag, nur ein fester; fester Tag, feste Summe; klein anfangen; Panik verkauft zum schlechtesten Zeitpunkt',
          'Die 3 Fehlgriffe, an denen Krypto-Anfänger ihr Geld verlieren, zeige ich dir im kostenlosen Training, Link in meiner Bio'],
    caption='''„Ist es zu spät für Bitcoin?“ Die Frage bekomme ich am häufigsten. Ich hab sie mir selbst gestellt, und sie hat mich Ende 2024 alle Bitcoin gekostet.

Ich wollte den perfekten Moment treffen. Stattdessen hab ich in Panik verkauft, zum schlechtesten Zeitpunkt, den ich mir hätte aussuchen können.

Zu spät war ich nie. Zu hastig schon. Die Frage „zu spät?“ sucht einen Moment. Der Markt kennt keinen. Wer auf den richtigen Tag wartet, handelt irgendwann aus dem Bauch.

Was ich heute anders mache:
– Sparplan statt Timing: ein fester Tag, eine feste Summe. Der Kurs entscheidet nie.
– Klein anfangen: Mit 100 € siehst du denselben Kurs wie mit 10.000 €. Nur billiger.
– Verstehen, was du kaufst: Jeder Kauf, den du erklären kannst, hält Panik aus.

Keine Kursprognose, keine Gewinnzusage. Meine Erfahrung nach 70.000 $ Lehrgeld.

Für alle, die mit Bitcoin anfangen wollen und seit Monaten auf den richtigen Moment warten.

Die 3 Fehlgriffe, an denen Krypto-Anfänger ihr Geld verlieren, zeige ich dir im kostenlosen Training. Link in meiner Bio.''')

# ---------- Beitrag 19: Aufzaehlung (4 echte Gebuehren, eine falsche) ----------
POSTS['beitrag-19'] = dict(
    date='2026-10-14', fmt='Aufzählung', topic='4 Gebühren sind echt, die 5. ist immer Betrug (Netzwerkgebühr vor der Auszahlung)',
    slides=[
        s_hook('AUFZÄHLUNG', 'Eine „Netzwerkgebühr“ hat mich meine Auszahlung gekostet. 4 Gebühren sind echt, %s' % A('die 5. ist immer Betrug.'),
               sub='So unterscheidest du sie in 10 Sekunden.', cue='Zuerst die Nachricht, die mich erwischt hat &#8594;', size=''),
        s_proof('MEIN FALL', 'Über Instagram, kurz vor der „Auszahlung“.',
                quote='„Ihre Auszahlung ist freigegeben. Es fehlt nur die Netzwerkgebühr.“', quote_from='Nachgestellt, so kam es bei mir',
                ps=[D('Ich hab gezahlt. Die Auszahlung kam nie.')], cue='Echte Gebühren sehen anders aus &#8594;'),
        s_point('ECHT: 1 UND 2', 'Handelsgebühr und Spread.',
                ['Die Börse nimmt bei jedem Kauf einen kleinen Anteil. Er wird vom Betrag abgezogen.', D('Der Spread ist der Abstand zwischen Kauf- und Verkaufskurs. Auch der wird nie vorab verlangt.')],
                size='m', cue='Jetzt die zwei, die Betrüger nachbauen &#8594;'),
        s_point('ECHT: 3 UND 4', 'Netzwerkgebühr beim Versand. Auszahlungsgebühr.',
                ['Beide gibt es wirklich. Beide werden vom Betrag abgezogen, den du schickst.', D('Du überweist sie nie an eine Person. Genau das nutzt die Masche aus.')],
                size='m', cue='Und genau diesen Fehlgriff machen fast alle &#8594;'),
        s_point('BETRUG: 5', 'Eine Gebühr, %s' % A('bevor du dein Geld bekommst.'),
                ['Vorkasse auf die eigene Auszahlung gibt es bei keiner echten Börse.', D('Wer sie verlangt, hat nie vor zu zahlen. Egal, wie das Wort heißt.')],
                size='m', cue='Dein 10-Sekunden-Test &#8594;'),
        s_memo('ZUM SPEICHERN', 'Der Gebühren-Test, %s' % A('bevor du überweist.'), 'Dein Merkzettel', [
            'Echte Gebühr: wird vom Betrag abgezogen.',
            'Falsche Gebühr: du sollst sie vorab überweisen.',
            'Eine Gebühr, die zweimal fällig wird, ist keine Gebühr.',
            'Steht „Netzwerkgebühr“ im Chat statt in der App: Betrug.',
        ], 'Speichere dir das, bevor die nächste „Auszahlung“ auf dich wartet.'),
    ],
    alts=['Aufzählung: Eine Netzwerkgebühr hat mich meine Auszahlung gekostet. 4 Gebühren sind echt, die 5. ist immer Betrug',
          'Mein Fall, nachgestellt: Ihre Auszahlung ist freigegeben, es fehlt nur die Netzwerkgebühr. Ich hab gezahlt, die Auszahlung kam nie',
          'Echt 1 und 2: Handelsgebühr und Spread, beide werden vom Betrag abgezogen, nie vorab verlangt',
          'Echt 3 und 4: Netzwerkgebühr beim Versand und Auszahlungsgebühr, beide werden vom Betrag abgezogen, nie an eine Person überwiesen',
          'Betrug 5: Eine Gebühr, bevor du dein Geld bekommst. Vorkasse auf die eigene Auszahlung gibt es bei keiner echten Börse',
          'Merkzettel, der Gebühren-Test: echte Gebühr wird abgezogen, falsche Gebühr sollst du vorab überweisen, eine Gebühr, die zweimal fällig wird, ist keine Gebühr. Speichere dir das'],
    caption='''Vier Gebühren sind bei Krypto normal. Die fünfte hat mich meine Auszahlung gekostet.

Die Nachricht kam damals über Instagram: „Ihre Auszahlung ist freigegeben. Es fehlt nur die Netzwerkgebühr.“ Ich hab gezahlt. Die Auszahlung kam nie. Das Wort war echt, die Gebühr war erfunden.

Die vier echten Gebühren, die jeder Krypto-Anfänger kennt:
1. Handelsgebühr: Die Börse nimmt bei jedem Kauf einen kleinen Anteil, abgezogen vom Betrag.
2. Spread: der Abstand zwischen Kauf- und Verkaufskurs.
3. Netzwerkgebühr beim Versand: wird vom Betrag abgezogen, den du schickst.
4. Auszahlungsgebühr: zieht die Börse ab, bevor das Geld bei dir landet.

Die fünfte, immer Betrug:
5. Eine Gebühr, die du vorab überweisen sollst, damit du dein Geld bekommst. Vorkasse auf die eigene Auszahlung gibt es bei keiner echten Börse.

Der Test in 10 Sekunden: Wird die Gebühr abgezogen, ist sie echt. Sollst du sie vorab an jemanden überweisen, ist es Betrug. Egal, wie das Wort heißt.

Welche Gebühr wurde dir schon mal vorab abverlangt? Schreib es in die Kommentare.

Für alle, die mit Krypto und Bitcoin anfangen und die erste Auszahlung vor sich haben.

Speichere dir das, bevor die nächste „Auszahlung“ auf dich wartet.''')

# ---------- Beitrag 20: Statement-Karussell (Geldentwertung: Sparkonto verliert ohne Kurssturz) ----------
Q_DESTATIS = 'Quelle: Statistisches Bundesamt, Verbraucherpreisindex 2020 = 100, Jahresdurchschnitt 2025'
Q_IWF = 'Quelle: IWF, World Economic Outlook, Oktober 2026'
POSTS['beitrag-20'] = dict(
    date='2026-10-17', fmt='Statement-Karussell', topic='Geldentwertung: 100 € von 2020 kaufen heute für 82 €, das Sparkonto verliert ohne Kurssturz (Blick aus Venezuela)',
    slides=[
        s_hook('STATEMENT', '100 € von 2020 kaufen heute Waren für 82 €. %s' % A('Ohne einen einzigen Kurssturz.'),
               sub='Das Sparkonto ist die einzige Anlage, bei der der Verlust feststeht. Meine Sicht aus Venezuela.',
               cue='Was ich hier jeden Tag sehe &#8594;', size=''),
        s_proof('WO ICH LEBE', 'Ich lebe in Venezuela.',
                big='468 %', big_sub='Inflation rechnet der IWF hier für 2026. Die höchste in Lateinamerika.',
                src=Q_IWF, cue='Was das mit Erspartem macht &#8594;'),
        s_point('WAS ICH HIER SEHE', 'Die Zahl auf dem Konto bleibt. Was sie kauft, geht.',
                ['Keiner hat beschlossen, dass Erspartes weniger wert wird. Es kam Preis für Preis.',
                 D('Krypto ist hier Alltag. Aus Not, aus keinem Hype.')],
                cue='Deutschland in Zeitlupe &#8594;'),
        s_point('DEUTSCHLAND IN ZEITLUPE', 'Rund 22 % teurer seit 2020.',
                ['Der Verbraucherpreisindex stieg von 100 im Jahr 2020 auf rund 122 im Jahr 2025.',
                 D('Für 100 € von damals bekommst du heute Waren für rund 82 €. Ohne Kurssturz, ohne Betrug, ohne Schlagzeile.')],
                src=Q_DESTATIS, cue='Heißt das: alles in Krypto? &#8594;'),
        s_point('HEISST DAS: ALLES IN KRYPTO?', 'Nein. Es heißt: %s' % A('Stillstand ist auch eine Entscheidung.'),
                ['Krypto schwankt, jeden Tag. Wer das aushält, braucht einen Plan, Verständnis und kleine Beträge.',
                 D('Das Sparkonto schwankt nie. Es verliert nur leise. Welche Seite du wählst, entscheidest du.')],
                size='m', cue='Dein Merkzettel &#8594;'),
        s_memo('ZUM SPEICHERN', 'Vier Sätze %s' % A('über Erspartes.'), 'Dein Merkzettel', [
            'Null Schwankung heißt null Risiko? Nein. Es heißt Verlust ohne Kurve.',
            'Rund 22 % teurer seit 2020: 100 € von damals kaufen heute für 82 €.',
            'Niemand beschließt Geldentwertung. Sie kommt Preis für Preis.',
            'Krypto schwankt. Wer einsteigt, braucht Plan, Verständnis und kleine Beträge.',
        ], 'Schick das jemandem, der sein Erspartes seit Jahren auf dem Sparkonto parkt.'),
    ],
    alts=['Statement: 100 Euro von 2020 kaufen heute Waren für 82 Euro, ohne einen einzigen Kurssturz. Das Sparkonto ist die einzige Anlage, bei der der Verlust feststeht. Meine Sicht aus Venezuela',
          'Wo ich lebe: Ich lebe in Venezuela. 468 Prozent Inflation rechnet der IWF hier für 2026, die höchste in Lateinamerika. Quelle: IWF, World Economic Outlook, Oktober 2026',
          'Was ich hier sehe: Die Zahl auf dem Konto bleibt, was sie kauft, geht. Keiner hat beschlossen, dass Erspartes weniger wert wird, es kam Preis für Preis. Krypto ist hier Alltag, aus Not',
          'Deutschland in Zeitlupe: Rund 22 Prozent teurer seit 2020. Der Verbraucherpreisindex stieg von 100 im Jahr 2020 auf rund 122 im Jahr 2025. Für 100 Euro von damals bekommst du heute Waren für rund 82 Euro. Quelle: Statistisches Bundesamt',
          'Heißt das, alles in Krypto? Nein. Es heißt: Stillstand ist auch eine Entscheidung. Krypto schwankt, wer das aushält, braucht Plan, Verständnis und kleine Beträge. Das Sparkonto schwankt nie, es verliert nur leise',
          'Merkzettel, vier Sätze über Erspartes: Null Schwankung heißt Verlust ohne Kurve; rund 22 Prozent teurer seit 2020; niemand beschließt Geldentwertung, sie kommt Preis für Preis; Krypto schwankt, wer einsteigt, braucht Plan und kleine Beträge. Schick das jemandem, der sein Erspartes seit Jahren auf dem Sparkonto parkt'],
    caption='''Ich wohne in dem Land mit der höchsten Inflation Lateinamerikas. Dein Sparkonto macht dasselbe, nur leiser.

Der IWF rechnet für Venezuela 2026 mit rund 468 % Inflation (Quelle: IWF, World Economic Outlook, Oktober 2026). Ich lebe hier. Was ich jeden Tag sehe: Die Zahl auf dem Konto bleibt gleich. Was sie kauft, wird weniger. Keiner hat das beschlossen. Es kam Preis für Preis. Krypto ist hier Alltag, aus Not, aus keinem Hype.

Deutschland läuft dieselbe Strecke, nur in Zeitlupe:
– Der Verbraucherpreisindex stieg von 100 im Jahr 2020 auf rund 122 im Jahr 2025 (Quelle: Statistisches Bundesamt, Jahresdurchschnitt 2025).
– Für 100 € von 2020 bekommst du heute Waren für rund 82 €.
– Ohne Kurssturz, ohne Betrug, ohne Schlagzeile.

Heißt das, alles in Krypto? Nein. Krypto schwankt, jeden Tag. Wer das aushält, braucht einen Plan, Verständnis für das, was er kauft, und kleine Beträge. Das Sparkonto schwankt nie. Es verliert nur leise. Welche Seite du wählst, entscheidest du. Keine Kursprognose, keine Gewinnzusage, nur das, was ich hier sehe.

Für alle, die als Anfänger über Bitcoin und Krypto nachdenken und sich um ihr Erspartes sorgen.

Wie viele Jahre liegt dein Erspartes schon auf dem Sparkonto? Schreib die Zahl in die Kommentare.

Schick das jemandem, der sein Erspartes seit Jahren auf dem Sparkonto parkt.''')

# ---------- Beitrag 21: Gegenueberstellung (Vorurteil vs. Wahrheit: Bezahlen mit Bitcoin im Alltag) ----------
POSTS['beitrag-21'] = dict(
    date='2026-10-18', fmt='Gegenüberstellung', topic='Vorurteil vs. Wahrheit: „Bitcoin kannst du nirgends ausgeben“ (BTC Map, Krypto-Karte, Alltag in Venezuela)',
    slides=[
        s_vs('VORURTEIL VS. WAHRHEIT', '„Bitcoin kannst du nirgends ausgeben.“ %s' % A('Über 26.000 Läden sagen Nein.'),
             'VORURTEIL', ['Nur zum Spekulieren da', 'Kein Laden nimmt ihn an', 'Bezahlen braucht Technik-Wissen', 'Spielgeld für Nerds'],
             'WAHRHEIT', ['Über 26.000 Händler nehmen ihn an', 'BTC Map zeigt sie dir in deiner Nähe', 'Krypto-Karte zahlt überall mit Kartenzahlung', 'In Venezuela, wo ich lebe, ist Krypto Alltag'],
             'Schick das jemandem, der sagt, mit Bitcoin kann man nirgends bezahlen.', src='Quelle: BTC Map, Stand August 2026'),
    ],
    alts=['Gegenüberstellung Vorurteil und Wahrheit: Bitcoin kannst du nirgends ausgeben, über 26.000 Läden sagen Nein. Vorurteil: nur zum Spekulieren da, kein Laden nimmt ihn an, Bezahlen braucht Technik-Wissen, Spielgeld für Nerds. Wahrheit: Über 26.000 Händler nehmen ihn an, BTC Map zeigt sie dir in deiner Nähe, Krypto-Karte zahlt überall mit Kartenzahlung, in Venezuela, wo ich lebe, ist Krypto Alltag. Quelle: BTC Map, Stand August 2026. Schick das jemandem, der sagt, mit Bitcoin kann man nirgends bezahlen'],
    caption='''Ich wohne in einem Land, in dem Krypto Alltag ist. In Deutschland höre ich: Damit kann man nirgends bezahlen.

Das Vorurteil:
– Bitcoin ist nur zum Spekulieren da.
– Kein Laden nimmt ihn an.
– Zum Bezahlen brauchst du Technik-Wissen.
– Krypto ist Spielgeld für Nerds.

Die Wahrheit:
– Über 26.000 Händler weltweit nehmen Bitcoin an, Tendenz steigend (Quelle: BTC Map, Stand August 2026).
– BTC Map ist eine kostenlose Karte. Sie zeigt dir jeden Laden in deiner Nähe, der Bitcoin nimmt: Café, Friseur, Werkstatt.
– Mit einer Krypto-Karte zahlst du überall, wo Kartenzahlung geht. Die Karte wechselt im Hintergrund in Euro, der Laden sieht nur eine Kartenzahlung.
– Wo ich lebe, in Venezuela, ist Krypto Alltag. Aus Not, aus keinem Hype.

Keine Coin-Empfehlung, keine Kursprognose. Nur die Antwort auf einen Satz, den jeder Krypto-Anfänger zu hören bekommt.

Hast du schon mal mit Bitcoin oder einer Krypto-Karte bezahlt? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, der sagt, mit Bitcoin kann man nirgends bezahlen.''')

# ---------- Beitrag 22: Nischenmythos (feste Rendite ist sicherer als Schwankung, Cloud-Mining) ----------
Q_ESMA = 'Quelle: ESMA, Faktenblatt zu Krypto-Betrug, Januar 2026'
POSTS['beitrag-22'] = dict(
    date='2026-10-19', fmt='Nischenmythos entlarven', topic='Mythos: Eine feste Rendite ist sicherer als Schwankung (Cloud-Mining, 4.000 bis 5.000 $, ESMA-Warnzeichen)',
    slides=[
        s_hook('MYTHOS', '„Eine feste Rendite ist sicherer als %s“' % A('Schwankung.'),
               sub='Dieser Glaube hat mich 4.000 bis 5.000 $ gekostet. Woran du ihn in 5 Sekunden erkennst.',
               cue='Zuerst das Angebot, auf das ich reingefallen bin &#8594;', size=''),
        s_proof('MEIN FALL', 'Cloud-Mining mit festem Ertrag, jeden Monat.',
                big='4.000 $', big_sub='und mehr: 4.000 bis 5.000 $ hab ich eingezahlt. Wiedergesehen hab ich das Geld nie.',
                cue='Warum die Zahl nie stimmen konnte &#8594;'),
        s_point('DIE WAHRHEIT', 'Aus schwankenden Kursen gibt es keinen festen Ertrag.',
                ['Mining bringt Bitcoin. Was der wert ist, entscheidet der Kurs, jeden Tag neu.',
                 D('Eine feste Zahl kann dir nur versprechen, wer sie aus dem Geld der nächsten Einzahler nimmt. Oder aus gar keinem.')],
                cue='Die Aufsicht sagt dasselbe &#8594;'),
        s_point('WAS DIE AUFSICHT SAGT', '„Garantiert schnelle und hohe Rendite“ steht auf der Warnliste.',
                ['Die EU-Wertpapieraufsicht ESMA nennt das als Warnzeichen für Krypto-Betrug. Dazu: unaufgefordertes Angebot, Zeitdruck, Zahlung nur in Krypto.',
                 D('Bei meinem Angebot war die feste Rendite das Verkaufsargument.')],
                src=Q_ESMA, size='m', cue='Dein Test in 5 Sekunden &#8594;'),
        s_point('DER 5-SEKUNDEN-TEST', 'Steht eine Zahl pro Monat im Angebot, %s' % A('ist es keins.'),
                ['Echtes Mining und echte Börsen nennen dir Gebühren. Erträge nennt dir keiner im Voraus.',
                 D('Frag nach der Quelle des Ertrags. Kommt ein Prozentsatz statt einer Erklärung, bleibt dein Geld, wo es ist.')],
                size='m', cue='Dein Merkzettel &#8594;'),
        s_memo('ZUM SPEICHERN', 'Feste Rendite: %s' % A('die 4 Warnzeichen.'), 'Dein Merkzettel', [
            'Eine feste Zahl pro Monat aus schwankenden Kursen gibt es nie.',
            '„Garantiert“ steht bei der ESMA auf der Warnliste.',
            'Der Ertrag kommt aus dem Geld der Nächsten oder aus keinem.',
            'Frag nach der Quelle des Ertrags. Prozent statt Erklärung: raus.',
        ], 'Speichere dir das, bevor dir das nächste Angebot eine feste Rendite verspricht.'),
    ],
    alts=['Mythos: Eine feste Rendite ist sicherer als Schwankung. Dieser Glaube hat mich 4.000 bis 5.000 Dollar gekostet. Woran du ihn in 5 Sekunden erkennst',
          'Mein Fall: Cloud-Mining mit festem Ertrag jeden Monat. 4.000 bis 5.000 Dollar eingezahlt, wiedergesehen hab ich das Geld nie',
          'Die Wahrheit: Aus schwankenden Kursen gibt es keinen festen Ertrag. Mining bringt Bitcoin, was der wert ist, entscheidet der Kurs jeden Tag neu. Eine feste Zahl kann nur versprechen, wer sie aus dem Geld der nächsten Einzahler nimmt',
          'Was die Aufsicht sagt: Garantiert schnelle und hohe Rendite steht auf der Warnliste. Die ESMA nennt das als Warnzeichen für Krypto-Betrug, dazu unaufgefordertes Angebot, Zeitdruck, Zahlung nur in Krypto. Quelle: ESMA, Faktenblatt zu Krypto-Betrug, Januar 2026',
          'Der 5-Sekunden-Test: Steht eine Zahl pro Monat im Angebot, ist es keins. Echte Börsen nennen Gebühren, Erträge nennt keiner im Voraus. Frag nach der Quelle des Ertrags',
          'Merkzettel, feste Rendite, die vier Warnzeichen: eine feste Zahl pro Monat aus schwankenden Kursen gibt es nie; garantiert steht bei der ESMA auf der Warnliste; der Ertrag kommt aus dem Geld der Nächsten oder aus keinem; frag nach der Quelle des Ertrags. Speichere dir das, bevor dir das nächste Angebot eine feste Rendite verspricht'],
    caption='''Die sicherste Zahl in meinem Mining-Vertrag war die gefährlichste. Sie hat mich 4.000 bis 5.000 $ gekostet.

Der Mythos: „Eine feste Rendite ist sicherer als Schwankung.“ Genau das wollte ich damals als Krypto-Anfänger hören. Ein Cloud-Mining-Anbieter versprach einen festen Ertrag jeden Monat. Ich hab 4.000 bis 5.000 $ eingezahlt. Wiedergesehen hab ich das Geld nie.

Die Wahrheit:
– Mining bringt Bitcoin. Was der wert ist, entscheidet der Kurs, jeden Tag neu. Aus schwankenden Kursen gibt es keinen festen Ertrag.
– Eine feste Zahl kann dir nur versprechen, wer sie aus dem Geld der nächsten Einzahler nimmt. Oder aus gar keinem.
– Die EU-Wertpapieraufsicht ESMA führt „garantiert schnelle und hohe Rendite“ als Warnzeichen für Krypto-Betrug, dazu unaufgeforderte Angebote, Zeitdruck und Zahlung nur in Krypto (Quelle: ESMA, Faktenblatt zu Krypto-Betrug, Januar 2026).

Der 5-Sekunden-Test: Steht eine Zahl pro Monat im Angebot, ist es keins. Echtes Mining und echte Börsen nennen dir Gebühren. Erträge nennt dir keiner im Voraus. Frag nach der Quelle des Ertrags. Kommt ein Prozentsatz statt einer Erklärung, bleibt dein Geld, wo es ist.

Keine Kursprognose, keine Anbieter-Empfehlung. Nur mein Lehrgeld und die Warnliste der Aufsicht.

Welche feste Rendite wurde dir schon mal versprochen? Schreib die Zahl in Prozent in die Kommentare.

Speichere dir das, bevor dir das nächste Angebot eine feste Rendite verspricht.''')

# ---------- Beitrag 23: Erfolgsgeschichte (Bestaetigung von Fremden gesucht, heute ein System) ----------
POSTS['beitrag-23'] = dict(
    date='2026-10-20', fmt='Erfolgsgeschichte', topic='Damals Bestätigung von Fremden gesucht, heute über 250 Kunden (selbst verstehen, einfaches System)',
    slides=[
        s_hook('ERFOLGSGESCHICHTE', 'Früher hab ich Fremde gefragt, ob mein Kauf richtig ist. Heute fragen mich %s' % A('über 250 Kunden.'),
               sub='Was sich dazwischen geändert hat. Eine Episode aus meiner Geschichte.', cue='Zuerst die Zahl, um die es geht &#8594;', size=''),
        s_proof('HEUTE', 'Meine Zahl, kein Versprechen für dich.',
                big='5-stellig', big_sub='Krypto-Gewinn, jedes Jahr. Dazu über 250 Kunden.',
                cue='Und so sah es davor aus &#8594;'),
        s_point('DAMALS', 'Ich hab Bestätigung gesucht. %s' % A('Lange.'),
                ['Ich wollte, dass mir jemand anderes sagt: So ist es richtig.', D('Jedes Ja von anderen fühlte sich sicher an. Verstanden hatte ich dadurch null.')],
                cue='Der Moment, an dem sich das drehte &#8594;'),
        s_point('DER WENDEPUNKT', 'Ich hab angefangen, selbst zu verstehen, was ich kaufe.',
                ['Schritt für Schritt. Eine Frage nach der anderen, bis ich sie selbst beantworten konnte.', D('Kein weiteres Ja von Fremden. Nur meine eigene Antwort.')],
                size='m', cue='Was daraus geworden ist &#8594;'),
        s_point('HEUTE', 'Ein einfaches System. %s' % A('Langfristig.'),
                ['Ich kaufe nach Plan, statt auf eine Meinung zu warten.', D('Jeder Schritt darin ist einer, den ich selbst erklären kann.')],
                cue='Was das für dich heißt &#8594;'),
        s_point('FÜR DICH', 'Ich bin kein Genie.',
                ['Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.', D('Dafür brauchst du kein Ja von anderen. Du brauchst Verständnis für das, was du kaufst.')],
                cue='Dein Merkzettel für den nächsten Kauf &#8594;'),
        s_memo('ZUM SPEICHERN', 'Bevor du wieder %s' % A('nach einem Ja fragst.'), 'Dein Merkzettel', [
            'Ein Ja von Fremden ersetzt kein eigenes Verstehen.',
            'Kannst du den Kauf in zwei Sätzen erklären? Erst dann kaufen.',
            'Eine Meinung ist kein Plan.',
            'Du entscheidest. Auch dann, wenn du andere fragst.',
        ], 'Speichere dir das für den Moment, in dem du wieder fragen willst.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['Erfolgsgeschichte: Früher hab ich Fremde gefragt, ob mein Kauf richtig ist. Heute fragen mich über 250 Kunden',
          'Heute: jedes Jahr ein fünfstelliger Krypto-Gewinn, dazu über 250 Kunden. Meine Zahl, kein Versprechen für dich',
          'Damals: Ich hab lange Bestätigung gesucht. Jedes Ja von anderen fühlte sich sicher an, verstanden hatte ich dadurch null',
          'Der Wendepunkt: Ich hab angefangen, selbst zu verstehen, was ich kaufe. Schritt für Schritt',
          'Heute: ein einfaches, langfristiges System. Ich kaufe nach Plan, statt auf eine Meinung zu warten',
          'Für dich: Ich bin kein Genie. Wenn ich das nach 70.000 Dollar Verlust geschafft habe, schaffst du den sicheren Einstieg auch',
          'Merkzettel, bevor du wieder nach einem Ja fragst: Ein Ja von Fremden ersetzt kein eigenes Verstehen; erst kaufen, wenn du es in zwei Sätzen erklären kannst; eine Meinung ist kein Plan; du entscheidest. Speichere dir das',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Lange hab ich andere gefragt, ob mein Kauf passt. Heute hab ich über 250 Kunden.

Am Anfang wollte ich vor jedem Schritt ein Ja hören. Von Fremden, von anderen, die angeblich mehr wussten. Jedes Ja fühlte sich sicher an. Verstanden hatte ich dadurch null.

Der Wendepunkt:
– Ich hab angefangen, selbst zu verstehen, was ich kaufe. Schritt für Schritt.
– Daraus wurde ein einfaches, langfristiges System.
– Heute mache ich laut meiner eigenen Rechnung jedes Jahr einen fünfstelligen Krypto-Gewinn. Meine Zahl, kein Versprechen für dich.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch. Dafür brauchst du kein Ja von anderen. Du brauchst Verständnis für das, was du kaufst.

Für alle Krypto-Anfänger, die vor dem ersten Bitcoin-Kauf erst ein Ja von anderen hören wollen.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 24: Visueller Post (Raster: 3 Orte fuer deine Bitcoin, wer den Schluessel haelt) ----------
Q_BAFIN = 'Quelle: BaFin, Verbraucherinformation zu Kryptowerten (Einlagensicherung, Private Key)'
POSTS['beitrag-24'] = dict(
    date='2026-10-21', fmt='Visueller Post', topic='Raster: 3 Orte für deine Bitcoin, wer den Schlüssel hält und wo die Falle liegt (Börse, Wallet-App, Hardware-Wallet; gefälschte App 70.000 $)',
    slides=[
        s_raster('WO DEINE BITCOIN LIEGEN', '3 Orte für deine Bitcoin. %s' % A('3 Arten, sie zu verlieren.'), [
            ('1 &nbsp;Börse', [('Schlüssel', 'hat die Börse'), ('Falle', 'Hack: keine Einlagensicherung wie beim Sparkonto')]),
            ('2 &nbsp;Wallet-App auf dem Handy', [('Schlüssel', 'hast du, auf dem Handy'), ('Falle', 'gefälschte App, die echt aussieht. Meine 70.000 $')]),
            ('3 &nbsp;Hardware-Wallet', [('Schlüssel', 'hast du, auf einem eigenen Gerät'), ('Falle', 'Wörter herausgegeben, oder Gerät und Wörter weg')]),
        ], 'Speichere dir das für den Tag, an dem du entscheidest, wo deine Bitcoin liegen.',
            src=Q_BAFIN, hi=1),
    ],
    alts=['Raster, 3 Orte für deine Bitcoin, 3 Arten, sie zu verlieren. 1 Börse: den Schlüssel hat die Börse, Falle: Hack, keine Einlagensicherung wie beim Sparkonto. 2 Wallet-App auf dem Handy: den Schlüssel hast du, Falle: gefälschte App, die echt aussieht, so verlor ich 70.000 Dollar. 3 Hardware-Wallet: den Schlüssel hast du auf einem eigenen Gerät, Falle: Wörter herausgegeben, oder Gerät und Wörter weg. Quelle: BaFin. Speichere dir das für den Tag, an dem du entscheidest, wo deine Bitcoin liegen'],
    caption='''Jeder Ort für deine Bitcoin hat seine eigene Falle. Meine war eine App, die echt aussah.

Wo Krypto liegen kann und wer den Schlüssel hält:

1. Börse: Den Schlüssel hat die Börse. Wird sie gehackt, gibt es keine Einlagensicherung wie beim Sparkonto (Quelle: BaFin).

2. Wallet-App auf dem Handy: Den Schlüssel hast du. Die Falle ist eine gefälschte App, die aussieht wie das Original. Genau so hab ich 70.000 $ verloren.

3. Hardware-Wallet: Den Schlüssel hast du, auf einem eigenen Gerät. Gibst du deine Wörter heraus, ist das Guthaben weg. Sind Gerät und Wörter weg, stellt es keiner wieder her (Quelle: BaFin).

Kein Ort ist ohne Risiko. Wer weiß, welches Risiko er trägt, wird seltener überrascht.

Keine Anbieter-Empfehlung, keine Kursprognose. Nur die drei Orte und meine teuerste Erfahrung als Krypto-Anfänger.

Wo liegen deine Bitcoin gerade? Schreib 1, 2 oder 3 in die Kommentare.

Speichere dir das für den Tag, an dem du entscheidest, wo deine Bitcoin liegen.''')

# ---------- Beitrag 25: Frage an die Zielgruppe (Memecoin-Verlust, Chainalysis-Zahlen) ----------
POSTS['beitrag-25'] = dict(
    date='2026-10-22', fmt='Frage an die Zielgruppe', topic='Hand aufs Herz: Geld mit einem Memecoin verloren? (764.000 Wallets im Minus laut Chainalysis, eigener Memecoin-Verlust)',
    slides=[
        s_question('FRAGE AN DICH', 'Hand aufs Herz', 'Hast du schon mal Geld mit einem %s verloren?' % A('Memecoin'), 'Ich fange an: Ja.',
                   'Schreib Ja oder Nein in die Kommentare.',
                   pre='764.000 Wallets im Minus. 58 mit je über 10 Mio. $ Gewinn. Ein einziger Memecoin.',
                   src='Quelle: Chainalysis via CNBC, 06.05.2025'),
    ],
    alts=['Hand aufs Herz: 764.000 Wallets im Minus, 58 mit je über 10 Millionen Dollar Gewinn, ein einziger Memecoin. Hast du schon mal Geld mit einem Memecoin verloren? Ich fange an: Ja. Schreib Ja oder Nein in die Kommentare. Quelle: Chainalysis via CNBC, 06.05.2025'],
    caption='''58 Wallets haben mit einem Memecoin Millionen gemacht. Rund 764.000 haben Geld verloren.

Die Zahlen stammen von Chainalysis zu einem der bekanntesten Memecoins 2025:
– Rund 2 Millionen Wallets haben gekauft.
– 58 davon machten je über 10 Mio. $ Gewinn, zusammen rund 1,1 Mrd. $.
– Rund 764.000 lagen im Minus, die meisten mit kleinen Beträgen.
(Quelle: Chainalysis via CNBC, 06.05.2025)

Ich fange an: Ja. Ich hab selbst Geld mit einem Memecoin verloren.

Jetzt du:
– Hast du schon mal einen Memecoin gekauft?
– Lag er am Ende im Plus oder im Minus?

Keine Coin-Empfehlung, keine Kursprognose. Ich will wissen, wie es Krypto-Anfängern hier mit Memecoins geht.

Schreib Ja oder Nein in die Kommentare.''')

# ---------- Beitrag 26: Schritt-fuer-Schritt (rote Tage: Plan statt Panik) ----------
Q_KURS = 'Quelle: Schwäbische Zeitung, Kursverlauf Oktober 2025 bis Februar 2026'
POSTS['beitrag-26'] = dict(
    date='2026-10-23', fmt='Schritt-für-Schritt-Anleitung', topic='Rote Tage: Ende 2024 alle Bitcoin in Panik verkauft, heute 3 Schritte, bevor der Kurs fällt (Schwankungen aushalten, Plan statt Puls)',
    slides=[
        s_hook('SCHRITT FÜR SCHRITT', 'Ende 2024 hab ich %s meiner Bitcoin in Panik verkauft. Heute gehen rote Tage nach 3 Schritten.' % A('100 %'),
               sub='Mein Vorgehen, wenn der Kurs fällt. Grob, die Tiefe im Training.', cue='Zuerst, wie es damals lief &#8594;', size=''),
        s_proof('MEIN LEHRGELD', 'Der Kurs fiel. Ich hatte keinen Plan, nur Puls.',
                big='100 %', big_sub='meiner Bitcoin verkauft, Ende 2024. In Panik, an einem einzigen Tag der Angst.',
                cue='Schritt 1 hätte das verhindert &#8594;'),
        s_point('SCHRITT 1 VON 3', 'Verstehen, %s' % A('bevor ich kaufe.'),
                ['Ich kaufe nur, was ich in zwei Sätzen erklären kann.', D('Wer weiß, was er hält, verkauft seltener aus Angst.')],
                cue='Schritt 2 passiert Wochen vor dem roten Tag &#8594;'),
        s_point('SCHRITT 2 VON 3', 'Der Plan steht, %s' % A('bevor der Kurs fällt.'),
                ['Fester Tag, feste Summe. Festgelegt an einem ruhigen Tag.', D('Am roten Tag gibt es keine neue Entscheidung. Der Plan hat sie schon getroffen.')],
                cue='Schritt 3 nimmt dem Absturz den Schreck &#8594;'),
        s_point('SCHRITT 3 VON 3', 'Kursrutsche %s statt fürchten.' % A('einplanen'),
                ['Anfang Oktober 2025 zeitweise über 126.000 $. Anfang Februar 2026 unter 63.000 $.', D('Halbiert in vier Monaten. Wer so etwas vorher einplant, erschrickt seltener.')],
                src=Q_KURS + '. Rückblick, keine Kursprognose.', cue='Dein Merkzettel für den nächsten roten Tag &#8594;'),
        s_memo('ZUM SPEICHERN', 'Rote Tage, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Nur kaufen, was du in zwei Sätzen erklären kannst.',
            'Den Plan an einem ruhigen Tag festlegen.',
            'Kursrutsche vorher einplanen statt fürchten.',
            'Panik verkauft zum schlechtesten Zeitpunkt.',
        ], 'Speichere dir das für den nächsten roten Tag.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['Schritt für Schritt: Ende 2024 hab ich 100 Prozent meiner Bitcoin in Panik verkauft. Heute gehen rote Tage nach 3 Schritten',
          'Mein Lehrgeld: 100 Prozent meiner Bitcoin verkauft, Ende 2024, in Panik. Der Kurs fiel, ich hatte keinen Plan, nur Puls',
          'Schritt 1 von 3: Verstehen, bevor ich kaufe. Ich kaufe nur, was ich in zwei Sätzen erklären kann',
          'Schritt 2 von 3: Der Plan steht, bevor der Kurs fällt. Fester Tag, feste Summe, festgelegt an einem ruhigen Tag',
          'Schritt 3 von 3: Kursrutsche einplanen statt fürchten. Anfang Oktober 2025 zeitweise über 126.000 Dollar, Anfang Februar 2026 unter 63.000 Dollar. Quelle: Schwäbische Zeitung',
          'Merkzettel, rote Tage in 4 Zeilen: nur kaufen, was du erklären kannst; den Plan an einem ruhigen Tag festlegen; Kursrutsche einplanen; Panik verkauft zum schlechtesten Zeitpunkt. Speichere dir das für den nächsten roten Tag',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Mein teuerster Verkauf hatte keinen Grund. Nur Angst.

Ende 2024 hab ich alle meine Bitcoin verkauft. In Panik. Der Kurs fiel, und ich hatte keinen Plan, nur Puls.

Heute laufen rote Tage bei mir nach drei groben Schritten:
1. Verstehen, bevor ich kaufe: Ich kaufe nur, was ich in zwei Sätzen erklären kann. Wer weiß, was er hält, verkauft seltener aus Angst.
2. Der Plan steht, bevor der Kurs fällt: fester Tag, feste Summe, festgelegt an einem ruhigen Tag. Am roten Tag gibt es keine neue Entscheidung.
3. Kursrutsche einplanen statt fürchten: Anfang Oktober 2025 kostete ein Bitcoin zeitweise über 126.000 $, Anfang Februar 2026 unter 63.000 $ (Quelle: Schwäbische Zeitung). Halbiert in vier Monaten. Wer so etwas vorher einplant, erschrickt seltener.

Keine Kursprognose, keine Gewinnzusage. Nur mein Lehrgeld als Krypto-Anfänger und der Blick zurück.

Für alle, die Bitcoin halten und bei jedem roten Tag aufs Handy starren.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 27: FAQ (Wie viel Geld brauche ich fuer den Einstieg?) ----------
Q_SAT = 'Quelle: BTC-Echo Academy, Stichwort Satoshi'
POSTS['beitrag-27'] = dict(
    date='2026-10-24', fmt='FAQ beantworten', topic='FAQ: „Wie viel Geld brauche ich für den Einstieg?“ (100 Millionen Satoshi, 70.000 $ Verlust trotz großem Betrag)',
    slides=[
        s_hook('FAQ', '„Wie viel Geld brauche ich?“ Ein Bitcoin hat %s Die Antwort ist kleiner, als du denkst.' % A('100 Millionen Teile.'),
               sub='Was ich Anfängern darauf antworte.', cue='Zuerst die Zahl, die alles ändert &#8594;', size=''),
        s_proof('DER BELEG', 'Du musst nie einen ganzen Bitcoin kaufen.',
                big='100 Mio.', big_sub='Satoshi stecken in einem Bitcoin. Börsen verkaufen dir Bruchteile, schon für kleine Beträge.',
                src=Q_SAT, cue='Warum der Betrag am Anfang zweitrangig ist &#8594;'),
        s_point('MEIN FALL', '70.000 $ waren kein kleiner Betrag. %s' % A('Weg waren sie trotzdem.'),
                ['Ich hab eine gefälschte Wallet-App geladen, weil sie echt aussah.', D('Mehr Geld hat mich nie sicherer gemacht. Verstehen schon.')],
                size='m', cue='Was am Anfang wirklich zählt &#8594;'),
        s_point('MEINE ANTWORT', 'Fang mit einem Betrag an, %s' % A('dessen Verlust du aushältst.'),
                ['Damit siehst du denselben Kurs, dieselbe App, dieselben Schwankungen.', D('Nur billiger, falls du dich vertust.')],
                size='m', cue='Und so wächst er danach &#8594;'),
        s_point('DANACH', 'Fester Tag, feste Summe.',
                ['Ein Sparplan kauft eine Summe, kein Stück. Der Kurs entscheidet nie.', D('Keine Gewinnzusage, keine Kursprognose. Mein Weg nach 70.000 $ Lehrgeld.')],
                cue='Die Antwort in 4 Zeilen zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Wie viel Geld? %s' % A('Die Antwort in 4 Zeilen.'), 'Dein Merkzettel', [
            'Ein Bitcoin hat 100 Millionen Teile. Du kaufst Bruchteile.',
            'Mehr Geld macht dich nie sicherer. Verstehen schon.',
            'Starte mit einem Betrag, dessen Verlust du aushältst.',
            'Fester Tag, feste Summe. Der Kurs entscheidet nie.',
        ], 'Speichere dir das für deinen ersten Kauf.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['FAQ: Wie viel Geld brauche ich? Ein Bitcoin hat 100 Millionen Teile. Die Antwort ist kleiner, als du denkst',
          'Der Beleg: 100 Millionen Satoshi stecken in einem Bitcoin. Börsen verkaufen Bruchteile, schon für kleine Beträge. Quelle: BTC-Echo Academy',
          'Mein Fall: 70.000 Dollar waren kein kleiner Betrag, weg waren sie trotzdem. Eine gefälschte Wallet-App, die echt aussah',
          'Meine Antwort: Fang mit einem Betrag an, dessen Verlust du aushältst. Derselbe Kurs, dieselbe App, nur billiger',
          'Danach: fester Tag, feste Summe. Ein Sparplan kauft eine Summe, kein Stück. Keine Gewinnzusage, keine Kursprognose',
          'Merkzettel, wie viel Geld in 4 Zeilen: Bruchteile kaufen; mehr Geld macht dich nie sicherer; mit einem Betrag starten, dessen Verlust du aushältst; fester Tag, feste Summe. Speichere dir das für deinen ersten Kauf',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Die häufigste Frage von Krypto-Anfängern: Wie viel Geld brauche ich für den Einstieg? Meine Antwort beginnt mit 70.000 $, die trotzdem weg waren.

Zuerst die Zahl: Ein Bitcoin hat 100 Millionen Teile. Die kleinste Einheit heißt Satoshi (Quelle: BTC-Echo Academy). Du musst nie einen ganzen Bitcoin kaufen. Börsen verkaufen dir Bruchteile, schon für kleine Beträge.

Dann mein Fall: 70.000 $ waren kein kleiner Betrag. Ich hab eine gefälschte Wallet-App geladen, weil sie echt aussah. Das Geld war weg. Mehr Geld hat mich nie sicherer gemacht. Verstehen schon.

Was ich heute darauf antworte:
– Fang mit einem Betrag an, dessen Verlust du aushältst. Du siehst denselben Kurs, dieselbe App, dieselben Schwankungen. Nur billiger, falls du dich vertust.
– Danach: fester Tag, feste Summe. Ein Sparplan kauft eine Summe, kein Stück. Der Kurs entscheidet nie.

Keine Gewinnzusage, keine Kursprognose, keine Anbieter-Empfehlung. Mein Weg nach 70.000 $ Lehrgeld.

Für alle, die Bitcoin kaufen wollen und glauben, dafür fehle ihnen das Geld.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 28: Aufzaehlung (7 Saetze, die du sofort als Warnsignal erkennst) ----------
Q_ESAS = 'Quelle: ESMA, EBA, EIOPA, Faktenblatt zu Krypto-Betrug (Dezember 2025)'
NACH = 'Nachgestellt'
POSTS['beitrag-28'] = dict(
    date='2026-10-25', fmt='Aufzählung', topic='7 Sätze, die du sofort als Warnsignal erkennst (12 Wörter am Telefon, Warnzeichen der EU-Aufsicht, 5-Sekunden-Test)',
    slides=[
        s_hook('AUFZÄHLUNG', '„Nenn mir deine 12 Wörter.“ Ein Satz, und deine Wallet ist leer. %s' % A('Diese 7 Sätze erkennst du sofort.'),
               sub='Typische Sätze von Betrügern, dazu die Einordnung der EU-Aufsicht.', cue='Satz 1 hab ich selbst am Telefon gehört &#8594;', size=''),
        s_proof('SATZ 1', 'Am Telefon, in der Community eines Mining-Anbieters.',
                quote='„Nenn mir kurz deine 12 Wörter, dann synchronisiere ich deine Wallet.“', quote_from='Nachgestellt, so lief es bei mir',
                ps=[D('Ich hab ihm ausgedachte Wörter gegeben. Er ist ausgerastet.')], cue='Satz 2 und 3 kommen meist zuerst &#8594;'),
        s_chat('SATZ 2 UND 3', 'Der Einstieg.', [
            ('„Hey, ich hab dein Profil gesehen. Ich hätte da was für dich.“', 'Unaufgefordert', 'Ein Angebot, um das du nie gebeten hast.'),
            ('„Garantiert 3 % im Monat, ganz ohne Risiko.“', 'Garantierte Rendite', 'Bei Krypto garantiert dir keiner einen Ertrag.'),
        ], sender=NACH, cue='Satz 4 und 5 machen Druck &#8594;'),
        s_chat('SATZ 4 UND 5', 'Der Druck.', [
            ('„Das geht nur bis heute Abend, danach ist der Platz weg.“', 'Zeitdruck', 'Du sollst handeln, bevor du nachdenkst.'),
            ('„Am schnellsten zahlst du in Krypto oder mit einer Geschenkkarte.“', 'Zahlungsweg', 'Wege, die sich kaum zurückverfolgen lassen.'),
        ], sender=NACH, cue='Die letzten zwei führen in deine Wallet &#8594;'),
        s_chat('SATZ 6 UND 7', 'Der Zugriff.', [
            ('„Klick kurz auf den Link und bestätige deine Wallet.“', 'Link oder QR-Code', 'Ein Klick, und du landest auf einer nachgebauten Seite.'),
            ('„Lade dir diese App, dann kann ich dir helfen.“', 'App von Fremden', 'Hilfe, die eine App braucht, will Zugang.'),
        ], sender=NACH, src=Q_ESAS, cue='Dein 5-Sekunden-Test zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Der 5-Sekunden-Test, %s' % A('bevor du antwortest.'), 'Dein Merkzettel', [
            'Hat er zuerst geschrieben? Warnsignal.',
            'Garantiert, nur heute, deine 12 Wörter? Gespräch beenden.',
            'Klicken, scannen, App laden? Nein.',
            'Zahlung nur in Krypto oder per Geschenkkarte? Nein.',
        ], 'Schick das jemandem, der in Krypto-Gruppen unterwegs ist.'),
    ],
    alts=['Aufzählung: Nenn mir deine 12 Wörter. Ein Satz, und deine Wallet ist leer. Diese 7 Sätze erkennst du sofort',
          'Satz 1, nachgestellt, so lief es bei mir am Telefon: Nenn mir kurz deine 12 Wörter, dann synchronisiere ich deine Wallet. Ich hab ihm ausgedachte Wörter gegeben, er ist ausgerastet',
          'Satz 2 und 3, nachgestellt: Hey, ich hab dein Profil gesehen, ich hätte da was für dich, unaufgefordert. Garantiert 3 Prozent im Monat, ganz ohne Risiko, garantierte Rendite',
          'Satz 4 und 5, nachgestellt: Das geht nur bis heute Abend, Zeitdruck. Am schnellsten zahlst du in Krypto oder mit einer Geschenkkarte, Zahlungsweg',
          'Satz 6 und 7, nachgestellt: Klick kurz auf den Link und bestätige deine Wallet. Lade dir diese App, dann kann ich dir helfen. Quelle: ESMA, EBA, EIOPA, Faktenblatt zu Krypto-Betrug',
          'Merkzettel, der 5-Sekunden-Test, bevor du antwortest: Hat er zuerst geschrieben; garantiert, nur heute, 12 Wörter; klicken, scannen, App laden; Zahlung nur in Krypto oder Geschenkkarte. Schick das jemandem, der in Krypto-Gruppen unterwegs ist'],
    caption='''Ein Anrufer wollte meine 12 Wörter. Er bekam ausgedachte und ist ausgerastet.

Das war in der Community eines Mining-Anbieters. Am Telefon hieß es, er müsse meine Wallet „synchronisieren“. Dafür bräuchte er nur meine Seed-Phrase. Mit den echten Wörtern wäre meine Wallet leer gewesen.

Diese 7 Sätze erkennst du ab heute sofort als Warnsignal für Krypto-Betrug (nachgestellt):
1. „Nenn mir kurz deine 12 Wörter.“ Seed-Phrase: Die verlangt kein echter Support.
2. „Ich hab dein Profil gesehen, ich hätte da was für dich.“ Unaufgefordert.
3. „Garantiert 3 % im Monat.“ Garantierte Rendite.
4. „Das geht nur bis heute Abend.“ Zeitdruck.
5. „Zahl in Krypto oder mit einer Geschenkkarte.“ Ein Weg, der sich kaum zurückverfolgen lässt.
6. „Klick auf den Link und bestätige deine Wallet.“ Link oder QR-Code.
7. „Lade dir diese App, dann helfe ich dir.“ App von Fremden.

Genau diese Warnzeichen nennen die EU-Aufsichtsbehörden ESMA, EBA und EIOPA in ihrem Faktenblatt zu Krypto-Betrug (Dezember 2025).

Der 5-Sekunden-Test, bevor du antwortest:
– Hat er zuerst geschrieben? Warnsignal.
– Fallen Wörter wie garantiert, nur heute oder 12 Wörter? Gespräch beenden.
– Sollst du klicken, scannen oder eine App laden? Nein.
– Zahlung nur in Krypto oder per Geschenkkarte? Nein.

Welchen dieser 7 Sätze hast du schon gehört? Schreib die Zahl in die Kommentare.

Schick das jemandem, der in Krypto-Gruppen unterwegs ist.''')

# ---------- Beitrag 29: Statement-Karussell (Der Kurs ist dein kleinstes Risiko: gefaelschte Wallet-Apps) ----------
Q_KASP = 'Quelle: Kaspersky, Pressemitteilung vom 20.04.2026'
POSTS['beitrag-29'] = dict(
    date='2026-10-26', fmt='Statement-Karussell', topic='Der Kurs ist dein kleinstes Risiko: 70.000 $ durch eine gefälschte Wallet-App, 26 Fake-Wallets im App Store (Kaspersky), 3 Prüfungen vor dem Download',
    slides=[
        s_hook('STATEMENT', 'Der Kurs ist dein kleinstes Risiko. %s' % A('Mich hat ein Download 70.000 $ gekostet.'),
               sub='Alle starren auf den Chart. Mein teuerster Verlust kam von woanders.',
               cue='Wie das passiert ist &#8594;', size=''),
        s_proof('MEIN BELEG', 'Ich hab eine Wallet-App geladen, weil sie echt aussah.',
                big='70.000 $', big_sub='waren danach weg. Ohne Kurssturz, ohne Crash, ohne Warnung.',
                cue='Und genau das läuft gerade wieder &#8594;'),
        s_proof('KEIN EINZELFALL', 'Echt aussehen ist ihr Geschäft.',
                big='26', big_sub='gefälschte Wallet-Apps fand Kaspersky im App Store von Apple. Mit Namen und Logos bekannter Wallets.',
                src=Q_KASP, cue='Warum der Chart dich davon ablenkt &#8594;'),
        s_point('UND DER KURS?', 'Der Kurs schwankt. Das stimmt.',
                ['Das siehst du jeden Tag. Mit Plan und kleinen Beträgen hältst du das aus.',
                 D('Eine gefälschte App siehst du erst, wenn das Guthaben weg ist. Dann holt es dir keiner zurück.')],
                cue='Prüfung 1 vor jedem Download &#8594;'),
        s_point('PRÜFUNG 1', 'Der Link kommt vom Anbieter. %s' % A('Von sonst keinem.'),
                ['Ich lade eine Wallet-App nur über den Link auf der offiziellen Seite des Anbieters.',
                 D('Nie über Werbung, Suchtreffer oder einen Link aus einem Chat.')],
                cue='Prüfung 2 dauert 5 Sekunden &#8594;'),
        s_point('PRÜFUNG 2', 'Schau, wer die App gemacht hat.',
                ['Im Store steht unter dem Namen der Entwickler. Passt er zum Anbieter?',
                 D('Die Fälschungen bei Kaspersky tarnten sich als Spiel oder Taschenrechner. Öffnet so eine App eine Seite, die wie der App Store aussieht: sofort schließen.')],
                cue='Prüfung 3 rettet deine Wallet &#8594;'),
        s_point('PRÜFUNG 3', 'Fragt die App nach deinen 12 Wörtern? %s' % A('Stopp.'),
                ['Laut Kaspersky fragt die echte Ledger-App nie nach den Wörtern. Die gefälschte schon.',
                 D('Wer deine Wörter hat, hat deine Bitcoin.')],
                src=Q_KASP, cue='Dein Merkzettel zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Vor jedem Download, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Wallet-App nur über den Link auf der Seite des Anbieters.',
            'Entwickler im Store prüfen, bevor du lädst.',
            'Spiel oder Rechner öffnet einen Store? Schließen.',
            'Eine App fragt nach deinen 12 Wörtern? Stopp.',
        ], 'Speichere dir das, bevor du deine nächste Wallet-App lädst.'),
    ],
    alts=['Statement: Der Kurs ist dein kleinstes Risiko. Mich hat ein Download 70.000 Dollar gekostet. Alle starren auf den Chart, mein teuerster Verlust kam von woanders',
          'Mein Beleg: Ich hab eine Wallet-App geladen, weil sie echt aussah. 70.000 Dollar waren danach weg, ohne Kurssturz, ohne Crash, ohne Warnung',
          'Kein Einzelfall: 26 gefälschte Wallet-Apps fand Kaspersky im App Store von Apple, mit Namen und Logos bekannter Wallets. Quelle: Kaspersky, Pressemitteilung vom 20.04.2026',
          'Und der Kurs? Der Kurs schwankt, das stimmt. Mit Plan und kleinen Beträgen hältst du das aus. Eine gefälschte App siehst du erst, wenn das Guthaben weg ist',
          'Prüfung 1: Der Link kommt vom Anbieter. Wallet-App nur über den Link auf der offiziellen Seite des Anbieters laden, nie über Werbung, Suchtreffer oder Links aus Chats',
          'Prüfung 2: Schau, wer die App gemacht hat. Passt der Entwickler im Store zum Anbieter? Öffnet ein Spiel oder Taschenrechner eine Seite, die wie der App Store aussieht, sofort schließen',
          'Prüfung 3: Fragt die App nach deinen 12 Wörtern? Stopp. Laut Kaspersky fragt die echte Ledger-App nie nach den Wörtern, die gefälschte schon. Wer deine Wörter hat, hat deine Bitcoin',
          'Merkzettel vor jedem Download: Wallet-App nur über den Link des Anbieters; Entwickler im Store prüfen; Spiel oder Rechner öffnet einen Store, schließen; App fragt nach 12 Wörtern, Stopp. Speichere dir das, bevor du deine nächste Wallet-App lädst'],
    caption='''Mein teuerster Verlust hatte mit dem Bitcoin-Kurs null zu tun.

Als Krypto-Anfänger hab ich jeden Tag auf den Chart geschaut. Verloren hab ich mein Geld woanders: Ich hab eine Wallet-App geladen, weil sie echt aussah. Danach waren 70.000 $ weg. Ohne Kurssturz, ohne Crash, ohne Warnung.

Das ist kein Einzelfall:
– Kaspersky fand 26 gefälschte Wallet-Apps im App Store von Apple, mit Namen und Logos bekannter Wallets (Quelle: Kaspersky, Pressemitteilung vom 20.04.2026).
– Viele tarnten sich als Spiel oder Taschenrechner und öffneten dann eine Seite, die wie der App Store aussah.
– Laut Kaspersky fragt die echte Ledger-App nie nach den Wörtern der Wallet. Die gefälschte schon.

Der Kurs schwankt, das stimmt. Das siehst du jeden Tag und hältst es mit Plan und kleinen Beträgen aus. Eine gefälschte App siehst du erst, wenn das Guthaben weg ist.

Meine 3 Prüfungen vor jedem Download:
1. Die Wallet-App nur über den Link auf der offiziellen Seite des Anbieters. Nie über Werbung, Suchtreffer oder Links aus Chats.
2. Den Entwickler im Store prüfen. Passt er zum Anbieter?
3. Fragt eine App nach deinen 12 Wörtern: Stopp. Wer deine Wörter hat, hat deine Bitcoin.

Keine Anbieter-Empfehlung, keine Kursprognose. Nur mein Lehrgeld gegen Betrug mit Wallet-Apps, für alle, die gerade ihre erste Wallet oder Börse einrichten.

Hast du deine Wallet-App über den Link auf der Seite des Anbieters geladen? Schreib Ja oder Nein in die Kommentare.

Speichere dir das, bevor du deine nächste Wallet-App lädst.''')

# ---------- Beitrag 30: Gegenueberstellung (Fall Thomas: Rueckhol-Mails nach dem Verlust, Falsch vs. so pruefe ich) ----------
Q_BAFIN_NAME = 'Quelle: BaFin, „Betrug mit dem Namen der BaFin“'
POSTS['beitrag-30'] = dict(
    date='2026-10-27', fmt='Gegenüberstellung', topic='Fall Thomas: 40.000 $ verloren, dann kamen die Rückhol-Mails („BaFin Team“, Kanzlei, 2,08 BTC); die Mail vs. so prüfe ich (Absender @bafin.de)',
    slides=[
        s_vs('ECHTER FALL · NAME GEÄNDERT', 'Thomas verlor 40.000 $. Dann schrieb das „BaFin Team“. %s' % A('Echt?'),
             'DIE MAILS', ['Kanzlei „im Auftrag der Finanzaufsicht“', '„BaFin Team“ mit echtem BaFin-Link', '2,08 BTC ausgesetzt, Ausweis bitte', '„Coinbase Wallet“ von fremder Adresse'],
             'SO PRÜFE ICH', ['Wer zuerst schreibt, will etwas', 'BaFin schreibt nur von @bafin.de', 'Ausweis nie per Mail', 'Echter Link, falsche Mail'],
             'Schick das jemandem, der schon Geld an Betrüger verloren hat.', src=Q_BAFIN_NAME),
    ],
    alts=['Gegenüberstellung, echter Fall, Name geändert: Thomas verlor 40.000 Dollar, dann schrieb das BaFin Team. Echt? Die Mails: eine Kanzlei im Auftrag der Finanzaufsicht; ein BaFin Team mit echtem BaFin-Link; 2,08 BTC ausgesetzt, Ausweis bitte; eine Coinbase Wallet von fremder Adresse. So prüfe ich: Wer zuerst schreibt, will etwas; die BaFin schreibt nur von @bafin.de; Ausweis nie per Mail; echter Link, falsche Mail. Quelle: BaFin, Betrug mit dem Namen der BaFin. Schick das jemandem, der schon Geld an Betrüger verloren hat'],
    caption='''Nach dem ersten Betrug kommt die zweite Welle. Sie verspricht, das Geld zurückzuholen.

Echter Fall, Name geändert, veröffentlicht mit Zustimmung: Thomas hat beim Online-Trading nach eigener Aussage rund 40.000 $ verloren. Seitdem bekommt er Mails. Jede leitet er mir weiter und fragt: echt?

Die Mails an Thomas:
– Eine angebliche Londoner Kanzlei schreibt „im Auftrag der britischen Finanzaufsicht“. Zahlung nur bei Erfolg.
– Ein „BaFin Team“ schreibt, die BaFin sei ein „legitimes und seriöses Unternehmen“, und verlinkt die echte BaFin-Seite.
– Ein „Blockchain Support“ meldet 2,08 BTC, die angeblich ausgesetzt sind. Dafür will er Ausweis und Stromrechnung.
– Eine „Coinbase Wallet“ schreibt von einer fremden Adresse.

So prüfe ich jede dieser Mails:
– Wer nach einem Verlust zuerst schreibt, will etwas von dir. Geld, Daten oder beides.
– Die BaFin verwendet nur E-Mail-Adressen mit @bafin.de, einzige Ausnahme ist ihr Newsletter (Quelle: BaFin, „Betrug mit dem Namen der BaFin“).
– Ausweis und Stromrechnung schicke ich auf keine Mail hin. Prüfungen laufen bei mir nur im eigenen Konto der Börse, nie über einen Link aus einer Mail.
– Ein echter Link in einer Mail macht die Mail nie echt. Kopieren kann ihn jeder.

Keine Anbieter-Empfehlung, keine Rückhol-Versprechen. Nur das, was ich bei Betrug mit Krypto, Bitcoin und Börsen-Namen immer wieder sehe, für jeden Anfänger, der schon einmal Geld verloren hat.

Hast du nach einem Verlust schon mal so eine Mail bekommen? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, der schon Geld an Betrüger verloren hat.''')

# ---------- Beitrag 31: Nischenmythos (Krypto ist nur Betrug; 70.000 $ verloren, Betrug sass vor Bitcoin, TRM Labs 1,2 %) ----------
Q_TRM = 'Quelle: TRM Labs, Crypto Crime Report 2026'
POSTS['beitrag-31'] = dict(
    date='2026-10-28', fmt='Nischenmythos entlarven', topic='Mythos: „Krypto ist nur Betrug“ (70.000 $ an eine gefälschte Wallet-App, der Betrug saß vor Bitcoin, 1,2 % laut TRM Labs)',
    slides=[
        s_hook('MYTHOS', '„Krypto ist %s“' % A('nur Betrug.'),
               sub='Ich hab 70.000 $ an Betrüger verloren. Bitcoin selbst hat mir keinen Cent davon genommen. Wo der Betrug wirklich saß.',
               cue='Zuerst, wohin meine 70.000 $ gingen &#8594;'),
        s_proof('MEIN FALL', 'Mein teuerster Betrug sah aus wie eine echte App.',
                big='70.000 $', big_sub='weg durch eine gefälschte Wallet-App. Geladen, weil sie echt aussah.',
                cue='Das Muster hinter jedem meiner Verluste &#8594;'),
        s_point('DIE WAHRHEIT', 'Der Betrug saß nie in Bitcoin. %s' % A('Er saß davor.'),
                ['Eine falsche App. Eine „Netzwerkgebühr“ vor der Auszahlung. Ein Coin mit bekanntem Gesicht. Ein Anrufer, der meine 12 Wörter wollte.',
                 D('Jedes Mal ein Mensch mit einer Geschichte. Kein einziges Mal Bitcoin selbst.')],
                size='m', cue='Was die Zahlen dazu sagen &#8594;'),
        s_proof('DIE ZAHLEN', 'Der Betrug ist echt. Er ist nur %s' % A('ein kleiner Teil.'),
                big='1,2 %', big_sub='des zugeordneten Krypto-Volumens floss 2025 an Kriminelle. In Summe 158 Mrd. $.',
                src=Q_TRM, cue='Der Unterschied, den du in Sekunden siehst &#8594;'),
        s_point('DER UNTERSCHIED', 'Betrug will dein Geld. %s' % A('Bitcoin fragt nie danach.'),
                ['Bitcoin schreibt dir nie. Ruft nie an. Verspricht nie eine Rendite.',
                 D('Wer schreibt, verspricht oder drängt, ist ein Mensch. Den prüfst du, bevor Geld fließt.')],
                size='m', cue='Dein Merkzettel &#8594;'),
        s_memo('ZUM SPEICHERN', 'Krypto oder Betrug: %s' % A('der Unterschied.'), 'Dein Merkzettel', [
            'Bitcoin schreibt dir nie. Wer schreibt, ist ein Mensch.',
            'Bitcoin verspricht keine Rendite. Wer verspricht, will Geld.',
            'Eine App will deine 12 Wörter? Löschen.',
            'Gebühr vor der Auszahlung? Betrug, jedes Mal.',
        ], 'Schick das jemandem, der sagt, Krypto sei nur Betrug.'),
    ],
    alts=['Mythos: Krypto ist nur Betrug. Ich hab 70.000 Dollar an Betrüger verloren. Bitcoin selbst hat mir keinen Cent davon genommen. Wo der Betrug wirklich saß',
          'Mein Fall: Mein teuerster Betrug sah aus wie eine echte App. 70.000 Dollar weg durch eine gefälschte Wallet-App, geladen, weil sie echt aussah',
          'Die Wahrheit: Der Betrug saß nie in Bitcoin, er saß davor. Eine falsche App, eine Netzwerkgebühr vor der Auszahlung, ein Coin mit bekanntem Gesicht, ein Anrufer, der meine 12 Wörter wollte. Jedes Mal ein Mensch mit einer Geschichte',
          'Die Zahlen: Der Betrug ist echt, er ist nur ein kleiner Teil. 1,2 Prozent des zugeordneten Krypto-Volumens floss 2025 an Kriminelle, in Summe 158 Milliarden Dollar. Quelle: TRM Labs, Crypto Crime Report 2026',
          'Der Unterschied: Betrug will dein Geld, Bitcoin fragt nie danach. Bitcoin schreibt dir nie, ruft nie an, verspricht nie eine Rendite. Wer schreibt, verspricht oder drängt, ist ein Mensch',
          'Merkzettel, Krypto oder Betrug: Bitcoin schreibt dir nie; Bitcoin verspricht keine Rendite; eine App will deine 12 Wörter, löschen; Gebühr vor der Auszahlung, Betrug, jedes Mal. Schick das jemandem, der sagt, Krypto sei nur Betrug'],
    caption='''Ich hab 70.000 $ an Betrüger verloren. Krypto ist heute trotzdem Teil meines Systems.

Der Mythos: „Krypto ist nur Betrug.“ Den Satz hören Krypto-Anfänger ständig. Ich verstehe ihn. Nach meinen Verlusten hätte ich ihn selbst sagen können.

Mein Fall: Ich hab eine Wallet-App geladen, weil sie echt aussah. Sie war gefälscht. Danach waren 70.000 $ weg.

Wo der Betrug bei mir saß:
– Eine gefälschte Wallet-App.
– Eine „Netzwerkgebühr“, die ein Instagram-Kontakt vor der Auszahlung wollte. Die Auszahlung kam nie.
– Ein Influencer-Coin mit bekanntem Gesicht.
– Ein Anrufer, der meine 12 Wörter wollte, um meine Wallet zu „synchronisieren“.
Jedes Mal ein Mensch mit einer Geschichte. Kein einziges Mal Bitcoin selbst.

Die Zahlen: Der Betrug ist echt. 2025 flossen 158 Mrd. $ an Kriminelle, rund 1,2 % des zugeordneten Krypto-Volumens (Quelle: TRM Labs, Crypto Crime Report 2026). Viel Geld. Und trotzdem ein kleiner Teil.

Der Unterschied, den du in Sekunden siehst:
– Bitcoin schreibt dir nie. Wer schreibt, ist ein Mensch.
– Bitcoin verspricht keine Rendite. Wer verspricht, will Geld.
– Eine App will deine 12 Wörter? Löschen.
– Gebühr vor der Auszahlung? Betrug, jedes Mal.

Keine Kursprognose, keine Coin-Empfehlung. Nur mein Lehrgeld gegen Betrug rund um Krypto, Wallet und Börse.

Hältst du Krypto für Betrug? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, der sagt, Krypto sei nur Betrug.''')

# ---------- Beitrag 32: Erfolgsgeschichte (70.000 $ an eine App, die echt aussah; damals vertraut, heute verstanden) ----------
POSTS['beitrag-32'] = dict(
    date='2026-10-29', fmt='Erfolgsgeschichte', topic='Damals 70.000 $ an eine App verloren, die echt aussah, heute jedes Jahr fünfstellig (vertrauen statt verstehen, Wendepunkt)',
    slides=[
        s_hook('ERFOLGSGESCHICHTE', '70.000 $ an eine App verloren, die echt aussah. Heute bringt mir Krypto %s' % A('jedes Jahr fünfstellig.'),
               sub='Was dazwischen lag. Eine Episode aus meiner Geschichte.', cue='Zuerst, wie die 70.000 $ verschwanden &#8594;', size=''),
        s_proof('DAMALS', 'Ich hab eine Wallet-App geladen, weil sie echt aussah.',
                big='70.000 $', big_sub='weg. Kein Kurssturz, kein Crash. Eine gefälschte App.',
                cue='Warum mich das so viel gekostet hat &#8594;'),
        s_point('DIE ERKENNTNIS', 'Ich hab vertraut, %s' % A('statt zu verstehen.'),
                ['Mein einziger Grund für den Download: Sie sah echt aus.', D('Aussehen ist kein Beleg. Ein Logo kann jeder kopieren.')],
                size='m', cue='Was ich danach anders gemacht habe &#8594;'),
        s_point('DER WENDEPUNKT', 'Ich hab angefangen, selbst zu verstehen, was ich kaufe.',
                ['Wo liegen meine Bitcoin? Wer hält den Schlüssel? Woher kommt die App?', D('Eine Frage nach der anderen, bis ich sie selbst beantworten konnte.')],
                size='m', cue='Was daraus geworden ist &#8594;'),
        s_point('HEUTE', 'Ein einfaches System. %s' % A('Langfristig.'),
                ['Jedes Jahr ein fünfstelliger Krypto-Gewinn. Dazu über 250 Kunden.', D('Meine Zahl, kein Versprechen für dich.')],
                cue='Was das für dich heißt &#8594;'),
        s_point('FÜR DICH', 'Ich bin kein Genie.',
                ['Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.', D('Und du musst dafür nie so viel Lehrgeld zahlen wie ich.')],
                cue='Dein Merkzettel für deine erste Wallet &#8594;'),
        s_memo('ZUM SPEICHERN', 'Damals vertraut. %s' % A('Heute verstanden.'), 'Dein Merkzettel', [
            '„Sieht echt aus“ ist kein Beleg.',
            'Wallet-App nur über die Seite des Anbieters laden.',
            'Wer deine 12 Wörter hat, hat deine Bitcoin.',
            'Kauf nur, was du selbst erklären kannst.',
        ], 'Speichere dir das, bevor du deine erste Wallet einrichtest.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['Erfolgsgeschichte: 70.000 Dollar an eine App verloren, die echt aussah. Heute bringt mir Krypto jedes Jahr einen fünfstelligen Gewinn. Was dazwischen lag',
          'Damals: Ich hab eine Wallet-App geladen, weil sie echt aussah. 70.000 Dollar weg, ohne Kurssturz, ohne Crash, durch eine gefälschte App',
          'Die Erkenntnis: Ich hab vertraut, statt zu verstehen. Mein einziger Grund für den Download: Sie sah echt aus. Aussehen ist kein Beleg',
          'Der Wendepunkt: Ich hab angefangen, selbst zu verstehen, was ich kaufe. Wo liegen meine Bitcoin, wer hält den Schlüssel, woher kommt die App',
          'Heute: ein einfaches, langfristiges System. Jedes Jahr ein fünfstelliger Krypto-Gewinn, dazu über 250 Kunden. Meine Zahl, kein Versprechen für dich',
          'Für dich: Ich bin kein Genie. Wenn ich das nach 70.000 Dollar Verlust geschafft habe, schaffst du den sicheren Einstieg auch',
          'Merkzettel, damals vertraut, heute verstanden: Sieht echt aus ist kein Beleg; Wallet-App nur über die Seite des Anbieters laden; wer deine 12 Wörter hat, hat deine Bitcoin; kauf nur, was du selbst erklären kannst. Speichere dir das',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Mein teuerster Download war eine Wallet-App. Preis: 70.000 $.

Damals hab ich eine Wallet-App geladen, weil sie echt aussah. Sie war gefälscht. Danach waren 70.000 $ weg. Kein Kurssturz, kein Crash. Nur eine App.

Die Erkenntnis danach:
– Ich hab vertraut, statt zu verstehen. Mein einziger Grund für den Download: Sie sah echt aus.
– Aussehen ist kein Beleg. Ein Logo kann jeder kopieren.

Der Wendepunkt:
– Ich hab angefangen, Schritt für Schritt selbst zu verstehen, was ich kaufe.
– Wo liegen meine Bitcoin? Wer hält den Schlüssel? Woher kommt die App?
– Daraus wurde ein einfaches, langfristiges System.

Heute mache ich laut meiner eigenen Rechnung jedes Jahr einen fünfstelligen Krypto-Gewinn. Dazu über 250 Kunden. Meine Zahl, kein Versprechen für dich.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Keine Kursprognose, keine Anbieter-Empfehlung. Für alle Krypto-Anfänger, die gerade ihre erste Wallet oder Börse einrichten und Betrug vermeiden wollen.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 33: Visueller Post (Ablauf mit Pfeilen, Fall Peter) ----------
POSTS['beitrag-33'] = dict(
    date='2026-10-30', fmt='Visueller Post', topic='Ablauf mit Pfeilen, Fall Peter: 250 € Einstieg, 62.000 € Schaden, 7 Stufen von der Instagram-Werbung bis zur falschen EZB',
    slides=[
        s_flow('ECHTER FALL · NAME GEÄNDERT', '250 € Einstieg. %s' % A('62.000 € Schaden.'), [
            ('Werbung auf Instagram', 'Gute Gewinne, Nebeneinkommen.'),
            ('250 € zum Start', 'Dafür wird sein Handelskonto „aktiviert“.'),
            ('„Laura“ ruft an', 'Mehrmals täglich. Sie handelt für ihn.'),
            ('5.000 € in bar', 'Von der Kreditkarte. „Laura“ will 5.000 € privat dazulegen.'),
            ('83.000 € auf dem Konto', 'Ausgezahlt: 5 €.'),
            ('Fremdes Geld auf seinem Girokonto', 'Weiterleiten an ein „Sicherheitskonto“. 3 Konten geschlossen.'),
            ('Mails einer falschen „EZB“', 'Mit Frist und Geldwäsche-Paragrafen.'),
        ], 'Speichere dir das, bevor dich die nächste Trading-Werbung anspricht.',
            sub='Peters Schaden laut seiner Anzeige. So lief es, Stufe für Stufe.', hi=4),
    ],
    alts=['Ablauf mit Pfeilen, echter Fall, Name geändert: 250 Euro Einstieg, 62.000 Euro Schaden. Peters Schaden laut seiner Anzeige, so lief es Stufe für Stufe. 1 Werbung auf Instagram: gute Gewinne, Nebeneinkommen. 2 250 Euro zum Start, dafür wird sein Handelskonto aktiviert. 3 Laura ruft an, mehrmals täglich, sie handelt für ihn. 4 5.000 Euro in bar von der Kreditkarte, Laura will 5.000 Euro privat dazulegen. 5 83.000 Euro auf dem Konto, ausgezahlt 5 Euro. 6 Fremdes Geld auf seinem Girokonto, weiterleiten an ein Sicherheitskonto, 3 Konten geschlossen. 7 Mails einer falschen EZB mit Frist und Geldwäsche-Paragrafen. Speichere dir das, bevor dich die nächste Trading-Werbung anspricht'],
    caption='''Es fing mit 250 € an. Am Ende standen rund 62.000 € Schaden in der Anzeige.

Echter Fall aus meiner Community, Name geändert, veröffentlicht mit Zustimmung. Peter kam über eine Werbung auf Instagram zu einem Trading-Angebot. Keine Stufe sah für sich allein nach Betrug aus. Zusammen schon.

Die 7 Stufen:
1. Werbung auf Instagram: gute Gewinne, Nebeneinkommen.
2. Für gut 250 € wird sein Handelskonto „aktiviert“.
3. „Laura“, angeblich Abteilungsleiterin mit zehn Jahren Erfahrung, ruft mehrmals täglich an und handelt für ihn.
4. Für ein Sechs-Monats-Angebot über 10.000 € will sie 5.000 € privat dazulegen. Peter holt 5.000 € als Bargeld von der Kreditkarte.
5. Sein Handelskonto zeigt 83.000 €. Ausgezahlt werden 5 €.
6. Statt Auszahlung landet Geld von Fremden auf seinem Girokonto. Er soll es über eine Krypto-Börse an ein „Sicherheitskonto“ weiterschicken. Vor jeder Überweisung ein Videoanruf mit geteiltem Bildschirm. Drei seiner Girokonten werden geschlossen.
7. Am Ende ein angeblicher Vorgesetzter und Mails einer falschen „Europäischen Zentralbank“ mit Frist und Geldwäsche-Paragrafen.

Schaden laut seiner Anzeige: rund 62.000 €, einschließlich Forderungen aus zurückgebuchten Zahlungen.

Was ich in diesem Ablauf sehe:
– Eine Zahl auf dem Bildschirm ist kein Geld. Geld ist, was auf deinem Konto ankommt.
– Wer für dich handelt und dafür Geld will, will dein Geld.
– Fremdes Geld weiterschicken ist nie eine Auszahlung.
– Frist und Paragrafen in einer Mail machen sie nie zu einer Behörde.

Keine Anbieter-Empfehlung, keine Gewinnzusage. Nur ein echter Fall, damit du die Stufen erkennst, bevor du selbst auf einer stehst.

An welcher Stufe wärst du ausgestiegen? Schreib die Zahl in die Kommentare.

Speichere dir das, bevor dich die nächste Trading-Werbung anspricht.''')

# ---------- Beitrag 34: Frage an die Zielgruppe (Fake-Account mit meinem Namen in der Telegram-Gruppe) ----------
POSTS['beitrag-34'] = dict(
    date='2026-10-31', fmt='Frage an die Zielgruppe', topic='Hand aufs Herz: In einer Krypto-Gruppe zuerst privat angeschrieben worden? (Fake-Account mit meinem Namen, geschätzt 4.000 bis 5.000 € aus fremden Wallets)',
    slides=[
        s_question('FRAGE AN DICH', 'Hand aufs Herz', 'Hat dich in einer Krypto-Gruppe schon mal jemand %s angeschrieben?' % A('zuerst privat'),
                   'Ich fange an: In meiner eigenen Gruppe ist es passiert.',
                   'Schick das jemandem, der in Krypto-Gruppen unterwegs ist.',
                   pre='Ein Fake-Account mit meinem Namen. Geschätzt 4.000 bis 5.000 € aus fremden Wallets.'),
    ],
    alts=['Hand aufs Herz: Ein Fake-Account mit meinem Namen, geschätzt 4.000 bis 5.000 Euro aus fremden Wallets. Hat dich in einer Krypto-Gruppe schon mal jemand zuerst privat angeschrieben? Ich fange an: In meiner eigenen Gruppe ist es passiert. Schick das jemandem, der in Krypto-Gruppen unterwegs ist'],
    caption='''Ich war Admin der Gruppe. Der Betrüger hat sich trotzdem als ich ausgegeben.

Das war in der Telegram-Gruppe eines Coin-Projekts. Ein Fake-Account mit meinem Namen hat Mitglieder privat angeschrieben. Danach waren Wallets leer. Geschätzt 4.000 bis 5.000 €.

Meine Fragen nach dem Entwicklerteam hat damals keiner beantwortet.

Was ich daraus mitgenommen habe:
– Ein Name im Profil ist kein Beweis. Kopieren kann ihn jeder.
– Wer dich in einer Krypto-Gruppe zuerst privat anschreibt, will etwas von dir.
– Fragt jemand nach Wallet, Wörtern oder Geld: Gespräch beenden und in der Gruppe selbst nachfragen.
– Ein Team, das auf Fragen schweigt, ist eine Antwort.

Keine Coin-Empfehlung, keine Kursprognose. Nur ein Erlebnis aus meiner Zeit als Admin, damit du Betrug in Krypto-Gruppen erkennst, bevor deine Wallet leer ist. Für jeden Anfänger, der Bitcoin oder eine Börse gerade erst entdeckt.

Hat dich in einer Krypto-Gruppe schon mal jemand zuerst privat angeschrieben? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, der in Krypto-Gruppen unterwegs ist.''')

# ---------- Beitrag 35: Schritt-fuer-Schritt (Phishing-Mail mit Frist, 3 Schritte ohne Klick) ----------
Q_VZ = 'Quelle: Verbraucherzentrale, „Phishing-Mails: Woran Sie sie erkennen“'
POSTS['beitrag-35'] = dict(
    date='2026-11-01', fmt='Schritt-für-Schritt-Anleitung', topic='Phishing: „Ihre Wallet wird in 24 Stunden gesperrt“, mein Check in 3 Schritten ohne Klick (Netzwerkgebühr an Instagram-Kontakt, Verbraucherzentrale)',
    slides=[
        s_hook('SCHRITT FÜR SCHRITT', '„Ihre Wallet wird in %s gesperrt.“ Ein Klick, und deine Bitcoin sind weg. %s' % ('24 Stunden', A('Der Check in 3 Schritten.')),
               sub='Nachgestellte Mail. Drei Schritte, bevor du klickst. Grob, die Tiefe im Training.', cue='Zuerst mein eigenes Lehrgeld &#8594;', size=''),
        s_proof('MEIN LEHRGELD', 'Ich hab selbst schon auf eine Nachricht hin gezahlt.',
                big='0 $', big_sub='ausgezahlt. Ein Instagram-Kontakt wollte vorher eine „Netzwerkgebühr“. Ich hab gezahlt, die Auszahlung kam nie.',
                cue='Schritt 1 dauert 5 Sekunden &#8594;'),
        s_point('SCHRITT 1 VON 3', 'Der Link in der Mail %s' % A('bleibt zu.'),
                ['Öffne die App oder die Seite selbst. Nie über den Link aus der Mail.', D('Ist am Konto wirklich etwas, siehst du es dort auch.')],
                cue='Schritt 2 entlarvt die Frist &#8594;'),
        s_point('SCHRITT 2 VON 3', 'Je kürzer die Frist, %s' % A('desto langsamer du.'),
                ['Druck mit Frist und Sperre ist ein Warnzeichen für Phishing.', D('Die Frist soll dich schneller machen als dein Kopf.')],
                src=Q_VZ, cue='Schritt 3 beendet jede Diskussion &#8594;'),
        s_point('SCHRITT 3 VON 3', 'Will ein Feld deine 12 Wörter? %s' % A('Stopp.'),
                ['Wer deine Wörter hat, hat deine Bitcoin. Ohne Handy, ohne PIN, ohne dich.', D('Kein echter Anbieter fragt per Mail danach. Egal, wie echt das Logo aussieht.')],
                cue='Dein Merkzettel für die nächste Sperr-Mail &#8594;'),
        s_memo('ZUM SPEICHERN', 'Sperr-Mail, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Den Link in der Mail nie öffnen.',
            'App oder Seite selbst aufrufen und dort nachsehen.',
            'Frist und Sperre heißen: langsamer werden.',
            'Ein Feld will deine 12 Wörter? Stopp.',
        ], 'Speichere dir das, bevor die nächste Sperr-Mail kommt.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['Schritt für Schritt, nachgestellte Mail: Ihre Wallet wird in 24 Stunden gesperrt. Ein Klick, und deine Bitcoin sind weg. Der Check in 3 Schritten',
          'Mein Lehrgeld: 0 Dollar ausgezahlt. Ein Instagram-Kontakt wollte vorher eine Netzwerkgebühr, ich hab gezahlt, die Auszahlung kam nie',
          'Schritt 1 von 3: Der Link in der Mail bleibt zu. Öffne die App oder die Seite selbst, nie über den Link aus der Mail',
          'Schritt 2 von 3: Je kürzer die Frist, desto langsamer du. Druck mit Frist und Sperre ist ein Warnzeichen für Phishing. Quelle: Verbraucherzentrale',
          'Schritt 3 von 3: Will ein Feld deine 12 Wörter? Stopp. Wer deine Wörter hat, hat deine Bitcoin. Kein echter Anbieter fragt per Mail danach',
          'Merkzettel, Sperr-Mail in 4 Zeilen: den Link nie öffnen; App oder Seite selbst aufrufen; Frist und Sperre heißen langsamer werden; ein Feld will deine 12 Wörter, Stopp. Speichere dir das, bevor die nächste Sperr-Mail kommt',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Die gefährlichste Mail in deinem Postfach droht mit einer Sperre.

„Ihre Wallet wird in 24 Stunden gesperrt.“ So oder so ähnlich beginnen Phishing-Mails rund um Krypto (nachgestellt). Darunter ein Link. Dahinter eine Seite, die wie deine Börse oder Wallet aussieht.

Ich weiß, wie sich so eine Mail anfühlt. Ich hab selbst schon auf eine Nachricht hin gezahlt: Ein Instagram-Kontakt wollte vor meiner Auszahlung eine „Netzwerkgebühr“. Ich hab gezahlt. Die Auszahlung kam nie.

Seitdem weiß ich: Eine Nachricht, die Geld, einen Klick oder deine Wörter will, verdient Misstrauen. Drei grobe Schritte bei jeder Sperr-Mail:
1. Der Link bleibt zu: Öffne die App oder die Seite selbst, nie über den Link aus der Mail. Ist am Konto wirklich etwas, siehst du es dort auch.
2. Je kürzer die Frist, desto langsamer du: Druck mit kurzer Frist, dazu die Drohung mit einer Sperre, ist ein Warnzeichen für Phishing (Quelle: Verbraucherzentrale, „Phishing-Mails: Woran Sie sie erkennen“).
3. Will ein Feld deine 12 Wörter, ist Schluss: Wer deine Wörter hat, hat deine Bitcoin. Kein echter Anbieter fragt per Mail danach.

Keine Anbieter-Empfehlung. Nur mein Lehrgeld gegen Betrug mit Mails, für jeden Anfänger mit Wallet oder Konto bei einer Börse.

Wie viele Sperr-Mails hast du dieses Jahr bekommen? Schreib die Zahl in die Kommentare.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 36: FAQ (Kann ich mit wenig Zeit einsteigen?) ----------
Q_BO = 'Quelle: Barber & Odean, „Trading Is Hazardous to Your Wealth“, Journal of Finance 2000'
POSTS['beitrag-36'] = dict(
    date='2026-11-02', fmt='FAQ beantworten', topic='FAQ: „Kann ich mit wenig Zeit einsteigen?“ (aktivste Anleger 11,4 % statt 17,9 % laut Barber & Odean, lange Bestätigungssuche, Zeit einmal zum Verstehen)',
    slides=[
        s_hook('FAQ', '„Ich hab kaum Zeit für Krypto.“ Wer am meisten handelte, bekam %s Warum wenig Zeit dich schützen kann.' % A('11,4 % statt 17,9 %.'),
               sub='Was ich Anfängern darauf antworte.', cue='Zuerst die Studie hinter der Zahl &#8594;', size=''),
        s_proof('DER BELEG', 'Die fleißigsten Anleger bekamen am wenigsten.',
                big='11,4 %', big_sub='im Jahr für die Haushalte, die am meisten handelten. Der Markt brachte 17,9 %. Untersucht: 66.465 Haushalte mit Aktien, 1991 bis 1996.',
                src=Q_BO, cue='Mir ging es genauso, nur mit Krypto &#8594;'),
        s_point('MEIN FALL', 'Ich hab viel Zeit investiert. %s' % A('In Fragen an Fremde.'),
                ['Lange hab ich vor jedem Kauf andere gefragt, ob er richtig ist.', D('Viel Zeit, wenig Verstehen. Das Minus blieb bei mir.')],
                size='m', cue='Wofür du Zeit wirklich brauchst &#8594;'),
        s_point('MEINE ANTWORT', 'Zeit brauchst du einmal: %s' % A('zum Verstehen.'),
                ['Was kaufe ich? Wo liegt es? Wer hält den Schlüssel?', D('Das klärst du einmal am Anfang, statt jeden Tag aufs Neue.')],
                size='m', cue='Und danach läuft es fast ohne dich &#8594;'),
        s_point('DANACH', 'Fester Tag, feste Summe. %s' % A('Kein tägliches Kurs-Gucken.'),
                ['Mein System ist einfach und langfristig gebaut. Es braucht keinen Bildschirm am Abend.', D('Keine Gewinnzusage, keine Kursprognose. Meine Erfahrung, kein Versprechen für dich.')],
                size='m', cue='Der eine Moment, in dem du Zeit brauchst &#8594;'),
        s_point('DIE AUSNAHME', 'Zeit nimmst du dir immer dann, %s' % A('wenn jemand drängt.'),
                ['Eine Frist, ein Anruf, eine Gebühr vor der Auszahlung.', D('Wer dir keine Zeit lässt, will dein Geld.')],
                size='m', cue='Die Antwort in 4 Zeilen zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Wenig Zeit? %s' % A('Die Antwort in 4 Zeilen.'), 'Dein Merkzettel', [
            'Die aktivsten Anleger bekamen am wenigsten: 11,4 % statt 17,9 %.',
            'Zeit brauchst du einmal: zum Verstehen.',
            'Fester Tag, feste Summe. Kein tägliches Kurs-Gucken.',
            'Wer drängt, bekommt deine Zeit, nie dein Geld.',
        ], 'Speichere dir das für deinen ersten Kauf.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['FAQ: Ich hab kaum Zeit für Krypto. Wer am meisten handelte, bekam 11,4 Prozent statt 17,9 Prozent. Warum wenig Zeit dich schützen kann',
          'Der Beleg: Die fleißigsten Anleger bekamen am wenigsten. 11,4 Prozent im Jahr für die Haushalte, die am meisten handelten, der Markt brachte 17,9 Prozent. 66.465 Haushalte mit Aktien, 1991 bis 1996. Quelle: Barber und Odean, Journal of Finance 2000',
          'Mein Fall: Ich hab viel Zeit investiert, in Fragen an Fremde. Lange hab ich vor jedem Kauf andere gefragt. Viel Zeit, wenig Verstehen',
          'Meine Antwort: Zeit brauchst du einmal, zum Verstehen. Was kaufe ich, wo liegt es, wer hält den Schlüssel',
          'Danach: fester Tag, feste Summe, kein tägliches Kurs-Gucken. Mein System ist einfach und langfristig gebaut. Keine Gewinnzusage, keine Kursprognose',
          'Die Ausnahme: Zeit nimmst du dir immer dann, wenn jemand drängt. Eine Frist, ein Anruf, eine Gebühr vor der Auszahlung. Wer dir keine Zeit lässt, will dein Geld',
          'Merkzettel, wenig Zeit in 4 Zeilen: die aktivsten Anleger bekamen am wenigsten; Zeit brauchst du einmal zum Verstehen; fester Tag, feste Summe; wer drängt, bekommt deine Zeit, nie dein Geld. Speichere dir das für deinen ersten Kauf',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''„Dafür hab ich keine Zeit.“ Den Satz höre ich von Krypto-Anfängern oft. Bei mir hat viel Zeit mehr gekostet als wenig.

Zuerst die Zahl: Forscher haben 66.465 Haushalte mit Aktien-Depots untersucht, 1991 bis 1996. Die Haushalte, die am meisten handelten, kamen auf 11,4 % im Jahr. Der Markt brachte 17,9 % (Quelle: Barber & Odean, „Trading Is Hazardous to Your Wealth“, Journal of Finance 2000). Mehr Aktivität, weniger Ergebnis.

Dann mein Fall: Ich hab viel Zeit in Krypto gesteckt. Vor allem in Fragen an Fremde. Lange hab ich vor jedem Kauf andere gefragt, ob er richtig ist. Viel Zeit, wenig Verstehen.

Was ich heute darauf antworte:
– Zeit brauchst du einmal: zum Verstehen. Was kaufe ich? Wo liegt es? Wer hält den Schlüssel der Wallet?
– Danach: fester Tag, feste Summe. Kein tägliches Kurs-Gucken bei Bitcoin oder an der Börse.
– Die Ausnahme: Drängt dich jemand mit Frist, Anruf oder Gebühr vor der Auszahlung, nimmst du dir Zeit. Wer dir keine Zeit lässt, will dein Geld.

Keine Gewinnzusage, keine Kursprognose, keine Anbieter-Empfehlung. Meine Erfahrung, kein Versprechen für dich.

Für alle, die Krypto verstehen wollen und dafür nur wenig Zeit haben.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 37: Aufzaehlung (Liebesbetrug mit Krypto: die 5 Phasen) ----------
Q_LKA = 'Quelle: LKA Baden-Württemberg laut dpa (Stuttgarter Zeitung); Verbraucherzentrale Hessen'
POSTS['beitrag-37'] = dict(
    date='2026-11-03', fmt='Aufzählung', topic='Liebesbetrug mit Krypto: die 5 Phasen vom Chat bis zur Gebühr vor der Auszahlung (fast 1.000 Fälle 2025 in Baden-Württemberg laut LKA, eigene Netzwerkgebühr)',
    slides=[
        s_hook('AUFZÄHLUNG', 'Fast 1.000 Fälle Liebesbetrug in einem Jahr, allein in Baden-Württemberg. %s' % A('Die 5 Phasen, in denen aus einem Chat Krypto-Betrug wird.'),
               sub='Wenn du sie kennst, steigst du in Phase 1 aus.', cue='Zuerst die Zahl hinter dem Satz &#8594;', size=''),
        s_proof('DER BELEG', 'Liebesbetrug ist kein Einzelfall.',
                big='Fast 1.000', big_sub='Fälle von Love Scamming 2025, allein in Baden-Württemberg. Oft geht es dabei um eine angebliche Geldanlage.',
                src=Q_LKA, cue='Phase 1 beginnt mit einer netten Nachricht &#8594;'),
        s_point('PHASE 1', 'Eine fremde Person %s' % A('schreibt dich zuerst an.'),
                ['Auf Instagram, in einer Dating-App, per Messenger.', D('Kontakt über soziale Medien und Messenger nennt auch die EU-Aufsicht als Warnzeichen für Krypto-Betrug.')],
                src=Q_ESAS, size='m', cue='Phase 2 fühlt sich gut an, genau das ist der Plan &#8594;'),
        s_point('PHASE 2', 'Jeden Tag Nachrichten. %s' % A('Viel Gefühl, nie ein Treffen.'),
                ['Komplimente, schnelle Liebeserklärungen, lange Geschichten aus dem Leben.', D('Vertrauen ist hier das Produkt. Dein Geld kommt später.')],
                size='m', cue='Phase 3: das erste Wort über Geld &#8594;'),
        s_point('PHASE 3', 'Plötzlich geht es %s' % A('um Krypto.'),
                ['Eine Trading-Plattform, eine App, ein Investment, mit dem die Person angeblich selbst verdient.', D('Liebesmasche plus Anlagebetrug: Das nennt man Pig Butchering.')],
                src='Quelle: BTC-ECHO Academy, Love Scamming', size='m', cue='Phase 4 sieht aus wie Erfolg &#8594;'),
        s_point('PHASE 4', 'Auf dem Bildschirm %s' % A('wächst dein Geld.'),
                ['Die Plattform zeigt Gewinne. Du zahlst nach, weil es läuft.', D('Eine Zahl auf dem Bildschirm ist kein Geld. Geld ist, was auf deinem Konto ankommt.')],
                src='Quelle: FBI, Internet Crime Report 2025', size='m', cue='Phase 5 kenne ich aus eigener Tasche &#8594;'),
        s_point('PHASE 5', 'Auszahlen? %s' % A('Erst eine Gebühr.'),
                ['Steuern, Gebühren, eine neue Einzahlung. Das Geld kommt nie.', D('Bei mir war es ein Instagram-Kontakt, ganz ohne Liebe. Er wollte vor der Auszahlung eine „Netzwerkgebühr“. Ich hab gezahlt. Die Auszahlung kam nie.')],
                src='Quelle: Verbraucherzentrale Hamburg, Vorsicht vor Trading-Plattformen', size='m', cue='Die 5 Phasen als Test zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Gefühl oder Falle? %s' % A('Dein Test in 5 Zeilen.'), 'Dein Merkzettel', [
            'Eine fremde Person schreibt zuerst? Wachsam bleiben.',
            'Viel Gefühl, nie ein Treffen? Warnsignal.',
            'Erstes Wort über Krypto oder eine Plattform? Gespräch beenden.',
            'Gewinne auf dem Bildschirm? Es zählt nur, was ankommt.',
            'Gebühr vor der Auszahlung? Betrug, jedes Mal.',
        ], 'Schick das jemandem, der gerade auf Dating-Apps unterwegs ist.'),
    ],
    alts=['Aufzählung: Fast 1.000 Fälle Liebesbetrug in einem Jahr, allein in Baden-Württemberg. Die 5 Phasen, in denen aus einem Chat Krypto-Betrug wird',
          'Der Beleg: Fast 1.000 Fälle von Love Scamming 2025, allein in Baden-Württemberg, oft geht es um eine angebliche Geldanlage. Quelle: LKA Baden-Württemberg laut dpa, Verbraucherzentrale Hessen',
          'Phase 1: Eine fremde Person schreibt dich zuerst an, auf Instagram, in einer Dating-App, per Messenger. Quelle: ESMA, EBA, EIOPA, Faktenblatt zu Krypto-Betrug',
          'Phase 2: Jeden Tag Nachrichten, viel Gefühl, nie ein Treffen. Komplimente, schnelle Liebeserklärungen, lange Geschichten aus dem Leben',
          'Phase 3: Plötzlich geht es um Krypto. Eine Trading-Plattform, eine App, ein Investment. Liebesmasche plus Anlagebetrug heißt Pig Butchering. Quelle: BTC-ECHO Academy',
          'Phase 4: Auf dem Bildschirm wächst dein Geld. Die Plattform zeigt Gewinne, du zahlst nach. Eine Zahl auf dem Bildschirm ist kein Geld. Quelle: FBI, Internet Crime Report 2025',
          'Phase 5: Auszahlen nur gegen eine Gebühr. Bei mir war es ein Instagram-Kontakt, er wollte eine Netzwerkgebühr, ich hab gezahlt, die Auszahlung kam nie. Quelle: Verbraucherzentrale Hamburg',
          'Merkzettel, Gefühl oder Falle, dein Test in 5 Zeilen: fremde Person schreibt zuerst; viel Gefühl, nie ein Treffen; erstes Wort über Krypto, Gespräch beenden; Gewinne auf dem Bildschirm zählen nur, wenn sie ankommen; Gebühr vor der Auszahlung ist Betrug. Schick das jemandem, der gerade auf Dating-Apps unterwegs ist'],
    caption='''Erst schreibt jemand jeden Morgen. Nach ein paar Wochen kommt die Trading-App.

Fast 1.000 Fälle von Love Scamming gab es 2025 allein in Baden-Württemberg (Quelle: LKA Baden-Württemberg laut dpa, Stuttgarter Zeitung). Oft geht es dabei um eine angebliche Geldanlage (Quelle: Verbraucherzentrale Hessen). Aus Liebesmasche plus Krypto-Betrug wird Pig Butchering (Quelle: BTC-ECHO Academy).

Die 5 Phasen:
1. Der Kontakt: Eine fremde Person schreibt dich zuerst an, auf Instagram, in einer Dating-App oder per Messenger. Die EU-Aufsicht nennt genau diese Wege als Warnzeichen (Quelle: ESMA, EBA, EIOPA, Faktenblatt zu Krypto-Betrug).
2. Die Nähe: jeden Tag Nachrichten, viel Gefühl, nie ein Treffen.
3. Die Gelegenheit: Plötzlich geht es um Krypto, eine Trading-Plattform oder eine App, mit der die Person angeblich selbst verdient.
4. Die Gewinne: Die Plattform zeigt Gewinne, du zahlst nach (Quelle: FBI, Internet Crime Report 2025).
5. Die Sperre: Auszahlen geht nur gegen Steuern, Gebühren oder eine neue Einzahlung (Quelle: Verbraucherzentrale Hamburg).

Phase 5 kenne ich selbst. Bei mir war es ein Instagram-Kontakt, ganz ohne Liebe. Er wollte vor der Auszahlung eine „Netzwerkgebühr“. Ich hab gezahlt. Die Auszahlung kam nie.

Dein Test in 5 Zeilen:
– Eine fremde Person schreibt zuerst? Wachsam bleiben.
– Viel Gefühl, nie ein Treffen? Warnsignal.
– Erstes Wort über Krypto oder eine Plattform? Gespräch beenden.
– Gewinne auf dem Bildschirm? Es zählt nur, was auf deinem Konto, in deiner Wallet oder bei deiner Börse ankommt.
– Gebühr vor der Auszahlung? Betrug, jedes Mal.

Keine Anbieter-Empfehlung. Für jeden Anfänger, der Bitcoin und Krypto entdeckt und dabei online neue Leute trifft.

In welcher Phase wärst du ausgestiegen? Schreib die Zahl in die Kommentare.

Schick das jemandem, der gerade auf Dating-Apps unterwegs ist.''')

# ---------- Beitrag 38: Statement-Karussell (Wirbt ein bekanntes Gesicht, kaufe ich keinen Cent; Influencer-Coin 5.000 $, LIBRA laut Nansen) ----------
Q_NANSEN = 'Quelle: Nansen Research, Februar 2025 (Wallets mit über 1.000 $ Gewinn oder Verlust)'
POSTS['beitrag-38'] = dict(
    date='2026-11-04', fmt='Statement-Karussell', topic='Wirbt ein bekanntes Gesicht für einen Coin, kaufe ich keinen Cent (Influencer-Coin 5.000 $, LIBRA: 86 % der Käufer mit Verlust laut Nansen)',
    slides=[
        s_hook('STATEMENT', 'Wirbt ein bekanntes Gesicht für einen Coin, %s' % A('kaufe ich keinen Cent.'),
               sub='Für viele ist ein Promi der Beweis. Für mich ist er ein Warnsignal. So ein Coin hat mich 5.000 $ gekostet.',
               cue='Was mich 5.000 $ gekostet hat &#8594;', size=''),
        s_proof('MEIN BELEG', 'Ein Influencer-Coin. Das Gesicht kannte ich. Den Coin kaum.',
                big='5.000 $', big_sub='hab ich in diesen Coin gesteckt. Das Geld ist weg.',
                cue='Dann kam der Coin mit dem Präsidenten &#8594;'),
        s_proof('KEIN EINZELFALL', 'LIBRA wurde durch einen Post des Präsidenten von Argentinien bekannt.',
                big='86 %', big_sub='der Käufer verkauften mit Verlust. Zusammen rund 251 Mio. $.',
                src=Q_NANSEN, cue='Warum das Gesicht dich blind macht &#8594;'),
        s_point('WARUM', 'Das Gesicht leiht dir Vertrauen. %s' % A('Das Wissen fehlt trotzdem.'),
                ['Du kaufst, weil du die Person kennst. Den Coin kennst du kaum.',
                 D('Wer hat ihn gebaut? Wer hält wie viel? Das zeigt dir kein Gesicht.')],
                cue='Heißt das, jeder Promi lügt? &#8594;'),
        s_point('FAIR BLEIBEN', 'Will jeder Promi dein Geld? %s' % A('Nein.'),
                ['Viele wissen selbst kaum, wofür sie werben.',
                 D('Für dein Geld ist das egal. Ein Gesicht ersetzt kein Verstehen.')],
                cue='Worauf ich statt des Gesichts schaue &#8594;'),
        s_point('MEINE REGEL', 'Ich schaue auf den Coin, %s' % A('nie auf das Gesicht.'),
                ['Wer hat ihn gebaut, und wer antwortet auf Fragen? Kann ich ihn in zwei Sätzen erklären?',
                 D('Bleibt eine Antwort aus, bleibt mein Geld, wo es ist.')],
                cue='Dein Merkzettel zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Bevor dich ein Gesicht überzeugt, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Ein bekanntes Gesicht ist kein Beleg.',
            'Wer hat den Coin gebaut? Ohne Antwort kein Kauf.',
            'Kannst du ihn in zwei Sätzen erklären?',
            'Eile und Hype im Feed heißen: warten.',
        ], 'Schick das jemandem, der gerade einen Promi-Coin kaufen will.'),
    ],
    alts=['Statement: Wirbt ein bekanntes Gesicht für einen Coin, kaufe ich keinen Cent. Für viele ist ein Promi der Beweis, für mich ein Warnsignal. So ein Coin hat mich 5.000 Dollar gekostet',
          'Mein Beleg: Ein Influencer-Coin. Das Gesicht kannte ich, den Coin kaum. 5.000 Dollar hab ich in diesen Coin gesteckt, das Geld ist weg',
          'Kein Einzelfall: LIBRA wurde durch einen Post des Präsidenten von Argentinien bekannt. 86 Prozent der Käufer verkauften mit Verlust, zusammen rund 251 Millionen Dollar. Quelle: Nansen Research, Februar 2025',
          'Warum: Das Gesicht leiht dir Vertrauen, das Wissen fehlt trotzdem. Wer hat den Coin gebaut, wer hält wie viel? Das zeigt dir kein Gesicht',
          'Fair bleiben: Will jeder Promi dein Geld? Nein. Viele wissen selbst kaum, wofür sie werben. Für dein Geld ist das egal, ein Gesicht ersetzt kein Verstehen',
          'Meine Regel: Ich schaue auf den Coin, nie auf das Gesicht. Wer hat ihn gebaut, wer antwortet auf Fragen, kann ich ihn in zwei Sätzen erklären? Bleibt eine Antwort aus, bleibt mein Geld, wo es ist',
          'Merkzettel, bevor dich ein Gesicht überzeugt: ein bekanntes Gesicht ist kein Beleg; wer hat den Coin gebaut, ohne Antwort kein Kauf; kannst du ihn in zwei Sätzen erklären; Eile und Hype im Feed heißen warten. Schick das jemandem, der gerade einen Promi-Coin kaufen will'],
    caption='''Ein bekanntes Gesicht hat mich 5.000 $ gekostet. Seitdem ist es für mich ein Warnsignal.

Damals hab ich 5.000 $ in einen Influencer-Coin gesteckt. Das Gesicht kannte ich. Den Coin kannte ich kaum. Das Geld ist weg.

Kein Einzelfall:
– LIBRA wurde durch einen Post des Präsidenten von Argentinien bekannt.
– 86 % der Käufer verkauften mit Verlust, zusammen rund 251 Mio. $ (Quelle: Nansen Research, Februar 2025; gezählt wurden Wallets mit über 1.000 $ Gewinn oder Verlust).

Warum das Gesicht so gefährlich ist:
– Es leiht dir Vertrauen. Das Wissen über den Coin fehlt trotzdem.
– Wer ihn gebaut hat und wer wie viel hält, zeigt dir kein Gesicht.

Will jeder Promi dein Geld? Nein. Viele wissen selbst kaum, wofür sie werben. Für dein Geld ist das egal. Ein Gesicht ersetzt kein Verstehen.

Dein Merkzettel:
– Ein bekanntes Gesicht ist kein Beleg.
– Wer hat den Coin gebaut? Ohne Antwort kein Kauf.
– Kannst du ihn in zwei Sätzen erklären?
– Eile und Hype im Feed heißen: warten.

Keine Coin-Empfehlung, keine Kursprognose. Nur mein Lehrgeld gegen Betrug mit Promi-Coins, für jeden Anfänger, der Bitcoin, Krypto und die erste Börse gerade entdeckt.

Hast du schon mal einen Coin gekauft, weil ein bekanntes Gesicht dafür warb? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, der gerade einen Promi-Coin kaufen will.''')

# ---------- Beitrag 39: Gegenueberstellung (Fall Lena: Hilfe in der Krypto-Gruppe, falscher Support, rund 1.000 €; Was er schreibt vs. was es heisst) ----------
Q_MIMIKAMA = 'Quelle: Mimikama, „Telegram-Betrug erkennen“'
POSTS['beitrag-39'] = dict(
    date='2026-11-05', fmt='Gegenüberstellung', topic='Fall Lena: In der Krypto-Gruppe um Hilfe gebeten, der falsche „Support“ kostete rund 1.000 €; was er schreibt vs. was es heißt (Mimikama)',
    slides=[
        s_vs('ECHTER FALL · NAME GEÄNDERT', 'Lena bat eine Krypto-Gruppe um Hilfe. Kosten: %s' % A('rund 1.000 €.'),
             'ER SCHREIBT', ['„Schicken Sie mir einen Screenshot …“', '„Die Münze steigt jetzt …“', '„… unsere Dapp senden …“', '„Sie werden sicherlich Ihr gesamtes Geld zurückbekommen.“'],
             'DAS HEISST', ['Er sieht, was du hast', 'Eile soll dich blind machen', 'Ein fremder Link greift nach deiner Wallet', 'Wer alles verspricht, will mehr'],
             'Schick das jemandem, der in Krypto-Gruppen um Hilfe fragt.', src=Q_MIMIKAMA),
    ],
    alts=['Gegenüberstellung, echter Fall, Name geändert: Lena bat eine Krypto-Gruppe um Hilfe. Kosten: rund 1.000 Euro. Der falsche Support schreibt: Schicken Sie mir einen Screenshot; die Münze steigt jetzt; unsere Dapp senden; Sie werden sicherlich Ihr gesamtes Geld zurückbekommen. Das heißt: Er sieht, was du hast; Eile soll dich blind machen; ein fremder Link greift nach deiner Wallet; wer alles verspricht, will mehr. Quelle: Mimikama, Telegram-Betrug erkennen. Schick das jemandem, der in Krypto-Gruppen um Hilfe fragt'],
    caption='''Sie wollte Hilfe. Sie bekam einen „Support“, der freundlich war bis zum Schluss.

Echter Fall aus meiner Community, Name geändert, veröffentlicht mit Zustimmung: Lena bat in einer Krypto-Gruppe um Hilfe. Ein falscher „Community Support“ meldete sich. Sie folgte seinen Anweisungen. Währenddessen wurde ihre Wallet leergeräumt. In wenigen Wochen waren rund 1.000 € aus zwei Wallets weg.

Was der „Support“ ihr schrieb, und was es heißt:
– „Schicken Sie mir einen Screenshot … damit ich sehen kann.“ Er will sehen, was in deiner Wallet liegt.
– „Die Münze steigt jetzt, also ist es zu Ihrem eigenen Vorteil …“ Eile mit dem Kurs ist Druck, keine Hilfe.
– „… damit ich Ihnen unsere Dapp senden kann, um die Wallet vor unbekannten internen Hacks zu schützen.“ Ein fremder Link, über den du deine Wallet verbinden sollst.
– „Sie werden sicherlich Ihr gesamtes Geld zurückbekommen.“ Wer dir alles zurück verspricht, will meist mehr.

Lena schrieb mir: „Mir schreibt unter Deinem Namen jemand und bedrängt mich.“ Sie hat den „Support“ blockiert und sich Hilfe vor Ort gesucht.

Behauptet jemand, Admin, Support oder ein Unternehmen zu sein, geh selbst auf die offizielle Seite und nimm dort Kontakt auf (Quelle: Mimikama, „Telegram-Betrug erkennen“). Nie über einen Link aus dem Chat.

Keine Anbieter-Empfehlung. Nur ein echter Fall, damit du Betrug in Krypto-Gruppen erkennst, bevor deine Wallet leer ist. Für jeden Anfänger, der mit Bitcoin, Wallet und Börse gerade anfängt.

Welcher der 4 Sätze hätte dich am ehesten überzeugt? Schreib die Zahl in die Kommentare.

Schick das jemandem, der in Krypto-Gruppen um Hilfe fragt.''')

# ---------- Beitrag 40: Nischenmythos (Wallet verifizieren ist wie Ausweis zeigen; AML-Supporter, vier Wallets leer) ----------
Q_TOFR = 'Quelle: Börse Stuttgart Digital Exchange, „Was bedeutet die Transfer of Funds Regulation?“'
Q_SEED = 'Quelle: boerse.de, Börsenlexikon „Seed Phrase“'
POSTS['beitrag-40'] = dict(
    date='2026-11-06', fmt='Nischenmythos entlarven', topic='Mythos: „Wallet verifizieren ist wie Ausweis zeigen“ (Fall Elena, Markus, Leon, Sabine: falscher AML-Supporter, 4 von 4 gaben die Seed-Phrase; Travel Rule echt, Prüfung ohne Wörter)',
    slides=[
        s_hook('MYTHOS', '„Wallet verifizieren ist wie %s“' % A('Ausweis zeigen.'),
               sub='4 Menschen aus meiner Community haben das geglaubt. Danach waren 4 Wallets leer. Wo der Unterschied liegt.',
               cue='Was die vier geschrieben bekamen &#8594;'),
        s_proof('ECHTE FÄLLE · NAMEN GEÄNDERT', 'Eine Nachricht. Vier leere Wallets.',
                big='4 von 4', big_sub='gaben einem „AML-Supporter“ ihre Seed-Phrase. Er schrieb: Wegen neuer Geldwäscheregeln müsst ihr eure Wallet verifizieren.',
                ps=[D('Elena, Markus, Leon und Sabine. Danach war das Geld weg.')],
                cue='Warum die Nachricht so echt klang &#8594;'),
        s_point('WARUM ES ECHT KLINGT', 'Die Regeln gibt es %s' % A('wirklich.'),
                ['Seit dem 30.12.2024 gilt in der EU die Travel Rule. Bei Transfers ab 1.000 € an oder von einer eigenen Wallet will die Börse einen Nachweis, dass sie dir gehört.',
                 D('Der Betrüger leiht sich ein echtes Gesetz.')],
                src=Q_TOFR, size='m', cue='Der Unterschied, der alles entscheidet &#8594;'),
        s_point('DIE WAHRHEIT', 'Dein Ausweis zeigt, wer du bist. Deine 12 Wörter %s' % A('sind dein Geld.'),
                ['Wer deinen Ausweis sieht, kennt deinen Namen.',
                 D('Wer deine 12 Wörter hat, braucht kein Handy und keine PIN. Er hat die Wallet.')],
                size='m', cue='So sieht eine echte Prüfung aus &#8594;'),
        s_point('ECHTE PRÜFUNG', 'Eine echte Prüfung braucht %s' % A('deine Wörter nie.'),
                ['Sie kommt im Konto deiner Börse, in der App, die du selbst öffnest. Der Nachweis läuft zum Beispiel über einen kleinen Testbetrag.',
                 D('Seriöse Anbieter brauchen die Seed-Phrase nie, um eine Wallet zu prüfen.')],
                src='%s; %s' % (Q_TOFR, Q_SEED.replace('Quelle: ', '')), size='m', cue='Dein Test in 5 Sekunden &#8594;'),
        s_memo('ZUM SPEICHERN', 'Prüfung oder %s' % A('Raub?'), 'Dein Merkzettel', [
            'Ausweis hochladen in deiner Börsen-App: normal.',
            'Privatnachricht von einem „Supporter“: kein Support.',
            'Neue Gesetze als Grund? Prüfe in der App, nie im Chat.',
            'Deine 12 Wörter in Chat oder Formular: nie.',
        ], 'Schick das jemandem, der gerade seine erste Wallet eingerichtet hat.'),
    ],
    alts=['Mythos: Wallet verifizieren ist wie Ausweis zeigen. 4 Menschen aus meiner Community haben das geglaubt, danach waren 4 Wallets leer. Wo der Unterschied liegt',
          'Echte Fälle, Namen geändert: Eine Nachricht, vier leere Wallets. 4 von 4 gaben einem AML-Supporter ihre Seed-Phrase, wegen angeblich neuer Geldwäscheregeln. Elena, Markus, Leon und Sabine, danach war das Geld weg',
          'Warum es echt klingt: Die Regeln gibt es wirklich. Seit dem 30.12.2024 gilt in der EU die Travel Rule, bei Transfers ab 1.000 Euro will die Börse einen Nachweis, dass die eigene Wallet dir gehört. Der Betrüger leiht sich ein echtes Gesetz. Quelle: Börse Stuttgart Digital Exchange',
          'Die Wahrheit: Dein Ausweis zeigt, wer du bist. Deine 12 Wörter sind dein Geld. Wer sie hat, braucht kein Handy und keine PIN, er hat die Wallet',
          'Echte Prüfung: Sie braucht deine Wörter nie. Sie kommt im Konto deiner Börse, der Nachweis läuft zum Beispiel über einen kleinen Testbetrag. Seriöse Anbieter brauchen die Seed-Phrase nie. Quelle: Börse Stuttgart Digital Exchange, boerse.de',
          'Merkzettel, Prüfung oder Raub: Ausweis hochladen in deiner Börsen-App ist normal; Privatnachricht von einem Supporter ist kein Support; neue Gesetze als Grund, prüfe in der App, nie im Chat; deine 12 Wörter in Chat oder Formular: nie. Schick das jemandem, der gerade seine erste Wallet eingerichtet hat'],
    caption='''Ein Gesetz gibt es wirklich. Die Nachricht dazu war trotzdem Betrug.

Der Mythos: „Wallet verifizieren ist wie Ausweis zeigen.“ Klingt harmlos. Bei deiner Börse lädst du ja auch deinen Ausweis hoch.

Echte Fälle aus meiner Community, Namen geändert, veröffentlicht mit Zustimmung: Elena, Markus, Leon und Sabine bekamen eine Nachricht von einem angeblichen „AML-Supporter“. AML steht für Anti-Geldwäsche. Wegen neuer Geldwäscheregeln müssten sie ihre Wallet aktualisieren und verifizieren. Dafür wollte er ihre Seed-Phrase. Alle vier haben sie herausgegeben. Danach war das Geld weg.

Warum die Nachricht so echt klang:
– Seit dem 30.12.2024 gilt in der EU die Travel Rule. Bei Transfers ab 1.000 € an oder von einer eigenen Wallet will die Börse einen Nachweis, dass die Wallet dir gehört (Quelle: Börse Stuttgart Digital Exchange, „Was bedeutet die Transfer of Funds Regulation?“).
– Der Betrüger leiht sich ein echtes Gesetz.

Der Unterschied:
– Dein Ausweis zeigt, wer du bist.
– Deine 12 Wörter sind dein Geld. Wer sie hat, braucht kein Handy und keine PIN. Er hat die Wallet.

So sieht eine echte Prüfung aus:
– Sie kommt im Konto deiner Börse, in der App, die du selbst öffnest.
– Der Nachweis läuft zum Beispiel über einen kleinen Testbetrag.
– Seriöse Anbieter brauchen die Seed-Phrase nie, um eine Wallet zu prüfen (Quelle: boerse.de, Börsenlexikon „Seed Phrase“).

Dein Merkzettel:
– Ausweis hochladen in deiner Börsen-App: normal.
– Privatnachricht von einem „Supporter“: kein Support.
– Neue Gesetze als Grund? Prüfe in der App, nie im Chat.
– Deine 12 Wörter in Chat oder Formular: nie.

Keine Anbieter-Empfehlung. Nur echte Fälle, damit du Betrug rund um Wallet und Börse erkennst, bevor dein Bitcoin weg ist. Für jeden Krypto-Anfänger.

Hat dich schon mal jemand gebeten, deine Wallet zu „verifizieren“? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, der gerade seine erste Wallet eingerichtet hat.''')

# ---------- Beitrag 41: Erfolgsgeschichte (Geldentwertung: Venezuela, 14 Nullen; damals gekauft ohne zu verstehen, heute Alltag) ----------
Q_ORF = 'Quelle: ORF, „Venezuela streicht sechs Nullen aus seiner Währung“, 2021'
POSTS['beitrag-41'] = dict(
    date='2026-11-07', fmt='Erfolgsgeschichte', topic='Geldentwertung: Ich lebe, wo das Geld 14 Nullen verloren hat; damals gekauft ohne zu verstehen, heute ein einfaches System und Krypto im Alltag (ORF)',
    slides=[
        s_hook('ERFOLGSGESCHICHTE', 'Ich lebe, wo das Geld %s verloren hat. Krypto hat mich zuerst trotzdem Lehrgeld gekostet.' % A('14 Nullen'),
               sub='Damals und heute. Meine Geschichte aus Venezuela.', cue='Zuerst, was 14 Nullen bedeuten &#8594;', size=''),
        s_proof('WO ICH LEBE', 'Venezuela. Dreimal neue Scheine.',
                big='14 Nullen', big_sub='seit 2008 vom Bolívar gestrichen: 2008 drei, 2018 fünf, 2021 sechs. Aus einer Million wurde ein Bolívar.',
                src=Q_ORF, cue='Warum mich das allein nie geschützt hat &#8594;'),
        s_point('DAMALS', 'Ich hab Krypto gekauft, %s' % A('ohne zu verstehen, was ich kaufe.'),
                ['Ein Coin hier, eine App dort. Gekauft, weil es echt aussah.', D('Angst vor Geldentwertung ersetzt kein Verstehen. Ein Betrüger freut sich über beides.')],
                size='m', cue='Der Moment, an dem es kippte &#8594;'),
        s_point('DER WENDEPUNKT', 'Ich hab angefangen, %s' % A('selbst zu verstehen.'),
                ['Was kaufe ich? Wo liegt es? Wer hält den Schlüssel?', D('Schritt für Schritt. Daraus wurde ein einfaches, langfristiges System.')],
                size='m', cue='Wie es heute aussieht &#8594;'),
        s_point('HEUTE', 'Krypto ist hier Alltag. %s' % A('Für mich auch.'),
                ['Laut meiner Rechnung jedes Jahr ein fünfstelliger Krypto-Gewinn. Dazu über 250 Kunden.', D('Meine Zahl, kein Versprechen für dich.')],
                cue='Was das für dich heißt &#8594;'),
        s_point('FÜR DICH', 'Ich bin kein Genie.',
                ['Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.', D('Und du brauchst dafür keine 14 Nullen als Weckruf.')],
                cue='Dein Merkzettel gegen die Eile &#8594;'),
        s_memo('ZUM SPEICHERN', 'Geld schützen, %s' % A('ohne Eile.'), 'Dein Merkzettel', [
            'Geldentwertung ist ein Grund zu verstehen. Nie ein Grund zur Eile.',
            'Kauf nur, was du in zwei Sätzen erklären kannst.',
            'Feste Rendite „gegen die Inflation“? Warnsignal.',
            'Einfach und langfristig statt Hype aus dem Feed.',
        ], 'Speichere dir das, bevor die Angst ums Ersparte für dich kauft.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['Erfolgsgeschichte: Ich lebe, wo das Geld 14 Nullen verloren hat. Krypto hat mich zuerst trotzdem Lehrgeld gekostet. Damals und heute, meine Geschichte aus Venezuela',
          'Wo ich lebe: Venezuela, dreimal neue Scheine. 14 Nullen seit 2008 vom Bolívar gestrichen, 2008 drei, 2018 fünf, 2021 sechs. Aus einer Million wurde ein Bolívar. Quelle: ORF',
          'Damals: Ich hab Krypto gekauft, ohne zu verstehen, was ich kaufe. Gekauft, weil es echt aussah. Angst vor Geldentwertung ersetzt kein Verstehen',
          'Der Wendepunkt: Ich hab angefangen, selbst zu verstehen. Was kaufe ich, wo liegt es, wer hält den Schlüssel. Daraus wurde ein einfaches, langfristiges System',
          'Heute: Krypto ist hier Alltag, für mich auch. Laut meiner Rechnung jedes Jahr ein fünfstelliger Krypto-Gewinn, dazu über 250 Kunden. Meine Zahl, kein Versprechen für dich',
          'Für dich: Ich bin kein Genie. Wenn ich das nach 70.000 Dollar Verlust geschafft habe, schaffst du den sicheren Einstieg auch. Du brauchst dafür keine 14 Nullen als Weckruf',
          'Merkzettel, Geld schützen ohne Eile: Geldentwertung ist ein Grund zu verstehen, nie ein Grund zur Eile; kauf nur, was du in zwei Sätzen erklären kannst; feste Rendite gegen die Inflation ist ein Warnsignal; einfach und langfristig statt Hype aus dem Feed. Speichere dir das',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Aus einer Million wurde ein Bolívar. Hier wohne ich.

Venezuela hat seit 2008 vom Bolívar 14 Nullen gestrichen: 2008 drei, 2018 fünf, 2021 sechs (Quelle: ORF, „Venezuela streicht sechs Nullen aus seiner Währung“, 2021). Krypto ist hier Alltag.

Damals:
– Ich hab Krypto gekauft, ohne zu verstehen, was ich kaufe.
– Ein Coin hier, eine App dort. Gekauft, weil es echt aussah.
– Angst vor Geldentwertung ersetzt kein Verstehen. Ein Betrüger freut sich über beides.

Der Wendepunkt:
– Ich hab angefangen, Schritt für Schritt selbst zu verstehen, was ich kaufe.
– Was kaufe ich? Wo liegt es? Wer hält den Schlüssel der Wallet?
– Daraus wurde ein einfaches, langfristiges System.

Heute mache ich laut meiner eigenen Rechnung jedes Jahr einen fünfstelligen Krypto-Gewinn. Dazu über 250 Kunden. Meine Zahl, kein Versprechen für dich.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch. Und du brauchst dafür keine 14 Nullen als Weckruf.

Dein Merkzettel:
– Geldentwertung ist ein Grund zu verstehen. Nie ein Grund zur Eile.
– Kauf nur, was du in zwei Sätzen erklären kannst.
– Feste Rendite „gegen die Inflation“? Warnsignal für Betrug.
– Einfach und langfristig statt Hype aus dem Feed.

Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für alle Krypto-Anfänger, die ihr Erspartes schützen wollen und vor dem ersten Bitcoin an der Börse oder in der Wallet stehen.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 42: Visueller Post (Hype-Bingo: 9 Saetze aus dem Feed) ----------
POSTS['beitrag-42'] = dict(
    date='2026-11-08', fmt='Visueller Post', topic='Hype-Bingo: Bei diesen 9 Sätzen aus dem Feed kaufe ich keinen Cent (Gier und Informationsflut, Influencer-Coin 5.000 $)',
    slides=[
        s_bingo('HYPE-BINGO', 'Bei diesen 9 Sätzen kaufe ich %s' % A('keinen Cent.'),
                'Ein Coin aus dem Feed kostete mich 5.000 $.', [
                    '„Der nächste 100x-Coin“',
                    '„Nur heute zum Startpreis“',
                    '„Wer jetzt zögert, bereut es“',
                    '„Ein bekanntes Gesicht ist dabei“',
                    '„Alle in der Gruppe sind schon drin“',
                    '„Das Team bleibt lieber anonym“',
                    '„Link per Privatnachricht“',
                    '„Früh rein, bevor ihn jede Börse hat“',
                    '„Schau dir diesen Chart an“',
                ], 4, 'Speichere dir das für den nächsten Hype.'),
    ],
    alts=['Hype-Bingo: Bei diesen 9 Sätzen kaufe ich keinen Cent. Ein Coin aus dem Feed kostete mich 5.000 Dollar. Felder: Der nächste 100x-Coin; Nur heute zum Startpreis; Wer jetzt zögert, bereut es; Ein bekanntes Gesicht ist dabei; in der Mitte: Alle in der Gruppe sind schon drin; Das Team bleibt lieber anonym; Link per Privatnachricht; Früh rein, bevor ihn jede Börse hat; Schau dir diesen Chart an. Speichere dir das für den nächsten Hype'],
    caption='''Dein Feed will, dass du schneller kaufst, als du denkst.

Ich kenne das. Ich hab 5.000 $ in einen Influencer-Coin gesteckt. Gesehen im Feed, gekauft aus dem Bauch. Verstanden hab ich ihn nie. Das Geld ist weg.

Heute spiele ich Bingo, bevor ich irgendwas kaufe. Die 9 Felder:
– „Der nächste 100x-Coin“
– „Nur heute zum Startpreis“
– „Wer jetzt zögert, bereut es“
– „Ein bekanntes Gesicht ist dabei“
– „Alle in der Gruppe sind schon drin“
– „Das Team bleibt lieber anonym“
– „Link per Privatnachricht“
– „Früh rein, bevor ihn jede Börse hat“
– „Schau dir diesen Chart an“

Was die Sätze gemeinsam haben:
– Sie machen Eile. Eile ersetzt Verstehen.
– Sie zeigen auf andere. Was andere kaufen, beweist null über deinen Coin.
– Keiner davon erklärt, was du da eigentlich kaufst.

Meine Regel seitdem: Kann ich einen Coin in zwei Sätzen erklären? Wenn nein, bleibt mein Geld, wo es ist.

Keine Coin-Empfehlung, keine Kursprognose. Nur mein Filter gegen Hype und Betrug, für jeden Anfänger, der Bitcoin, Krypto, Wallet und Börse gerade entdeckt.

Wie viele Felder hast du schon in deinem Feed gesehen? Schreib die Zahl in die Kommentare.

Speichere dir das für den nächsten Hype.''')

# ---------- Beitrag 43: Frage an die Zielgruppe (feste Rendite, Cloud-Mining 4.000 bis 5.000 $) ----------
POSTS['beitrag-43'] = dict(
    date='2026-11-09', fmt='Frage an die Zielgruppe', topic='Hand aufs Herz: Hat dir schon mal jemand eine feste Rendite versprochen? (Cloud-Mining mit festen Renditen, 4.000 bis 5.000 $)',
    slides=[
        s_question('FRAGE AN DICH', 'Hand aufs Herz', 'Hat dir schon mal jemand eine %s versprochen?' % A('feste Rendite'),
                   'Ich fange an: Ja. Und ich hab Ja gesagt.',
                   'Schick das jemandem, dem gerade eine feste Rendite versprochen wird.',
                   pre='4.000 bis 5.000 $ hab ich in ein Cloud-Mining mit festen Renditen gesteckt.'),
    ],
    alts=['Hand aufs Herz: 4.000 bis 5.000 Dollar hab ich in ein Cloud-Mining mit festen Renditen gesteckt. Hat dir schon mal jemand eine feste Rendite versprochen? Ich fange an: Ja, und ich hab Ja gesagt. Schick das jemandem, dem gerade eine feste Rendite versprochen wird'],
    caption='''Eine feste Zahl pro Monat. Für mich klang das nach Sicherheit.

Ich hab 4.000 bis 5.000 $ in ein Cloud-Mining mit festen Renditen gesteckt. Ich hab auf die versprochene Zahl geschaut, statt zu verstehen, was dahintersteckt.

Heute sehe ich das so:
– Krypto schwankt. Wer dir trotzdem eine feste Rendite verspricht, verspricht etwas, das der Markt selbst nie hält.
– Eine Zahl im Dashboard ist kein Geld. Geld ist, was auf deinem Konto oder in deiner Wallet ankommt.
– Je sicherer ein Versprechen klingt, desto genauer schaue ich hin.

Keine Anbieter-Empfehlung, keine Gewinnzusage. Nur mein Lehrgeld gegen Betrug mit festen Renditen, für jeden Anfänger, der mit Bitcoin, Krypto und der ersten Börse anfängt.

Ich will wissen, wie oft dir das begegnet. Hat dir schon mal jemand eine feste Rendite versprochen? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, dem gerade eine feste Rendite versprochen wird.''')

# ---------- Beitrag 44: Schritt-fuer-Schritt (Bestaetigungssuche: 4 Fragen an mich selbst statt ein Ja von Fremden) ----------
POSTS['beitrag-44'] = dict(
    date='2026-11-10', fmt='Schritt-für-Schritt-Anleitung', topic='Bestätigungssuche: Statt Fremde nach einem Ja zu fragen, stelle ich mir vor jedem Kauf 4 Fragen selbst (mein System als Fragen, 70.000 $ Lehrgeld)',
    slides=[
        s_hook('SCHRITT FÜR SCHRITT', 'Nach 70.000 $ Lehrgeld frage ich vor einem Kauf keinen Fremden mehr. Ich stelle mir %s' % A('4 Fragen selbst.'),
               sub='Mein System in 4 Schritten, als Fragen. Grob, die Tiefe im Training.', cue='Zuerst, wie ich vorher entschieden hab &#8594;', size=''),
        s_point('DAMALS', 'Ich hab lange %s gesucht.' % A('Bestätigung'),
                ['Ich wollte, dass andere mir sagen: So ist es richtig.', D('Jedes Ja fühlte sich sicher an. Verstanden hatte ich dadurch null.')],
                cue='Frage 1 ersetzt das erste Ja &#8594;'),
        s_point('FRAGE 1 VON 4', 'Kann ich es in zwei Sätzen erklären?',
                ['Statt in der Gruppe zu fragen: „Ist der Coin gut?“', D('Bleibe ich stecken, bleibt das Geld, wo es ist.')],
                cue='Frage 2 schützt dich vor fremden Links &#8594;'),
        s_point('FRAGE 2 VON 4', 'Hab ich die Seite selbst gefunden?',
                ['Statt zu fragen: „Kennt jemand diese Plattform?“', D('Keine Links aus Nachrichten. Keine Plattformen von Fremden.')],
                cue='Frage 3 entscheidet, wem dein Geld gehört &#8594;'),
        s_point('FRAGE 3 VON 4', 'Wer hält den %s?' % A('Schlüssel'),
                ['Statt zu fragen: „Ist mein Geld da sicher?“', D('Was ich langfristig halte, liegt in meiner eigenen Wallet. Die Wörter dazu kennt nur ich.')],
                cue='Frage 4 beantwortest du an einem ruhigen Tag &#8594;'),
        s_point('FRAGE 4 VON 4', 'Was tue ich an einem roten Tag?',
                ['Statt zu fragen: „Soll ich jetzt verkaufen?“', D('Den Plan lege ich vorher fest. Am roten Tag gibt es keine neue Entscheidung.')],
                cue='Dein Merkzettel vor dem nächsten Kauf &#8594;'),
        s_memo('ZUM SPEICHERN', 'Vier Fragen, %s' % A('keine fremde Meinung.'), 'Dein Merkzettel', [
            'Kann ich es in zwei Sätzen erklären?',
            'Hab ich die Seite selbst gefunden?',
            'Wer hält den Schlüssel?',
            'Was tue ich an einem roten Tag?',
        ], 'Speichere dir das, bevor du in der nächsten Gruppe nach einem Ja fragst.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['Schritt für Schritt: Nach 70.000 Dollar Lehrgeld frage ich vor einem Kauf keinen Fremden mehr. Ich stelle mir 4 Fragen selbst. Mein System in 4 Schritten, als Fragen',
          'Damals: Ich hab lange Bestätigung gesucht. Jedes Ja von anderen fühlte sich sicher an, verstanden hatte ich dadurch null',
          'Frage 1 von 4: Kann ich es in zwei Sätzen erklären? Statt in der Gruppe zu fragen, ob der Coin gut ist. Bleibe ich stecken, bleibt das Geld, wo es ist',
          'Frage 2 von 4: Hab ich die Seite selbst gefunden? Statt zu fragen, ob jemand die Plattform kennt. Keine Links aus Nachrichten, keine Plattformen von Fremden',
          'Frage 3 von 4: Wer hält den Schlüssel? Statt zu fragen, ob mein Geld da sicher ist. Was ich langfristig halte, liegt in meiner eigenen Wallet, die Wörter kennt nur ich',
          'Frage 4 von 4: Was tue ich an einem roten Tag? Statt zu fragen, ob ich jetzt verkaufen soll. Der Plan steht vorher',
          'Merkzettel, vier Fragen, keine fremde Meinung: Kann ich es in zwei Sätzen erklären; hab ich die Seite selbst gefunden; wer hält den Schlüssel; was tue ich an einem roten Tag. Speichere dir das',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Ein Ja aus der Gruppe fühlt sich sicher an. Es ersetzt keine eigene Antwort.

Lange hab ich Bestätigung bei anderen gesucht. Ich wollte, dass mir jemand sagt: So ist es richtig. Jedes Ja fühlte sich gut an. Verstanden hatte ich dadurch null.

Der Wendepunkt: Ich hab Schritt für Schritt selbst verstanden, was ich kaufe. Daraus wurde ein einfaches, langfristiges System mit vier Schritten. Heute stelle ich mir vor jedem Kauf vier Fragen selbst, grob:

1. Kann ich es in zwei Sätzen erklären? Statt in einer Krypto-Gruppe zu fragen, ob der Coin gut ist. Bleibe ich stecken, bleibt das Geld, wo es ist.
2. Hab ich die Seite selbst gefunden? Statt zu fragen, ob jemand die Plattform kennt. Keine Links aus Nachrichten, keine Plattformen von Fremden.
3. Wer hält den Schlüssel? Statt zu fragen, ob mein Geld da sicher ist. Was ich langfristig halte, liegt in meiner eigenen Wallet. Die Wörter dazu kennt nur ich.
4. Was tue ich an einem roten Tag? Statt zu fragen, ob ich jetzt verkaufen soll. Den Plan lege ich vorher fest.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Keine Coin-Empfehlung, keine Anbieter-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der vor dem ersten Bitcoin an der Börse steht und sich vor Betrug schützen will, statt auf ein Ja von Fremden zu warten.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 45: FAQ beantworten („Bin ich als absoluter Anfänger richtig?“, BaFin-Umfrage laut t3n, Panikverkauf Ende 2024) ----------
Q_BAFIN = 'Quelle: BaFin-Umfrage, April 2026, laut t3n'
POSTS['beitrag-45'] = dict(
    date='2026-11-11', fmt='FAQ beantworten', topic='FAQ: „Bin ich als absoluter Anfänger richtig?“ (Krypto-Besitzer bei 31 % der Antworten falsch, über ein Drittel hält Bitcoin für stabil laut BaFin-Umfrage, Panikverkauf Ende 2024)',
    slides=[
        s_hook('FAQ', '„Bin ich als Anfänger hier richtig?“ Wer schon Krypto hat, lag bei %s Warum du kaum hinten liegst.' % A('31 % der Antworten falsch.'),
               sub='Was ich Anfängern darauf antworte.', cue='Zuerst die Umfrage hinter der Zahl &#8594;', size=''),
        s_proof('DER BELEG', 'Auch wer schon drin ist, rät oft.',
                big='31 %', big_sub='falsche Antworten bei Menschen, die schon Kryptowerte besitzen. 1.000 Befragte, 16 Fragen zu Krypto.',
                src=Q_BAFIN, cue='Der teuerste Irrtum aus der Umfrage &#8594;'),
        s_point('DER IRRTUM', 'Über ein Drittel der Krypto-Anleger hält den Bitcoin-Kurs für %s' % A('stabil.'),
                ['Er schwankt. Mal kräftig, mal über Monate.', D('Wer mit einem ruhigen Kurs rechnet, hat für rote Tage keinen Plan.')],
                src=Q_BAFIN, size='m', cue='Genau das hat mich alle Bitcoin gekostet &#8594;'),
        s_point('MEIN FALL', 'Ende 2024 hab ich %s' % A('alle Bitcoin in Panik verkauft.'),
                ['Ich war drin. Ich fühlte mich sicher.', D('Mir fehlte ein Plan für rote Tage. Entschieden hat die Angst.')],
                size='m', cue='Darum hast du als Anfänger einen Vorteil &#8594;'),
        s_point('MEINE ANTWORT', 'Du weißt, dass du wenig weißt. %s' % A('Das schützt dich.'),
                ['Wer glaubt, er kennt sich aus, fragt seltener nach.', D('Als Anfänger prüfst du jeden Schritt. Genau so hab ich mein System gebaut: Schritt für Schritt.')],
                size='m', cue='Was du vor dem ersten Kauf brauchst &#8594;'),
        s_point('WAS DU BRAUCHST', 'Kein Vorwissen. %s' % A('Drei Antworten vor dem ersten Kauf.'),
                ['Was kaufe ich? Wo liegt es? Wer hält den Schlüssel?', D('Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.')],
                size='m', cue='Die Antwort in 4 Zeilen zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Anfänger? %s' % A('Du bist richtig.'), 'Dein Merkzettel', [
            'Wer schon Krypto hat, lag bei 31 % der Antworten falsch.',
            'Bitcoin schwankt. Der Plan für rote Tage steht vor dem Kauf.',
            'Drei Antworten vor dem ersten Kauf: Was? Wo? Wer hält den Schlüssel?',
            'Wer weiß, dass er Anfänger ist, prüft genauer.',
        ], 'Speichere dir das für deinen ersten Kauf.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['FAQ: Bin ich als Anfänger hier richtig? Wer schon Krypto hat, lag bei 31 Prozent der Antworten falsch. Warum du kaum hinten liegst',
          'Der Beleg: 31 Prozent falsche Antworten bei Menschen, die schon Kryptowerte besitzen. 1.000 Befragte, 16 Fragen zu Krypto. Quelle: BaFin-Umfrage, April 2026, laut t3n',
          'Der Irrtum: Über ein Drittel der Krypto-Anleger hält den Bitcoin-Kurs für stabil. Er schwankt. Wer mit einem ruhigen Kurs rechnet, hat für rote Tage keinen Plan. Quelle: BaFin-Umfrage laut t3n',
          'Mein Fall: Ende 2024 hab ich alle Bitcoin in Panik verkauft. Ich fühlte mich sicher, mir fehlte ein Plan für rote Tage',
          'Meine Antwort: Du weißt, dass du wenig weißt, das schützt dich. Als Anfänger prüfst du jeden Schritt',
          'Was du brauchst: kein Vorwissen, drei Antworten vor dem ersten Kauf. Was kaufe ich, wo liegt es, wer hält den Schlüssel. Ich bin kein Genie, wenn ich das nach 70.000 Dollar Verlust geschafft habe, schaffst du den sicheren Einstieg auch',
          'Merkzettel, Anfänger, du bist richtig: wer schon Krypto hat, lag bei 31 Prozent der Antworten falsch; Bitcoin schwankt, der Plan für rote Tage steht vor dem Kauf; drei Antworten vor dem ersten Kauf; wer weiß, dass er Anfänger ist, prüft genauer. Speichere dir das für deinen ersten Kauf',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''„Ich versteh davon fast null. Bin ich hier überhaupt richtig?“ Diese Frage bekomme ich von Krypto-Anfängern fast jede Woche.

Zuerst die Zahl: Die BaFin hat im April 2026 1.000 Menschen 16 Fragen zu Kryptowerten gestellt. Wer selbst schon Kryptowerte besitzt, lag bei 31 % der Antworten falsch. Über ein Drittel der Krypto-Anleger hielt den Bitcoin-Kurs für stabil (Quelle: BaFin-Umfrage, April 2026, laut t3n).

Dann mein Fall: Ich war drin und fühlte mich sicher. Ende 2024 hab ich alle Bitcoin in Panik verkauft. Mir fehlte ein Plan für rote Tage. Entschieden hat die Angst.

Was ich Anfängern heute antworte:
– Du weißt, dass du wenig weißt. Das schützt dich. Wer glaubt, er kennt sich aus, fragt seltener nach.
– Vorwissen brauchst du keins. Du brauchst drei Antworten vor dem ersten Kauf: Was kaufe ich? Wo liegt es, an der Börse oder in der eigenen Wallet? Wer hält den Schlüssel?
– Bitcoin schwankt. Den Plan für rote Tage legst du vor dem Kauf fest, statt mittendrin.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der sich vor Betrug schützen und Bitcoin erst verstehen will, bevor Geld fließt.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 46: Aufzaehlung (4 Momente, in denen jemand deine 12 Woerter will; Anruf zum Synchronisieren) ----------
Q_BLEEP = 'Quelle: BleepingComputer, 14.02.2026; BACS laut Netzwoche, 19.08.2026'
Q_VZH = 'Quelle: Verbraucherzentrale Hessen, 19.08.2026'
POSTS['beitrag-46'] = dict(
    date='2026-11-12', fmt='Aufzählung', topic='Seed-Phrase: 4 Momente, in denen jemand deine 12 Wörter will (Anruf zum „Synchronisieren“ mit erfundenen Wörtern, Briefe mit QR-Code laut BleepingComputer und BACS, Fake-Apps laut Kaspersky, Recovery Scam)',
    slides=[
        s_hook('AUFZÄHLUNG', '12 Wörter entscheiden, ob deine Bitcoin weg sind. %s' % A('In diesen 4 Momenten will sie jemand von dir.'),
               sub='Keiner davon sieht nach Betrug aus.', cue='Zuerst der Anruf, den ich bekam &#8594;', size=''),
        s_proof('MEIN FALL', 'Er wollte meine Wörter. %s' % A('Er bekam 12 erfundene.'),
                quote='„Ihre Wallet muss synchronisiert werden. Dafür brauche ich Ihre 12 Wörter.“',
                quote_from='Anrufer aus der Community eines Mining-Anbieters. Nachgestellt, so lief es.',
                ps=[D('Ich las ihm 12 ausgedachte Wörter vor. Dann war die Freundlichkeit weg. Er rastete aus.')],
                cue='Moment 1 klingt genau so &#8594;'),
        s_point('MOMENT 1', 'Ein „Support“ meldet sich %s' % A('von selbst.'),
                ['Anruf, Chat, Privatnachricht. Er will „synchronisieren“, „prüfen“ oder „sichern“.', D('Kein echter Support, keine Börse, kein Hersteller und keine Behörde fragt je nach deinen Wörtern.')],
                src='Quelle: BACS, Bundesamt für Cybersicherheit der Schweiz, laut Netzwoche', size='m', cue='Moment 2 kommt mit der Post &#8594;'),
        s_point('MOMENT 2', 'Ein Brief mit %s' % A('QR-Code und Frist.'),
                ['Februar 2026: ein „Authentication Check“ für Hardware-Wallets. August 2026: ein „Sicherheits-Update“ gegen Quantencomputer.', D('Der Code führt auf eine nachgebaute Seite. Sie fragt nach den Wörtern.')],
                src=Q_BLEEP, size='m', cue='Moment 3 lädst du dir selbst aufs Handy &#8594;'),
        s_point('MOMENT 3', 'Eine Wallet-App, die %s' % A('echt aussieht.'),
                ['26 gefälschte Wallet-Apps fand Kaspersky im App Store von Apple, mit Namen und Logos bekannter Wallets.', D('Die echte Ledger-App fragt nie nach den Wörtern. Die gefälschte schon.')],
                src=Q_KASP, size='m', cue='Moment 4 trifft dich, wenn schon Geld weg ist &#8594;'),
        s_point('MOMENT 4', 'Ein Helfer, der %s' % A('dein Geld gefunden haben will.'),
                ['Nach einem Verlust melden sich angebliche Bankmitarbeiter oder Behörden. Das Geld sei wieder da.', D('Recovery Scam heißt das. Wer deine Wörter oder Vorkasse will, holt nur dein restliches Geld.')],
                src=Q_VZH, size='m', cue='Die 4 Momente als Test zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Deine 12 Wörter %s' % A('gehören nur dir.'), 'Dein Merkzettel', [
            'Support meldet sich von selbst? Auflegen.',
            'Brief mit QR-Code und Frist? Nie scannen.',
            'App fragt beim Start nach den Wörtern? Löschen.',
            'Helfer will Wörter oder Vorkasse? Betrug.',
            'Die Wörter bleiben auf Papier. Nie in Chat, Formular oder Foto.',
        ], 'Speichere dir das, bevor jemand nach deinen 12 Wörtern fragt.'),
    ],
    alts=['Aufzählung: 12 Wörter entscheiden, ob deine Bitcoin weg sind. In diesen 4 Momenten will sie jemand von dir. Keiner davon sieht nach Betrug aus',
          'Mein Fall, nachgestellt: Ein Anrufer aus der Community eines Mining-Anbieters sagt, die Wallet müsse synchronisiert werden, dafür brauche er die 12 Wörter. Chris las ihm 12 ausgedachte Wörter vor, der Anrufer rastete aus',
          'Moment 1: Ein Support meldet sich von selbst, per Anruf, Chat oder Privatnachricht. Kein echter Support, keine Börse, kein Hersteller und keine Behörde fragt je nach deinen Wörtern. Quelle: BACS laut Netzwoche',
          'Moment 2: Ein Brief mit QR-Code und Frist, im Februar 2026 ein Authentication Check für Hardware-Wallets, im August 2026 ein Sicherheits-Update gegen Quantencomputer. Der Code führt auf eine nachgebaute Seite. Quelle: BleepingComputer, BACS laut Netzwoche',
          'Moment 3: Eine Wallet-App, die echt aussieht. 26 gefälschte Wallet-Apps fand Kaspersky im App Store von Apple. Die echte Ledger-App fragt nie nach den Wörtern, die gefälschte schon. Quelle: Kaspersky, 20.04.2026',
          'Moment 4: Ein Helfer, der dein Geld gefunden haben will. Nach einem Verlust melden sich angebliche Bankmitarbeiter oder Behörden, das heißt Recovery Scam. Quelle: Verbraucherzentrale Hessen, 19.08.2026',
          'Merkzettel, deine 12 Wörter gehören nur dir: Support meldet sich von selbst, auflegen; Brief mit QR-Code und Frist, nie scannen; App fragt beim Start nach den Wörtern, löschen; Helfer will Wörter oder Vorkasse, Betrug; die Wörter bleiben auf Papier. Speichere dir das, bevor jemand nach deinen 12 Wörtern fragt'],
    caption='''Einer wollte am Telefon meine 12 Wörter. Ich hab ihm 12 erfundene vorgelesen.

Der Anruf kam aus der Community eines Mining-Anbieters. Meine Wallet müsse „synchronisiert“ werden, dafür brauche er die Wörter. Als er merkte, dass sie ausgedacht waren, rastete er aus. Mit den echten wäre meine Wallet leer gewesen.

Die 12 Wörter, auch Seed-Phrase genannt, sind deine Wallet. Wer sie hat, braucht kein Handy und keine PIN. In diesen 4 Momenten will sie jemand von dir:

1. Ein „Support“ meldet sich von selbst, per Anruf, Chat oder Privatnachricht. Kein echter Support, keine Börse, kein Wallet-Hersteller und keine Behörde fragt je danach (Quelle: BACS, Bundesamt für Cybersicherheit der Schweiz, laut Netzwoche, 19.08.2026).
2. Ein Brief mit QR-Code und Frist. Im Februar 2026 ein „Authentication Check“ für Hardware-Wallets (Quelle: BleepingComputer, 14.02.2026), im August 2026 ein „Sicherheits-Update“ gegen Quantencomputer (Quelle: BACS laut Netzwoche). Der Code führt auf eine nachgebaute Seite, die nach den Wörtern fragt.
3. Eine Wallet-App, die echt aussieht. Kaspersky fand 26 gefälschte Wallet-Apps im App Store von Apple. Die echte Ledger-App fragt nie nach den Wörtern, die gefälschte schon (Quelle: Kaspersky, Pressemitteilung vom 20.04.2026).
4. Ein Helfer, der dein verlorenes Geld gefunden haben will. Angebliche Bankmitarbeiter oder Behörden melden sich nach dem Verlust, das nennt sich Recovery Scam (Quelle: Verbraucherzentrale Hessen, 19.08.2026).

Dein Merkzettel:
– Support meldet sich von selbst? Auflegen.
– Brief mit QR-Code und Frist? Nie scannen.
– App fragt beim Start nach den Wörtern? Löschen.
– Helfer will Wörter oder Vorkasse? Betrug.
– Die Wörter bleiben auf Papier. Nie in Chat, Formular oder Foto.

Keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger mit Wallet, Bitcoin an der Börse oder der ersten Hardware-Wallet, der sich vor Betrug schützen will.

Welcher der 4 Momente ist dir schon begegnet? Schreib die Zahl in die Kommentare.

Speichere dir das, bevor jemand nach deinen 12 Wörtern fragt.''')

# ---------- Beitrag 47: Statement-Karussell (Ein Coin fuer 0,0001 $ ist nie billig; Memecoin-Verlust, CoinGecko 3,7 Mio. tote Coins) ----------
Q_CG = 'Quelle: CoinGecko Research, 2025 (Coins auf GeckoTerminal seit 2021)'
POSTS['beitrag-47'] = dict(
    date='2026-11-13', fmt='Statement-Karussell', topic='Ein Coin für 0,0001 $ ist nie billig (Bitcoin gegen Altcoins und Memecoins, eigener Memecoin-Verlust, 3,7 Mio. tote Coins seit 2021 laut CoinGecko)',
    slides=[
        s_hook('STATEMENT', 'Ein Coin für 0,0001 $ ist %s' % A('nie billig.'),
               sub='Viele Anfänger kaufen lieber Millionen kleine Coins als ein Stück Bitcoin. Mit einem Memecoin hab ich Geld verloren. Seitdem schaue ich auf etwas anderes als den Preis.',
               cue='Wie viele kleine Coins schon tot sind &#8594;', size=''),
        s_proof('DER BELEG', 'Über die Hälfte der neuen Coins seit 2021 ist gestorben.',
                big='3,7 Mio.', big_sub='Coins ohne Handel. 1,8 Mio. davon allein im ersten Quartal 2025.',
                src=Q_CG, cue='Warum der kleine Preis dich blendet &#8594;'),
        s_point('WARUM', 'Der Preis pro Stück sagt %s' % A('kaum etwas.'),
                ['Ein Rechenbeispiel: 1 Billion Stück zu je 0,0001 $ sind zusammen 100 Mio. $ wert.',
                 D('Billig wirkt der Coin nur, weil es so viele Stück gibt. Mehr Luft nach oben hat er dadurch nie.')],
                cue='Mein eigener Memecoin &#8594;'),
        s_point('MEIN FALL', 'Mit einem Memecoin %s' % A('hab ich Geld verloren.'),
                ['Verstanden, was ich da kaufe, hatte ich damals kaum.',
                 D('Erst später hab ich Schritt für Schritt verstanden, was ich kaufe. Daraus wurde ein einfaches, langfristiges System.')],
                cue='Heißt das, jeder kleine Coin ist Betrug? &#8594;'),
        s_point('FAIR BLEIBEN', 'Ist jeder kleine Coin Betrug? %s' % A('Nein.'),
                ['Ein Coin kann auch ohne Betrug sterben. Es fehlen Käufer, Nutzen oder ein Team, das bleibt.',
                 D('Für dein Geld ist der Grund egal. Ohne Handel ist ein Coin null wert.')],
                cue='Worauf ich statt des Preises schaue &#8594;'),
        s_point('MEINE REGEL', 'Ich schaue auf den Coin, %s' % A('nie auf den Preis pro Stück.'),
                ['Kann ich in zwei Sätzen erklären, was er macht? Wer kauft ihn mir morgen wieder ab?',
                 D('Bleibt eine Antwort aus, bleibt mein Geld, wo es ist.')],
                cue='Dein Merkzettel zum Speichern &#8594;', size='m'),
        s_memo('ZUM SPEICHERN', 'Bevor dich ein kleiner Preis lockt, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Ein kleiner Preis pro Stück heißt nie billig.',
            'Rechne: Stückzahl mal Preis.',
            'Über die Hälfte der neuen Coins seit 2021 ist tot.',
            'Kannst du ihn in zwei Sätzen erklären? Sonst kein Kauf.',
        ], 'Schick das jemandem, der gerade Millionen kleine Coins kaufen will.'),
    ],
    alts=['Statement: Ein Coin für 0,0001 Dollar ist nie billig. Viele Anfänger kaufen lieber Millionen kleine Coins als ein Stück Bitcoin. Chris hat mit einem Memecoin Geld verloren und schaut seitdem auf etwas anderes als den Preis',
          'Der Beleg: Über die Hälfte der neuen Coins seit 2021 ist gestorben. 3,7 Millionen Coins ohne Handel, 1,8 Millionen davon allein im ersten Quartal 2025. Quelle: CoinGecko Research, 2025',
          'Warum: Der Preis pro Stück sagt kaum etwas. Rechenbeispiel: 1 Billion Stück zu je 0,0001 Dollar sind zusammen 100 Millionen Dollar wert. Billig wirkt der Coin nur, weil es so viele Stück gibt',
          'Mein Fall: Mit einem Memecoin hab ich Geld verloren. Verstanden, was ich kaufe, hatte ich damals kaum. Erst später hab ich Schritt für Schritt verstanden, was ich kaufe, daraus wurde ein einfaches, langfristiges System',
          'Fair bleiben: Ist jeder kleine Coin Betrug? Nein. Ein Coin kann auch ohne Betrug sterben, es fehlen Käufer, Nutzen oder ein Team, das bleibt. Für dein Geld ist der Grund egal, ohne Handel ist ein Coin null wert',
          'Meine Regel: Ich schaue auf den Coin, nie auf den Preis pro Stück. Kann ich in zwei Sätzen erklären, was er macht? Wer kauft ihn mir morgen wieder ab? Bleibt eine Antwort aus, bleibt mein Geld, wo es ist',
          'Merkzettel, bevor dich ein kleiner Preis lockt: ein kleiner Preis pro Stück heißt nie billig; rechne Stückzahl mal Preis; über die Hälfte der neuen Coins seit 2021 ist tot; kannst du ihn in zwei Sätzen erklären, sonst kein Kauf. Schick das jemandem, der gerade Millionen kleine Coins kaufen will'],
    caption='''Millionen Stück für 50 €. Das fühlt sich nach einem Schnäppchen an. Ist es fast nie.

Viele Krypto-Anfänger kaufen lieber Millionen kleine Coins als ein Stück Bitcoin. Der Gedanke: Bei 0,0001 $ ist viel Luft nach oben.

Zuerst die Zahl:
– Seit 2021 sind rund 3,7 Millionen Coins gestorben, über die Hälfte aller neu gelisteten.
– 1,8 Millionen davon allein im ersten Quartal 2025 (Quelle: CoinGecko Research, 2025; gezählt wurden Coins auf GeckoTerminal).

Warum der Preis pro Stück täuscht:
– Rechenbeispiel: 1 Billion Stück zu je 0,0001 $ sind zusammen 100 Mio. $ wert.
– Billig wirkt der Coin nur, weil es so viele Stück gibt. Mehr Luft nach oben hat er dadurch nie.

Mein Fall: Mit einem Memecoin hab ich Geld verloren. Verstanden, was ich da kaufe, hatte ich damals kaum. Erst später hab ich Schritt für Schritt verstanden, was ich kaufe. Daraus wurde ein einfaches, langfristiges System.

Ist jeder kleine Coin Betrug? Nein. Ein Coin kann auch ohne Betrug sterben. Für dein Geld ist der Grund egal. Ohne Handel ist ein Coin null wert.

Dein Merkzettel:
– Ein kleiner Preis pro Stück heißt nie billig.
– Rechne: Stückzahl mal Preis.
– Über die Hälfte der neuen Coins seit 2021 ist tot.
– Kannst du ihn in zwei Sätzen erklären? Sonst kein Kauf.

Keine Coin-Empfehlung, keine Kursprognose. Nur mein Lehrgeld, für jeden Anfänger, der zwischen Bitcoin, Altcoins und Memecoins an der Börse steht und sich vor Betrug schützen will.

Hast du schon mal einen Coin gekauft, weil er so billig aussah? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, der gerade Millionen kleine Coins kaufen will.''')

# ---------- Beitrag 48: Gegenueberstellung (Frueher ich, heute ich: Panikverkauf Ende 2024, Sparplan statt Timing) ----------
POSTS['beitrag-48'] = dict(
    date='2026-11-14', fmt='Gegenüberstellung', topic='Sparplan statt Timing, früher ich vs. heute ich (Ende 2024 alle Bitcoin in Panik verkauft, im Oktober 2025 über 126.000 $ laut Börse Express)',
    slides=[
        s_vs('FRÜHER ICH · HEUTE ICH', 'Ende 2024 alle Bitcoin in Panik verkauft. Im Oktober 2025: %s' % A('über 126.000 $.'),
             'FRÜHER ICH', ['Gekauft, ohne zu verstehen, was', 'Andere gefragt, ob jetzt der Moment ist', 'Bei Rot alles verkauft', 'Entschieden hat das Gefühl'],
             'HEUTE ICH', ['Erst verstehen, dann kaufen', 'Fester Tag, feste Summe', 'Der Plan für rote Tage steht vorher', 'Entscheidet der Plan, langfristig'],
             'Speichere dir das für den nächsten roten Tag.', src='Quelle Kurs: Börse Express, Oktober 2025. Keine Kursprognose.'),
    ],
    alts=['Gegenüberstellung, früher ich und heute ich: Ende 2024 alle Bitcoin in Panik verkauft, im Oktober 2025 stand Bitcoin über 126.000 Dollar. Früher ich: gekauft, ohne zu verstehen, was; andere gefragt, ob jetzt der Moment ist; bei Rot alles verkauft; entschieden hat das Gefühl. Heute ich: erst verstehen, dann kaufen; fester Tag, feste Summe; der Plan für rote Tage steht vorher; entscheidet der Plan, langfristig. Quelle Kurs: Börse Express, Oktober 2025, keine Kursprognose. Speichere dir das für den nächsten roten Tag'],
    caption='''Zwei Klicks, eine ruhige Nacht. Und ein Verkauf, den ich heute anders machen würde.

Ende 2024 hab ich alle Bitcoin in Panik verkauft. Der Kurs fiel, einen Plan dafür hatte ich keinen. Anfang Oktober 2025 stand ein Bitcoin über 126.000 $ (Quelle: Börse Express, „Bitcoin: 126.000 Dollar geknackt“, Oktober 2025). Ich hab zugeschaut.

Früher ich:
– Gekauft, ohne zu verstehen, was.
– Andere gefragt, ob jetzt der richtige Moment ist.
– Bei Rot alles verkauft.
– Entschieden hat das Gefühl.

Heute ich:
– Erst verstehen, dann kaufen.
– Fester Tag, feste Summe. Den perfekten Moment suche ich keinen mehr.
– Der Plan für rote Tage steht vor dem Kauf.
– Entscheidet der Plan, langfristig.

Der Kurs kann morgen wieder fallen. Keine Kursprognose, keine Gewinnzusage, keine Coin-Empfehlung. Nur meine Erfahrung, für jeden Krypto-Anfänger, der Bitcoin an der Börse kaufen will, ohne an roten Tagen vor dem Handy zu sitzen.

Was machst du an einem roten Tag: halten, kaufen oder verkaufen? Schreib es in die Kommentare.

Speichere dir das für den nächsten roten Tag.''')

# ---------- Beitrag 49: Nischenmythos (Eine Krypto-Ueberweisung kann ich zurueckholen; Address Poisoning fast 50 Mio. $, Netzwerkgebuehr) ----------
Q_POISON = 'Quelle: BTC-ECHO, 20.12.2025; The Block'
Q_CT = 'Quelle: cryptoticker, „Krypto an die falsche Adresse gesendet“'
POSTS['beitrag-49'] = dict(
    date='2026-11-15', fmt='Nischenmythos entlarven', topic='Mythos: „Eine Krypto-Überweisung kann ich zurückholen“ (Address Poisoning, fast 50 Mio. $ laut BTC-ECHO; eigene Netzwerkgebühr; Rückholung gegen Vorkasse)',
    slides=[
        s_hook('MYTHOS', '„Eine Krypto-Überweisung kann ich %s“' % A('zurückholen.'),
               sub='Fast 50 Mio. $ gingen im Dezember 2025 an eine fremde Adresse. Kopiert aus dem eigenen Verlauf.',
               cue='Wie das passierte &#8594;', size=''),
        s_proof('DER BELEG', 'Erst ein Testbetrag. Dann der Rest, %s' % A('an die falsche Adresse.'),
                big='50 Mio. $', big_sub='in USDT. Die fremde Adresse stand im Verlauf, Anfang und Ende stimmten mit der echten überein.',
                src=Q_POISON, cue='Warum ihm keiner das Geld zurückbucht &#8594;'),
        s_point('DIE WAHRHEIT', 'Bestätigt heißt %s' % A('endgültig.'),
                ['Zwischen dir und dem Empfänger sitzt keine Bank. Keiner kann die Überweisung stoppen oder zurückbuchen.',
                 D('Zurück kommt das Geld nur, wenn der Empfänger es freiwillig zurückschickt.')],
                src=Q_CT, cue='Mein eigener Fall &#8594;'),
        s_point('MEIN FALL', 'Ich hab einem Betrüger %s' % A('eine Gebühr geschickt.'),
                ['Ein Instagram-Kontakt wollte vor meiner Auszahlung eine „Netzwerkgebühr“. Ich hab gezahlt.',
                 D('Die Auszahlung kam nie. Die Gebühr kam nie zurück. Einen Rückweg gab es keinen.')],
                cue='Dann kommen die Helfer &#8594;'),
        s_point('DIE ZWEITE FALLE', 'Wer verspricht, es zurückzuholen, %s' % A('will zuerst Geld.'),
                ['Nach einem Verlust melden sich „Helfer“, Kanzleien oder angebliche Behörden. Erst Vorkasse, dann sei das Geld wieder da.',
                 D('Recovery Scam heißt das. Wer Vorkasse fürs Zurückholen will, holt nur dein restliches Geld.')],
                src='Quelle: Verbraucherzentrale Hessen, 19.08.2026; cryptoticker', size='m', cue='Was wirklich schützt: dein Test vor dem Senden &#8594;'),
        s_point('DEIN TEST', 'Schützen kannst du dich %s' % A('nur vor dem Senden.'),
                ['Adresse nie aus dem Verlauf kopieren. Aus der Quelle holen, dann Anfang, Mitte und Ende vergleichen.',
                 D('Ein Testbetrag hilft nur, wenn du danach dieselbe Adresse prüfst.')],
                size='m', cue='Dein Merkzettel zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Vor jeder Krypto-Überweisung, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Bestätigt ist endgültig. Eine Rückbuchung gibt es nie.',
            'Adresse nie aus dem Verlauf kopieren.',
            'Anfang, Mitte und Ende vergleichen.',
            'Rückholung gegen Vorkasse? Betrug.',
        ], 'Speichere dir das, bevor du das nächste Mal Krypto sendest.'),
    ],
    alts=['Mythos: Eine Krypto-Überweisung kann ich zurückholen. Fast 50 Millionen Dollar gingen im Dezember 2025 an eine fremde Adresse, kopiert aus dem eigenen Verlauf',
          'Der Beleg: Erst ein Testbetrag, dann der Rest an die falsche Adresse. 50 Millionen Dollar in USDT. Die fremde Adresse stand im Verlauf, Anfang und Ende stimmten mit der echten überein. Quelle: BTC-ECHO, 20.12.2025; The Block',
          'Die Wahrheit: Bestätigt heißt endgültig. Zwischen dir und dem Empfänger sitzt keine Bank, keiner kann die Überweisung stoppen oder zurückbuchen. Zurück kommt das Geld nur, wenn der Empfänger es freiwillig zurückschickt. Quelle: cryptoticker',
          'Mein Fall: Ich hab einem Betrüger eine Gebühr geschickt. Ein Instagram-Kontakt wollte vor meiner Auszahlung eine Netzwerkgebühr, ich hab gezahlt. Die Auszahlung kam nie, die Gebühr kam nie zurück',
          'Die zweite Falle: Wer verspricht, es zurückzuholen, will zuerst Geld. Nach einem Verlust melden sich Helfer, Kanzleien oder angebliche Behörden und wollen Vorkasse. Recovery Scam heißt das. Quelle: Verbraucherzentrale Hessen, 19.08.2026; cryptoticker',
          'Dein Test: Schützen kannst du dich nur vor dem Senden. Adresse nie aus dem Verlauf kopieren, aus der Quelle holen, dann Anfang, Mitte und Ende vergleichen. Ein Testbetrag hilft nur, wenn du danach dieselbe Adresse prüfst',
          'Merkzettel vor jeder Krypto-Überweisung: bestätigt ist endgültig, eine Rückbuchung gibt es nie; Adresse nie aus dem Verlauf kopieren; Anfang, Mitte und Ende vergleichen; Rückholung gegen Vorkasse ist Betrug. Speichere dir das, bevor du das nächste Mal Krypto sendest'],
    caption='''Bei der Bank gibt es manchmal einen Rückweg. Bei Krypto sitzt keine Bank dazwischen.

Der Mythos: Geht eine Krypto-Überweisung schief, hole ich sie zurück.

Der Fall: Im Dezember 2025 schickte ein Nutzer zuerst einen Testbetrag an die richtige Adresse. Danach fast 50 Mio. $ in USDT an eine fremde. Die fremde Adresse hatte ihm der Angreifer vorher mit einer Kleinstzahlung in den Verlauf gelegt. Anfang und Ende sahen aus wie bei der echten. Beim Kopieren erwischte er die falsche (Quelle: BTC-ECHO, 20.12.2025; The Block).

Die Wahrheit:
– Eine bestätigte Krypto-Überweisung kann keiner stoppen oder zurückbuchen.
– Zurück kommt das Geld nur, wenn der Empfänger es freiwillig zurückschickt (Quelle: cryptoticker, „Krypto an die falsche Adresse gesendet“).

Mein Fall: Ein Instagram-Kontakt wollte vor meiner Auszahlung eine „Netzwerkgebühr“. Ich hab gezahlt. Die Auszahlung kam nie. Die Gebühr kam nie zurück.

Die zweite Falle: Nach einem Verlust melden sich „Helfer“, Kanzleien oder angebliche Behörden. Erst Vorkasse, dann sei das Geld wieder da. Das heißt Recovery Scam (Quelle: Verbraucherzentrale Hessen, 19.08.2026). Ein Dienst, der gegen Vorkasse verspricht, gesendete Coins zurückzuholen, ist Betrug (Quelle: cryptoticker).

Dein Merkzettel:
– Bestätigt ist endgültig. Eine Rückbuchung gibt es nie.
– Adresse nie aus dem Verlauf kopieren.
– Anfang, Mitte und Ende vergleichen.
– Rückholung gegen Vorkasse? Betrug.

Keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin oder andere Coins von der Börse in die eigene Wallet schickt und sich vor Betrug schützen will.

Wie viele Zeichen einer Adresse vergleichst du vor dem Senden? Schreib die Zahl in die Kommentare.

Speichere dir das, bevor du das nächste Mal Krypto sendest.''')

# ---------- Beitrag 50: Erfolgsgeschichte (Gebuehr vor der Auszahlung, Instagram-Kontakt) ----------
POSTS['beitrag-50'] = dict(
    date='2026-11-16', fmt='Erfolgsgeschichte', topic='Damals eine „Netzwerkgebühr“ für die eigene Auszahlung gezahlt, ausgezahlt wurde 0; heute über 250 Kunden und die Regel: Gebühr vor der Auszahlung ist Betrug',
    slides=[
        s_hook('ERFOLGSGESCHICHTE', 'Eine Gebühr, damit ich mein Geld bekomme. Ich hab gezahlt. Ausgezahlt: %s' % A('0.'),
               sub='Damals und heute. Wie aus diesem Moment meine wichtigste Regel wurde.', cue='Wie die Nachricht damals lautete &#8594;', size=''),
        s_proof('DAMALS', 'Ein Kontakt auf Instagram. Vor der Auszahlung %s' % A('eine Gebühr.'),
                quote='„Vor der Auszahlung fällt eine Netzwerkgebühr an.“', quote_from='Instagram-Kontakt · Nachgestellt, so lief es',
                ps=[D('Ich hab gezahlt. Die Auszahlung kam nie.')], cue='Was die Gebühr in Wahrheit war &#8594;'),
        s_point('DIE ERKENNTNIS', 'Die Gebühr vor der Auszahlung %s' % A('ist die Auszahlung. Für ihn.'),
                ['Echte Gebühren zieht eine Börse vom Betrag ab. Vorkasse auf die eigene Auszahlung gibt es bei keiner echten Börse.',
                 D('Wer sie verlangt, hat nie vor zu zahlen. Egal, wie das Wort heißt.')],
                size='m', cue='Der Moment, an dem sich alles drehte &#8594;'),
        s_point('DER WENDEPUNKT', 'Ich hab angefangen, %s' % A('selbst zu verstehen.'),
                ['Was kaufe ich? Wem schicke ich Geld, und warum?',
                 D('Schritt für Schritt. Daraus wurde ein einfaches, langfristiges System.')],
                size='m', cue='Wie es heute aussieht &#8594;'),
        s_point('HEUTE', 'Jedes Jahr fünfstellig. %s' % A('Über 250 Kunden.'),
                ['Laut meiner eigenen Rechnung ein fünfstelliger Krypto-Gewinn pro Jahr.',
                 D('Meine Zahl, kein Versprechen für dich.')],
                cue='Was das für dich heißt &#8594;'),
        s_point('FÜR DICH', 'Ich bin kein Genie.',
                ['Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.',
                 D('Und eine Gebühr für deine eigene Auszahlung zahlst du ab heute nie.')],
                cue='Dein Merkzettel vor jeder Auszahlung &#8594;'),
        s_memo('ZUM SPEICHERN', 'Vor jeder Auszahlung, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Gebühr vor der Auszahlung? Betrug.',
            'Echte Gebühren gehen vom Betrag ab.',
            'Wer dich zuerst anschreibt, will zuerst etwas.',
            'Kontakt aus Instagram will Geld? Blockieren.',
        ], 'Speichere dir das, bevor jemand eine Gebühr für deine Auszahlung will.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['Erfolgsgeschichte: Eine Gebühr, damit ich mein Geld bekomme. Ich hab gezahlt, ausgezahlt wurde 0. Damals und heute, wie aus diesem Moment meine wichtigste Regel wurde',
          'Damals, nachgestellt: Ein Kontakt auf Instagram schreibt, vor der Auszahlung falle eine Netzwerkgebühr an. Ich hab gezahlt, die Auszahlung kam nie',
          'Die Erkenntnis: Die Gebühr vor der Auszahlung ist die Auszahlung, für ihn. Echte Gebühren zieht eine Börse vom Betrag ab, Vorkasse auf die eigene Auszahlung gibt es bei keiner echten Börse',
          'Der Wendepunkt: Ich hab angefangen, selbst zu verstehen. Was kaufe ich, wem schicke ich Geld und warum. Daraus wurde ein einfaches, langfristiges System',
          'Heute: jedes Jahr fünfstellig, über 250 Kunden. Laut meiner eigenen Rechnung ein fünfstelliger Krypto-Gewinn pro Jahr. Meine Zahl, kein Versprechen für dich',
          'Für dich: Ich bin kein Genie. Wenn ich das nach 70.000 Dollar Verlust geschafft habe, schaffst du den sicheren Einstieg auch. Eine Gebühr für deine eigene Auszahlung zahlst du ab heute nie',
          'Merkzettel vor jeder Auszahlung: Gebühr vor der Auszahlung ist Betrug; echte Gebühren gehen vom Betrag ab; wer dich zuerst anschreibt, will zuerst etwas; Kontakt aus Instagram will Geld, blockieren. Speichere dir das, bevor jemand eine Gebühr für deine Auszahlung will',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Ich hab einmal Geld bezahlt, um mein Geld zu bekommen. Bekommen hab ich 0.

Damals:
– Ein Kontakt auf Instagram. Vor der Auszahlung wollte er eine „Netzwerkgebühr“.
– Ich hab gezahlt.
– Die Auszahlung kam nie.

Die Erkenntnis:
– Die Gebühr vor der Auszahlung ist die Auszahlung. Für den Betrüger.
– Echte Gebühren zieht eine Börse vom Betrag ab. Vorkasse auf die eigene Auszahlung gibt es bei keiner echten Börse.
– Wer sie verlangt, hat nie vor zu zahlen. Egal, wie das Wort heißt.

Der Wendepunkt:
– Ich hab angefangen, Schritt für Schritt selbst zu verstehen, was ich kaufe.
– Und wem ich Geld schicke, und warum.
– Daraus wurde ein einfaches, langfristiges System.

Heute mache ich laut meiner eigenen Rechnung jedes Jahr einen fünfstelligen Krypto-Gewinn. Dazu über 250 Kunden. Meine Zahl, kein Versprechen für dich.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Dein Merkzettel:
– Gebühr vor der Auszahlung? Betrug.
– Echte Gebühren gehen vom Betrag ab.
– Wer dich zuerst anschreibt, will zuerst etwas.
– Kontakt aus Instagram will Geld? Blockieren.

Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin an der Börse oder in der eigenen Wallet hat und sich vor Betrug schützen will.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 51: Visueller Post (Raster: 2 Wege, mit Bitcoin zu bezahlen) ----------
Q_CARD = 'Quelle Krypto-Karte: BTC-ECHO zur OKX Card, 2026'
POSTS['beitrag-51'] = dict(
    date='2026-11-17', fmt='Visueller Post', topic='Raster: 2 Wege, mit Bitcoin im Alltag zu bezahlen, und nur bei einem bekommt der Laden Bitcoin (BTC Map gegen Krypto-Karte, Alltag in Venezuela)',
    slides=[
        s_raster('BITCOIN IM ALLTAG', '2 Wege, mit Bitcoin zu bezahlen. Nur bei einem bekommt der Laden %s' % A('Bitcoin.'), [
            ('Weg 1: Bitcoin aus der Wallet', [
                ('Wo', 'Nur Läden, die Bitcoin annehmen. Zu finden auf BTC Map.'),
                ('Wie', 'QR-Code scannen, mit deiner Wallet zahlen.'),
                ('Laden', 'bekommt Bitcoin.'),
                ('Kosten', 'Netzwerkgebühr für jede Zahlung.'),
            ]),
            ('Weg 2: Krypto-Karte', [
                ('Wo', 'Überall, wo Kartenzahlung geht.'),
                ('Wie', 'Karte hinhalten wie jede Bankkarte.'),
                ('Laden', 'bekommt Euro, getauscht im Bezahlmoment.'),
                ('Kosten', 'Tauschgebühr, je nach Anbieter.'),
            ]),
        ], 'Speichere dir das für deinen ersten Einkauf mit Bitcoin.',
            sub='Ich lebe in Venezuela. Hier ist Krypto Alltag.', src=Q_CARD, hi=1),
    ],
    alts=['Raster, Bitcoin im Alltag: 2 Wege, mit Bitcoin zu bezahlen, nur bei einem bekommt der Laden Bitcoin. Ich lebe in Venezuela, hier ist Krypto Alltag. Weg 1, Bitcoin aus der Wallet: nur Läden, die Bitcoin annehmen, zu finden auf BTC Map; QR-Code scannen und mit deiner Wallet zahlen; der Laden bekommt Bitcoin; Kosten: Netzwerkgebühr für jede Zahlung. Weg 2, Krypto-Karte: überall, wo Kartenzahlung geht; Karte hinhalten wie jede Bankkarte; der Laden bekommt Euro, getauscht im Bezahlmoment; Kosten: Tauschgebühr, je nach Anbieter. Quelle Krypto-Karte: BTC-ECHO. Speichere dir das für deinen ersten Einkauf mit Bitcoin'],
    caption='''Mit Bitcoin bezahlen heißt nur auf einem Weg, dass der Laden Bitcoin bekommt.

Ich lebe in Venezuela. Hier ist Krypto Alltag. In Deutschland höre ich oft: Bezahlen mit Bitcoin, wie soll das gehen? Es gibt zwei Wege.

Weg 1: Bitcoin aus der Wallet
– Wo: nur in Läden, die Bitcoin annehmen. BTC Map ist eine kostenlose Karte, die sie dir zeigt.
– Wie: QR-Code an der Kasse scannen, aus deiner Wallet zahlen.
– Der Laden bekommt Bitcoin.
– Kosten: eine Netzwerkgebühr für jede Zahlung.

Weg 2: Krypto-Karte
– Wo: überall, wo Kartenzahlung geht.
– Wie: Karte hinhalten wie jede Bankkarte.
– Der Laden bekommt Euro. Dein Krypto-Guthaben wird im Bezahlmoment getauscht (Quelle: BTC-ECHO zur OKX Card, 2026).
– Kosten: eine Tauschgebühr, je nach Anbieter verschieden. Vorher nachlesen.

Für beide gilt: Zuerst weißt du, wo deine Coins liegen und wer den Schlüssel hält. Erst dann bezahlst du damit.

Keine Anbieter-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der Bitcoin hat oder an der Börse kaufen will und wissen möchte, was er damit im Alltag anfangen kann.

Hast du schon mal mit Bitcoin bezahlt? Schreib Ja oder Nein in die Kommentare.

Speichere dir das für deinen ersten Einkauf mit Bitcoin.''')

# ---------- Beitrag 52: Frage an die Zielgruppe (Börse oder eigene Wallet, Binance-Hack 29.10.2026 laut BTC-ECHO) ----------
Q_BNB = 'Quelle: BTC-ECHO zum Binance-Hack, 29.10.2026'
POSTS['beitrag-52'] = dict(
    date='2026-11-18', fmt='Frage an die Zielgruppe', topic='Hand aufs Herz: Liegen deine Coins auf einer Börse oder in deiner eigenen Wallet? (Binance-Hack, über 6,3 Mrd. $ laut BTC-ECHO; wer hält den Schlüssel)',
    slides=[
        s_question('FRAGE AN DICH', 'Hand aufs Herz', 'Liegen deine Coins auf einer Börse oder in deiner %s?' % A('eigenen Wallet'),
                   'Ich fange an: Lange wusste ich es selbst kaum. Ich hab gekauft, ohne zu verstehen, was.',
                   'Schick das jemandem, dessen Coins nur auf einer Börse liegen.',
                   pre='29.10.2026: Über 6,3 Mrd. $ weg, bei einer der größten Krypto-Börsen.', src=Q_BNB),
    ],
    alts=['Hand aufs Herz: Am 29.10.2026 waren über 6,3 Milliarden Dollar weg, bei einer der größten Krypto-Börsen. Liegen deine Coins auf einer Börse oder in deiner eigenen Wallet? Ich fange an: Lange wusste ich es selbst kaum, ich hab gekauft, ohne zu verstehen, was. Quelle: BTC-ECHO. Schick das jemandem, dessen Coins nur auf einer Börse liegen'],
    caption='''Ein Login ist kein Schlüssel. Auf einer Börse hast du meistens nur den Login.

Am 29.10.2026 erbeuteten Angreifer bei Binance, einer der größten Krypto-Börsen, über 6,3 Mrd. $. In der Nacht setzte die Börse Ein- und Auszahlungen aus (Quelle: BTC-ECHO, „Binance-Hack: Angreifer erbeuten 6,3 Milliarden US-Dollar“). Laut Binance trägt die Firma den Schaden selbst.

Mich beschäftigt daran eine Frage: Wer hält den Schlüssel?
– Auf der Börse hält ihn die Börse. Du hast ein Login und ein Guthaben, das sie dir anzeigt.
– In der eigenen Wallet hältst du ihn selbst. Dafür trägst du die Verantwortung für deine 12 Wörter.
– Beides hat Fallen. Auf der Börse entscheidet die Firma, wann du auszahlen kannst. In der Wallet entscheidest du, wem du die Wörter zeigst. Die Antwort heißt: nie jemandem.

Ich fange an: Lange wusste ich es selbst kaum. Ich hab gekauft, ohne zu verstehen, was. Erst Schritt für Schritt hab ich verstanden, was ich kaufe und wo es liegt.

Keine Anbieter-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der Bitcoin an der Börse gekauft hat und sich vor Betrug schützen will.

Ich will wissen, wie es bei dir aussieht. Wo liegen deine Coins? Schreib Börse oder Wallet in die Kommentare.

Schick das jemandem, dessen Coins nur auf einer Börse liegen.''')

# ---------- Beitrag 53: Schritt-fuer-Schritt (Hardware-Wallet: 3 Schritte vor dem ersten Euro, Kaspersky-Fall 1,33 BTC) ----------
Q_KASP = 'Quelle: Kaspersky, 2023'
POSTS['beitrag-53'] = dict(
    date='2026-11-19', fmt='Schritt-für-Schritt-Anleitung', topic='Hardware-Wallet: 1,33 Bitcoin weg, der Fehlgriff passierte schon beim Kauf; meine 3 Schritte, bevor Geld aufs Gerät geht (Kaspersky, gefälschte App 70.000 $)',
    slides=[
        s_hook('SCHRITT FÜR SCHRITT', '1,33 Bitcoin weg. Der Fehlgriff passierte schon %s' % A('beim Kauf.'),
               sub='Meine 3 Schritte bei einer Hardware-Wallet. Grob, die Tiefe im Training.', cue='Was in dem Gerät steckte &#8594;', size=''),
        s_proof('DER BELEG', 'Das Gerät sah echt aus. Die Wörter kannte der Fälscher.', big='1,33 BTC',
                big_sub='gestohlen über eine gefälschte Hardware-Wallet',
                ps=['Gekauft bei einem Händler im Netz, statt beim Hersteller. Das Gehäuse war geklebt.',
                    D('Die Wörter kamen aus einer Liste von 20 festen Sätzen, die der Fälscher kannte.')],
                src=Q_KASP, cue='Warum mich das an meine 70.000 $ erinnert &#8594;'),
        s_point('MEIN FALL', 'Ich hab 70.000 $ an eine App verloren, die %s' % A('echt aussah.'),
                ['Geladen hab ich sie, weil sie echt aussah.', D('Aussehen beweist null. Bei einer App nie, bei einem Gerät genauso wenig.')],
                cue='Schritt 1 setzt vor dem Kauf an &#8594;'),
        s_point('SCHRITT 1 VON 3', 'Ich kaufe nur beim %s selbst.' % A('Hersteller'),
                ['Kein Marktplatz, kein Gebrauchtgerät, kein „Schnäppchen“.', D('Ein Gerät, das vorher ein Fremder in der Hand hatte, kann alles enthalten.')],
                cue='Schritt 2 machst du beim Auspacken &#8594;'),
        s_point('SCHRITT 2 VON 3', 'Liegen Wörter in der Packung, geht das Gerät %s' % A('zurück.'),
                ['Die Wörter erzeugt das Gerät beim Einrichten, vor meinen Augen.', D('Ein Zettel mit fertigen Wörtern heißt: Jemand kennt sie schon.')],
                cue='Schritt 3 hält die Wörter geheim &#8594;'),
        s_point('SCHRITT 3 VON 3', 'Die Wörter gehören auf %s' % A('Papier.'),
                ['Nie ins Handy, nie in ein Foto, nie in eine Nachricht.', D('Und keiner bekommt sie. Kein Support, kein Freund, keine App.')],
                cue='Dein Merkzettel vor dem Kauf &#8594;'),
        s_memo('ZUM SPEICHERN', 'Drei Schritte, %s' % A('bevor Geld aufs Gerät geht.'), 'Dein Merkzettel', [
            'Nur beim Hersteller selbst kaufen.',
            'Wörter in der Packung? Zurück damit.',
            'Die Wörter erzeugt das Gerät vor deinen Augen.',
            'Wörter auf Papier, nie ins Handy.',
        ], 'Speichere dir das, bevor du eine Hardware-Wallet kaufst.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['Schritt für Schritt: 1,33 Bitcoin weg, der Fehlgriff passierte schon beim Kauf. Meine 3 Schritte bei einer Hardware-Wallet, grob, die Tiefe im Training',
          'Der Beleg: 1,33 BTC gestohlen über eine gefälschte Hardware-Wallet. Gekauft bei einem Händler im Netz statt beim Hersteller, das Gehäuse war geklebt. Die Wörter kamen aus einer Liste von 20 festen Sätzen, die der Fälscher kannte. Quelle: Kaspersky, 2023',
          'Mein Fall: Ich hab 70.000 Dollar an eine App verloren, die echt aussah. Geladen hab ich sie, weil sie echt aussah. Aussehen beweist null, bei einer App nie, bei einem Gerät genauso wenig',
          'Schritt 1 von 3: Ich kaufe nur beim Hersteller selbst. Kein Marktplatz, kein Gebrauchtgerät, kein Schnäppchen',
          'Schritt 2 von 3: Liegen Wörter in der Packung, geht das Gerät zurück. Die Wörter erzeugt das Gerät beim Einrichten, vor meinen Augen',
          'Schritt 3 von 3: Die Wörter gehören auf Papier. Nie ins Handy, nie in ein Foto, nie in eine Nachricht, und keiner bekommt sie',
          'Merkzettel, drei Schritte, bevor Geld aufs Gerät geht: nur beim Hersteller selbst kaufen; Wörter in der Packung, zurück damit; die Wörter erzeugt das Gerät vor deinen Augen; Wörter auf Papier, nie ins Handy. Speichere dir das, bevor du eine Hardware-Wallet kaufst',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Eine Hardware-Wallet schützt dich. Außer, jemand hat sie vor dir in der Hand gehabt.

Der Fall: Jemand kaufte eine Hardware-Wallet bei einem Händler im Netz, statt beim Hersteller. Das Gerät sah aus wie das bekannte Modell. Das Gehäuse war geklebt. Die Wörter, die das Gerät beim Einrichten zeigte, kamen aus einer Liste von 20 festen Sätzen, die der Fälscher kannte. Am Ende waren 1,33 Bitcoin weg (Quelle: Kaspersky, 2023).

Der Fall ist von 2023. Das Thema ist aktuell: Im Oktober 2026 hat MediaMarktSaturn den Verkauf von Ledger-Wallets vorsorglich gestoppt, nach Berichten über manipulierte Geräte (Quelle: PC Games Hardware, Oktober 2026).

Mein Fall: Ich hab 70.000 $ an eine gefälschte Wallet-App verloren. Geladen hab ich sie, weil sie echt aussah. Seitdem weiß ich: Aussehen beweist null.

Meine 3 Schritte, grob:
1. Ich kaufe nur beim Hersteller selbst. Kein Marktplatz, kein Gebrauchtgerät, kein Schnäppchen.
2. Liegen Wörter in der Packung, geht das Gerät zurück. Die Wörter erzeugt das Gerät beim Einrichten, vor meinen Augen.
3. Die Wörter gehören auf Papier. Nie ins Handy, nie in ein Foto, nie in eine Nachricht. Und keiner bekommt sie.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Keine Anbieter-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der seine Bitcoin von der Börse in die eigene Wallet holen will und sich vor Betrug schützen möchte.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 54: FAQ (Ist die Plattform echt? Fall Peter, 4 Pruefungen vor der ersten Einzahlung) ----------
Q_BAFIN_HP = 'Quelle: BaFin, „Betrügerische Handelsplattformen“'
Q_BAFIN_ID = 'Quelle: BaFin-Warnung zu investtrading(.)co, 02.06.2026'
Q_VZ_OT = 'Quelle: Verbraucherzentrale, „Vorsicht: Betrügerisches Online-Trading“'
POSTS['beitrag-54'] = dict(
    date='2026-11-20', fmt='FAQ beantworten', topic='FAQ: „Woran erkenne ich, ob eine Plattform echt ist?“ (Fall Peter: 83.000 € angezeigt, 5 € ausgezahlt; 4 Prüfungen vor der ersten Einzahlung, BaFin-Unternehmensdatenbank, Verbraucherzentrale)',
    slides=[
        s_hook('FAQ', '„Ist die Plattform echt?“ Peters Konto zeigte 83.000 €. Ausgezahlt wurden %s' % A('5 €.'),
               sub='4 Prüfungen, bevor du den ersten Euro einzahlst.', cue='Wie Peter dort gelandet ist &#8594;', size=''),
        s_proof('DER BELEG', 'Der Kontostand war eine Zahl auf einer Webseite.', big='62.000 €',
                big_sub='Schaden laut Peters Anzeige. Angefangen hat es mit gut 250 €.',
                ps=['Peter (Name geändert) kam über eine Werbung auf Instagram. Gute Gewinne, Nebeneinkommen.',
                    D('Sein Handelskonto zeigte 83.000 €. Ausgezahlt wurden 5 €.')],
                src='Fall aus meiner Community, Name geändert', cue='Prüfung 1 dauert 2 Minuten &#8594;'),
        s_point('PRÜFUNG 1 VON 4', 'Steht der Anbieter bei der %s' % A('BaFin?'),
                ['Such in ihrer Unternehmensdatenbank nach dem genauen Firmennamen aus dem Impressum.', D('Kein Treffer? Dann fließt kein Euro.')],
                src=Q_BAFIN_HP, size='m', cue='Prüfung 2 entlarvt eine geliehene Firma &#8594;'),
        s_point('PRÜFUNG 2 VON 4', 'Passt die %s zur Firma in der Datenbank?' % A('Webadresse'),
                ['Betrüger schmücken sich mit Namen und Registerdaten echter Firmen.', D('Steht die Firma dort mit einer anderen Adresse, ist die Seite ein Klon.')],
                src=Q_BAFIN_ID, size='m', cue='Prüfung 3 fragt, wer zuerst kam &#8594;'),
        s_point('PRÜFUNG 3 VON 4', 'Wer hat %s' % A('zuerst geschrieben?'),
                ['Peter kam über Werbung. Danach rief „Laura“ mehrmals täglich an und handelte für ihn.', D('Wer dich findet und für dich handeln will, will dein Geld bewegen.')],
                size='m', cue='Prüfung 4 beendet jedes Gespräch &#8594;'),
        s_point('PRÜFUNG 4 VON 4', 'Will jemand deinen %s sehen?' % A('Bildschirm'),
                ['Vor jeder Überweisung gab es bei Peter einen Videoanruf mit geteiltem Bildschirm.', D('Fernzugriff über Programme wie AnyDesk ist ein Warnsignal der Verbraucherzentrale.')],
                src=Q_VZ_OT, size='m', cue='Alle 4 Prüfungen zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Vier Prüfungen, %s' % A('vor dem ersten Euro.'), 'Dein Merkzettel', [
            'Firma in der Unternehmensdatenbank der BaFin?',
            'Webadresse passt zur Firma dort?',
            'Kam die Werbung oder der Anruf zuerst zu dir? Stopp.',
            'Bildschirm teilen oder Fernzugriff? Auflegen.',
        ], 'Speichere dir das, bevor du auf einer neuen Plattform einzahlst.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['FAQ: Ist die Plattform echt? Peters Konto zeigte 83.000 Euro, ausgezahlt wurden 5 Euro. 4 Prüfungen, bevor du den ersten Euro einzahlst',
          'Der Beleg: 62.000 Euro Schaden laut Peters Anzeige, angefangen hat es mit gut 250 Euro. Peter, Name geändert, kam über eine Werbung auf Instagram. Sein Handelskonto zeigte 83.000 Euro, ausgezahlt wurden 5 Euro. Fall aus meiner Community',
          'Prüfung 1 von 4: Steht der Anbieter bei der BaFin? Such in ihrer Unternehmensdatenbank nach dem genauen Firmennamen aus dem Impressum. Kein Treffer, dann fließt kein Euro. Quelle: BaFin, Betrügerische Handelsplattformen',
          'Prüfung 2 von 4: Passt die Webadresse zur Firma in der Datenbank? Betrüger schmücken sich mit Namen und Registerdaten echter Firmen. Steht die Firma dort mit einer anderen Adresse, ist die Seite ein Klon. Quelle: BaFin-Warnung, 02.06.2026',
          'Prüfung 3 von 4: Wer hat zuerst geschrieben? Peter kam über Werbung, danach rief Laura mehrmals täglich an und handelte für ihn. Wer dich findet und für dich handeln will, will dein Geld bewegen',
          'Prüfung 4 von 4: Will jemand deinen Bildschirm sehen? Vor jeder Überweisung gab es bei Peter einen Videoanruf mit geteiltem Bildschirm. Fernzugriff über Programme wie AnyDesk ist ein Warnsignal der Verbraucherzentrale',
          'Merkzettel, vier Prüfungen vor dem ersten Euro: Firma in der Unternehmensdatenbank der BaFin; Webadresse passt zur Firma dort; kam die Werbung oder der Anruf zuerst zu dir, stopp; Bildschirm teilen oder Fernzugriff, auflegen. Speichere dir das, bevor du auf einer neuen Plattform einzahlst',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''83.000 € auf dem Bildschirm sind keine 83.000 € auf deinem Konto.

„Woran erkenne ich, ob eine Plattform echt ist?“ Diese Frage bekomme ich von Krypto-Anfängern fast jede Woche.

Ich weiß, wie es dir geht. Die Seite sieht seriös aus, der Kontostand wächst, der Berater ist freundlich.

Der Fall: Peter (Name geändert) aus meiner Community kam über eine Werbung auf Instagram. Gute Gewinne, Nebeneinkommen. Für gut 250 € wurde sein Handelskonto „aktiviert“. „Laura“ rief mehrmals täglich an und handelte für ihn. Vor jeder Überweisung gab es einen Videoanruf mit geteiltem Bildschirm. Sein Konto zeigte 83.000 €. Ausgezahlt wurden 5 €. Schaden laut seiner Anzeige: rund 62.000 €.

Mir ging es ähnlich. Ein Kontakt auf Instagram wollte vor meiner Auszahlung eine „Netzwerkgebühr“. Ich hab gezahlt. Die Auszahlung kam nie.

Meine 4 Prüfungen, bevor der erste Euro fließt:
1. Steht der Anbieter in der Unternehmensdatenbank der BaFin? Such nach dem genauen Firmennamen aus dem Impressum. Kein Treffer, kein Euro (Quelle: BaFin, „Betrügerische Handelsplattformen“).
2. Passt die Webadresse zur Firma in der Datenbank? Betrüger schmücken sich mit Namen und Registerdaten echter Firmen (Quelle: BaFin-Warnung zu investtrading(.)co, 02.06.2026).
3. Wer hat zuerst geschrieben? Kam die Werbung oder der Anruf zu dir, stopp.
4. Will jemand deinen Bildschirm sehen oder Fernzugriff über Programme wie AnyDesk? Auflegen (Quelle: Verbraucherzentrale, „Vorsicht: Betrügerisches Online-Trading“).

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Keine Anbieter-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der Bitcoin an einer Börse kaufen will und sich vor Betrug schützen möchte.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 55: Aufzaehlung (5 Zeichen eines falschen Admins; Fake-Account mit meinem Namen in der Telegram-Gruppe) ----------
Q_CMC = 'Quelle: CoinMarketCap Academy, „Avoiding Common Crypto Scams on Telegram“'
POSTS['beitrag-55'] = dict(
    date='2026-11-21', fmt='Aufzählung', topic='Falscher Admin in Krypto-Gruppen: 5 Zeichen, an denen du ihn erkennst (Fake-Account mit meinem Namen in der Telegram-Gruppe, geschätzt 4.000 bis 5.000 €; Nutzername prüfen laut CoinMarketCap Academy)',
    slides=[
        s_hook('AUFZÄHLUNG', 'Ein Fake mit meinem Namen. Geschätzt <span style="white-space:nowrap">4.000–5.000 €</span> weg. %s' % A('5&nbsp;Zeichen, an denen du ihn erkennst.'),
               sub='Ich war der echte Admin der Gruppe.', cue='Was in meiner Gruppe passierte &#8594;', size=''),
        s_proof('MEIN FALL', 'Ein zweiter Account, %s' % A('mein Name.'), big='4.000–5.000 €',
                big_sub='geschätzt, aus den Wallets von Mitgliedern.',
                ps=['Ich war Admin in der Telegram-Gruppe eines Coin-Projekts. Ein zweiter Account mit meinem Namen schrieb Mitglieder privat an.',
                    D('Auf meine Fragen nach dem Entwicklerteam kam keine Antwort.')],
                cue='Zeichen 1 ist die erste Nachricht &#8594;'),
        s_point('ZEICHEN 1', 'Er schreibt dir %s' % A('zuerst und privat.'),
                ['Der echte Admin schreibt in der Gruppe, für alle sichtbar.', D('Oft kommt die Nachricht kurz nachdem du dort eine Frage gestellt hast.')],
                src=Q_CMC, size='m', cue='Zeichen 2 steckt im Namen &#8594;'),
        s_point('ZEICHEN 2', 'Der Anzeigename stimmt. %s' % A('Der Nutzername weicht ab.'),
                ['Den Anzeigenamen kann sich jeder geben. Den Nutzernamen mit @ prüfst du Zeichen für Zeichen.', D('Typisch: eine Null statt eines O. Oder das @ steht nur in der Bio.')],
                src=Q_CMC, size='m', cue='Zeichen 3 prüfst du in 5 Sekunden &#8594;'),
        s_point('ZEICHEN 3', 'In der Gruppe hat er %s' % A('nie etwas geschrieben.'),
                ['Kopier seinen Nutzernamen und such ihn in der Gruppe. Kein Treffer, kein Admin.', D('Der echte trägt dort das Admin-Zeichen neben dem Namen.')],
                src=Q_CMC, size='m', cue='Zeichen 4 klingt nach Hilfe &#8594;'),
        s_point('ZEICHEN 4', 'Er hilft dir %s' % A('über einen Link.'),
                ['Eine Seite, auf der du dich anmelden sollst. Sie sieht aus wie das Projekt.', D('Was du dort eingibst, landet beim Fake.')],
                src=Q_CMC, size='m', cue='Zeichen 5 kostet dich alles &#8594;'),
        s_point('ZEICHEN 5', 'Am Ende will er %s' % A('deine 12 Wörter.'),
                ['Seed-Phrase oder privater Schlüssel. Die Frage kommt meist zum Schluss, nach viel Freundlichkeit.', D('Wer danach fragt, will dein Geld. Ohne Ausnahme.')],
                src=Q_CMC, size='m', cue='Alle 5 Zeichen zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Der Admin, der dir privat schreibt, %s' % A('ist selten der Admin.'), 'Dein Merkzettel', [
            'Admin schreibt zuerst und privat? Stopp.',
            'Nutzernamen prüfen, nie den Anzeigenamen.',
            'Nutzernamen in der Gruppe suchen. Kein Treffer, kein Admin.',
            'Link zum Anmelden aus dem Privatchat? Nie öffnen.',
            'Frage nach den 12 Wörtern? Blockieren und melden.',
        ], 'Schick das jemandem, der in Krypto-Gruppen unterwegs ist.'),
    ],
    alts=['Aufzählung: Ein Fake mit meinem Namen, geschätzt 4.000 bis 5.000 Euro weg. 5 Zeichen, an denen du ihn erkennst. Ich war der echte Admin der Gruppe',
          'Mein Fall: geschätzt 4.000 bis 5.000 Euro aus den Wallets von Mitgliedern. Ich war Admin in der Telegram-Gruppe eines Coin-Projekts, ein zweiter Account mit meinem Namen schrieb Mitglieder privat an. Auf meine Fragen nach dem Entwicklerteam kam keine Antwort',
          'Zeichen 1: Er schreibt dir zuerst und privat. Der echte Admin schreibt in der Gruppe, für alle sichtbar. Oft kommt die Nachricht kurz nachdem du dort eine Frage gestellt hast. Quelle: CoinMarketCap Academy',
          'Zeichen 2: Der Anzeigename stimmt, der Nutzername weicht ab. Den Anzeigenamen kann sich jeder geben, den Nutzernamen mit @ prüfst du Zeichen für Zeichen. Typisch: eine Null statt eines O, oder das @ steht nur in der Bio. Quelle: CoinMarketCap Academy',
          'Zeichen 3: In der Gruppe hat er nie etwas geschrieben. Kopier seinen Nutzernamen und such ihn in der Gruppe, kein Treffer, kein Admin. Der echte trägt dort das Admin-Zeichen neben dem Namen. Quelle: CoinMarketCap Academy',
          'Zeichen 4: Er hilft dir über einen Link, eine Seite zum Anmelden, die aussieht wie das Projekt. Was du dort eingibst, landet beim Fake. Quelle: CoinMarketCap Academy',
          'Zeichen 5: Am Ende will er deine 12 Wörter, Seed-Phrase oder privaten Schlüssel. Wer danach fragt, will dein Geld, ohne Ausnahme. Quelle: CoinMarketCap Academy',
          'Merkzettel, der Admin, der dir privat schreibt, ist selten der Admin: Admin schreibt zuerst und privat, stopp; Nutzernamen prüfen, nie den Anzeigenamen; Nutzernamen in der Gruppe suchen, kein Treffer, kein Admin; Link zum Anmelden aus dem Privatchat nie öffnen; Frage nach den 12 Wörtern, blockieren und melden. Schick das jemandem, der in Krypto-Gruppen unterwegs ist'],
    caption='''Plötzlich gab es mich zweimal in meiner eigenen Gruppe. Der zweite wollte nur Geld.

Ich war Admin in der Telegram-Gruppe eines Coin-Projekts. Ein zweiter Account mit meinem Namen schrieb Mitglieder privat an. Danach fehlten in ihren Wallets geschätzt 4.000 bis 5.000 €. Auf meine Fragen nach dem Entwicklerteam kam keine Antwort.

Keiner hatte nachgesehen, ob ich das wirklich bin. Der Name hat gereicht. An diesen 5 Zeichen erkennst du einen falschen Admin in Krypto-Gruppen:

1. Er schreibt dir zuerst und privat. Der echte Admin schreibt in der Gruppe, für alle sichtbar. Oft meldet sich der Fake kurz nachdem du dort eine Frage gestellt hast.
2. Der Anzeigename stimmt, der Nutzername weicht ab. Den Anzeigenamen kann sich jeder geben. Typisch beim Nutzernamen: eine Null statt eines O, oder das @ steht nur in der Bio.
3. In der Gruppe hat er nie etwas geschrieben. Kopier seinen Nutzernamen und such ihn in der Gruppe. Kein Treffer, kein Admin. Der echte trägt dort das Admin-Zeichen neben dem Namen.
4. Er hilft dir über einen Link. Eine Seite zum Anmelden, die aussieht wie das Projekt. Was du dort eingibst, landet beim Fake.
5. Am Ende will er deine 12 Wörter oder deinen privaten Schlüssel. Wer danach fragt, will dein Geld.
(Quelle für 1 bis 5: CoinMarketCap Academy, „3 Minute Tips: Avoiding Common Crypto Scams on Telegram“)

Dein Merkzettel:
– Admin schreibt zuerst und privat? Stopp.
– Nutzernamen prüfen, nie den Anzeigenamen.
– Nutzernamen in der Gruppe suchen. Kein Treffer, kein Admin.
– Link zum Anmelden aus dem Privatchat? Nie öffnen.
– Frage nach den 12 Wörtern? Blockieren und melden.

Keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der in Telegram- oder WhatsApp-Gruppen zu Bitcoin und Krypto unterwegs ist und sich vor Betrug schützen will.

Hat dich in einer Krypto-Gruppe schon mal ein „Admin“ privat angeschrieben? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, der in Krypto-Gruppen unterwegs ist.''')

# ---------- Beitrag 56: Statement-Karussell (erster Kauf peinlich klein, 70.000 $ in einer falschen Wallet-App) ----------
POSTS['beitrag-56'] = dict(
    date='2026-11-22', fmt='Statement-Karussell', topic='Dein erster Krypto-Kauf sollte dir peinlich klein sein (wie viel Geld für den Einstieg; 70.000 $ in einer Wallet-App, die echt aussah; 3 Dinge, die 20 € genauso zeigen)',
    slides=[
        s_hook('STATEMENT', '70.000 $ weg. Darum sollte dein erster Kauf dir %s' % A('peinlich klein sein.'),
               sub='Viele warten, bis sie genug Geld für den Einstieg haben. Ich sage: Fang mit so wenig an, dass du es keinem erzählen willst.',
               cue='Wie meine 70.000 $ verschwanden &#8594;', size=''),
        s_proof('MEIN LEHRGELD', 'Eine Wallet-App, die echt aussah.',
                big='70.000 $', big_sub='weg. Geladen hab ich die App, weil sie echt aussah.',
                cue='Warum die Summe dabei keine Rolle spielt &#8594;'),
        s_point('PUNKT 1', 'Eine Fälschung nimmt %s' % A('alles, was du hineinlegst.'),
                ['Bei 70.000 $ sind es 70.000 $. Bei 20 € sind es 20 €.',
                 D('Ein großer Betrag macht eine App nie echter. Er macht nur den Schaden größer.')],
                cue='Was dir 20 € genauso zeigen &#8594;'),
        s_point('PUNKT 2', 'Jeder Handgriff ist bei 20 € %s' % A('derselbe wie bei 20.000 €.'),
                ['Kaufen. Die Gebühr sehen. In die eigene Wallet schicken. Wieder auszahlen.',
                 D('Jeden Schritt übst du einmal mit Geld, das dir kaum weh tut.')],
                cue='Punkt 3 betrifft deine Nerven &#8594;'),
        s_point('PUNKT 3', 'Mit 20 € siehst du, %s' % A('wie du bei Rot reagierst.'),
                ['Schaust du zehnmal am Tag auf den Kurs? Willst du verkaufen?',
                 D('Diese Antwort kostet dich bei 20 € kaum etwas. Bei deinem Ersparten kostet sie viel.')],
                cue='Und wann darf es mehr werden? &#8594;'),
        s_point('FAIR BLEIBEN', 'Klein heißt %s' % A('nie für immer.'),
                ['Mehr Geld kommt dazu, sobald du jeden Schritt selbst erklären kannst.',
                 D('Bei mir wurde daraus Schritt für Schritt ein einfaches, langfristiges System.')],
                cue='Dein Merkzettel für den ersten Kauf &#8594;', size='m'),
        s_memo('ZUM SPEICHERN', 'Bevor dein erstes Geld fließt, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Erster Kauf: so klein, dass er dir peinlich ist.',
            'Jeden Schritt einmal üben: kaufen, senden, auszahlen.',
            'Neue App oder Plattform? Erst ein kleiner Betrag, dann die Auszahlung testen.',
            'Mehr Geld erst, wenn du jeden Schritt erklären kannst.',
        ], 'Speichere dir das für deinen ersten Kauf.'),
    ],
    alts=['Statement: 70.000 Dollar weg. Darum sollte dein erster Kauf dir peinlich klein sein. Viele warten, bis sie genug Geld für den Einstieg haben. Fang mit so wenig an, dass du es keinem erzählen willst',
          'Mein Lehrgeld: Eine Wallet-App, die echt aussah. 70.000 Dollar weg, geladen hab ich die App, weil sie echt aussah',
          'Punkt 1: Eine Fälschung nimmt alles, was du hineinlegst. Bei 70.000 Dollar sind es 70.000 Dollar, bei 20 Euro sind es 20 Euro. Ein großer Betrag macht eine App nie echter, nur den Schaden größer',
          'Punkt 2: Jeder Handgriff ist bei 20 Euro derselbe wie bei 20.000 Euro. Kaufen, die Gebühr sehen, in die eigene Wallet schicken, wieder auszahlen. Jeden Schritt übst du einmal mit Geld, das dir kaum weh tut',
          'Punkt 3: Mit 20 Euro siehst du, wie du bei Rot reagierst. Schaust du zehnmal am Tag auf den Kurs, willst du verkaufen? Diese Antwort kostet bei 20 Euro kaum etwas, bei deinem Ersparten viel',
          'Fair bleiben: Klein heißt nie für immer. Mehr Geld kommt dazu, sobald du jeden Schritt selbst erklären kannst. Bei mir wurde daraus Schritt für Schritt ein einfaches, langfristiges System',
          'Merkzettel, bevor dein erstes Geld fließt: erster Kauf so klein, dass er dir peinlich ist; jeden Schritt einmal üben, kaufen, senden, auszahlen; neue App oder Plattform, erst ein kleiner Betrag, dann die Auszahlung testen; mehr Geld erst, wenn du jeden Schritt erklären kannst. Speichere dir das für deinen ersten Kauf'],
    caption='''Ab wie viel Geld lohnt sich der Einstieg in Krypto? Ich drehe die Frage um.

Viele Anfänger warten, bis sie genug Geld zusammenhaben. Dann kaufen sie Bitcoin mit einer Summe, die weh tut, und machen jeden Handgriff zum ersten Mal.

Mein Lehrgeld:
– 70.000 $ lagen bei mir in einer Wallet-App, die echt aussah. Geladen hab ich sie genau deshalb.
– Das Geld war weg.

Darum sage ich: Dein erster Kauf sollte dir peinlich klein sein.

1. Eine Fälschung nimmt alles, was du hineinlegst. Bei 70.000 $ sind es 70.000 $, bei 20 € sind es 20 €. Ein großer Betrag macht eine App nie echter.
2. Jeder Handgriff ist bei 20 € derselbe wie bei 20.000 €. Kaufen, die Gebühr sehen, in die eigene Wallet schicken, wieder auszahlen. Du übst ihn einmal mit Geld, das dir kaum weh tut.
3. Mit 20 € siehst du, wie du bei Rot reagierst. Schaust du zehnmal am Tag auf den Kurs? Willst du verkaufen? Die Antwort kostet dich kaum etwas.

Klein heißt nie für immer. Mehr Geld kommt dazu, sobald du jeden Schritt selbst erklären kannst. Bei mir wurde daraus Schritt für Schritt ein einfaches, langfristiges System.

Dein Merkzettel:
– Erster Kauf: so klein, dass er dir peinlich ist.
– Jeden Schritt einmal üben: kaufen, senden, auszahlen.
– Neue App oder Plattform? Erst ein kleiner Betrag, dann die Auszahlung testen.
– Mehr Geld erst, wenn du jeden Schritt erklären kannst.

Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Die 20 € sind ein Beispiel. Für jeden Krypto-Anfänger, der seinen ersten Bitcoin an der Börse kaufen will und sich vor Betrug schützen möchte.

Wie viel war dein erster Krypto-Kauf? Schreib die Zahl in die Kommentare.

Speichere dir das für deinen ersten Kauf.''')

# ---------- Beitrag 57: Gegenueberstellung (Wallet-Drainer: was du siehst vs. dein Schutz; Scam Sniffer 2025) ----------
Q_DRAIN = 'Quelle: Scam Sniffer, Jahresbericht 2025, laut Decrypt'
POSTS['beitrag-57'] = dict(
    date='2026-11-23', fmt='Gegenüberstellung', topic='Phishing-Seiten für Wallets: was du siehst vs. dein Schutz (106.106 Opfer, 83,85 Mio. $ laut Scam Sniffer 2025; Unterschrift statt Passwort)',
    slides=[
        s_vs('DIE FALLE · DEIN SCHUTZ', '106.106 Wallets leer. Der letzte Klick hieß %s' % A('„Bestätigen“.'),
             'WAS DU SIEHST', ['„Gratis-Coins für dich“ per Link', 'Eine Seite wie vom Projekt', 'Ein Knopf: „Wallet verbinden“', '„Bestätigen“, ohne Betrag'],
             'DEIN SCHUTZ', ['Gratis aus einem Link? Fenster zu', 'Adressen gibst du selbst ein', 'Nur selbst geöffnete Seiten verbinden', 'Kein Betrag zu sehen? Abbrechen'],
             'Speichere dir das, bevor der nächste Gratis-Link kommt.', src='Quelle: Scam Sniffer 2025, laut Decrypt (Ethereum und verwandte Netze)'),
    ],
    alts=['Gegenüberstellung, die Falle und dein Schutz: 106.106 Wallets leer, der letzte Klick hieß Bestätigen. Was du siehst: Gratis-Coins für dich per Link; eine Seite wie vom Projekt; ein Knopf Wallet verbinden; Bestätigen, ohne Betrag. Dein Schutz: Gratis aus einem Link, Fenster zu; Adressen gibst du selbst ein; nur selbst geöffnete Seiten verbinden; kein Betrag zu sehen, abbrechen. Quelle: Scam Sniffer, Jahresbericht 2025, laut Decrypt, nur Ethereum und verwandte Netzwerke. Speichere dir das, bevor der nächste Gratis-Link kommt'],
    caption='''Gratis-Coins kosten im Schnitt rund 790 $.

So viel verlor 2025 jedes Opfer einer Phishing-Seite für Wallets, rechnerisch. Scam Sniffer zählte 106.106 Opfer und 83,85 Mio. $ Schaden, nur auf Ethereum und verwandten Netzwerken (Quelle: Scam Sniffer, Jahresbericht 2025, laut Decrypt).

Ein Passwort braucht diese Masche selten. Laut Bericht liefen die meisten Diebstähle über eine Unterschrift in der eigenen Wallet, eine sogenannte Permit- oder Approve-Freigabe.

So läuft die Falle:
– Ein Link verspricht Gratis-Coins, oft als „Airdrop“.
– Die Seite sieht aus wie vom Projekt.
– Ein Knopf: „Wallet verbinden“.
– Ein Fenster: „Bestätigen“. Kein Betrag zu sehen. Die Freigabe gibt der Seite deine Coins.

Dein Schutz:
– Gratis aus einem Link? Fenster zu.
– Adressen gibst du selbst ein.
– Nur selbst geöffnete Seiten verbinden.
– Kein Betrag zu sehen? Abbrechen.

Ich hab 70.000 $ an eine Wallet-App verloren, die echt aussah. Seitdem gilt für mich: Aussehen beweist null.

Keine Anbieter-Empfehlung, keine Coin-Empfehlung. Für jeden Krypto-Anfänger, der eine eigene Wallet nutzt oder seine Bitcoin von der Börse holen will und sich vor Betrug schützen möchte.

Hast du in deiner Wallet schon mal etwas bestätigt, das du kaum lesen konntest? Schreib Ja oder Nein in die Kommentare.

Speichere dir das, bevor der nächste Gratis-Link kommt.''')

# ---------- Beitrag 58: Nischenmythos (Fuer Bitcoin ist es zu spaet; 100 Mio. Satoshi, Panikverkauf Ende 2024, Zeitdruck als Warnzeichen der ESAs) ----------
Q_SAT = 'Quelle: BTC-ECHO Academy, „Satoshi“'
Q_ESA = 'Quelle: EBA, ESMA, EIOPA, Factsheet zu Krypto-Betrug, Dezember 2025'
POSTS['beitrag-58'] = dict(
    date='2026-11-24', fmt='Nischenmythos entlarven', topic='Mythos: „Für Bitcoin ist es zu spät“ (100 Mio. Satoshi pro Bitcoin laut BTC-ECHO; Panikverkauf Ende 2024; „Jetzt oder nie“ als Warnzeichen der EU-Aufsicht)',
    slides=[
        s_hook('MYTHOS', '„Für Bitcoin ist es %s“' % A('zu spät.'),
               sub='Ein Bitcoin hat 100.000.000 Teile. Warum der Satz Anfänger trotzdem Geld kostet.',
               cue='Zuerst, wie groß ein Bitcoin wirklich ist &#8594;', size=''),
        s_proof('DER BELEG', 'Du brauchst %s' % A('keinen ganzen Bitcoin.'),
                big='100.000.000', big_sub='Satoshi stecken in einem Bitcoin. Du kaufst Teile davon, auch mit kleinen Beträgen.',
                src=Q_SAT, cue='Annahme 2 hat mich alle Bitcoin gekostet &#8594;'),
        s_point('MEIN FALL', 'Den richtigen Moment kennt keiner. %s' % A('Ich auch nie.'),
                ['Ende 2024 hab ich alle Bitcoin in Panik verkauft.',
                 D('Entschieden hat mein Gefühl für den Moment. Einen Plan gab es keinen.')],
                cue='Und wer dir den Moment verkaufen will &#8594;'),
        s_point('DIE FALLE', '„Jetzt oder nie“ ist %s' % A('ein Satz von Betrügern.'),
                ['Angebote, die dich zu sofortigem Handeln drängen, nennt die EU-Finanzaufsicht als Warnzeichen für Krypto-Betrug.',
                 D('Wer dir einredet, du kommst zu spät, will, dass du zahlst, bevor du prüfst.')],
                src=Q_ESA, size='m', cue='Wann du wirklich zu spät bist &#8594;'),
        s_point('DIE WAHRHEIT', 'Zu spät bist du nur, wenn du %s' % A('nach dem Kauf verstehst.'),
                ['Ich hab lange gekauft, ohne zu verstehen, was. Meine Verluste kamen daher, nie vom Datum.',
                 D('Erst verstehen, dann kaufen. Die Reihenfolge entscheidet.')],
                size='m', cue='Dein Merkzettel zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Bevor du „zu spät“ denkst, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Ein Bitcoin hat 100 Mio. Teile. Du brauchst keinen ganzen.',
            'Den perfekten Tag kennt keiner.',
            '„Jetzt oder nie“? Stopp. Das ist Druck.',
            'Erst verstehen, dann kaufen.',
        ], 'Schick das jemandem, der glaubt, er ist für Bitcoin zu spät dran.'),
    ],
    alts=['Mythos: Für Bitcoin ist es zu spät. Ein Bitcoin hat 100.000.000 Teile. Warum der Satz Anfänger trotzdem Geld kostet',
          'Der Beleg: Du brauchst keinen ganzen Bitcoin. 100.000.000 Satoshi stecken in einem Bitcoin, du kaufst Teile davon, auch mit kleinen Beträgen. Quelle: BTC-ECHO Academy',
          'Mein Fall: Den richtigen Moment kennt keiner, ich auch nie. Ende 2024 hab ich alle Bitcoin in Panik verkauft. Entschieden hat mein Gefühl für den Moment, einen Plan gab es keinen',
          'Die Falle: Jetzt oder nie ist ein Satz von Betrügern. Angebote, die zu sofortigem Handeln drängen, nennt die EU-Finanzaufsicht als Warnzeichen für Krypto-Betrug. Wer dir einredet, du kommst zu spät, will, dass du zahlst, bevor du prüfst. Quelle: EBA, ESMA, EIOPA, Factsheet zu Krypto-Betrug, Dezember 2025',
          'Die Wahrheit: Zu spät bist du nur, wenn du nach dem Kauf verstehst. Ich hab lange gekauft, ohne zu verstehen, was. Meine Verluste kamen daher, nie vom Datum. Erst verstehen, dann kaufen',
          'Merkzettel, bevor du zu spät denkst: Ein Bitcoin hat 100 Millionen Teile, du brauchst keinen ganzen; den perfekten Tag kennt keiner; jetzt oder nie, stopp, das ist Druck; erst verstehen, dann kaufen. Schick das jemandem, der glaubt, er ist für Bitcoin zu spät dran'],
    caption='''„Den Zug hab ich verpasst.“ Diesen Satz höre ich von Krypto-Anfängern jede Woche.

Der Mythos: Für Bitcoin ist es zu spät.

Hinter dem Satz stecken zwei Annahmen. Du brauchst einen ganzen Bitcoin. Und es gibt den einen richtigen Tag zum Einstieg. Beide halten nie.

Annahme 1, der ganze Bitcoin:
– Ein Bitcoin besteht aus 100.000.000 Satoshi. Ein Satoshi ist 0,00000001 Bitcoin (Quelle: BTC-ECHO Academy, „Satoshi“).
– Du kaufst Teile davon, auch mit kleinen Beträgen.

Annahme 2, der richtige Tag:
– Ende 2024 hab ich alle Bitcoin in Panik verkauft. Entschieden hat mein Gefühl für den Moment, einen Plan gab es keinen.
– Den perfekten Tag kennt keiner. Ich auch nie.

Die Falle dahinter:
– „Jetzt oder nie“ ist ein Satz von Betrügern. Zeitlich begrenzte Angebote, die zu sofortigem Handeln drängen, nennen die EU-Finanzaufsichten EBA, ESMA und EIOPA als Warnzeichen für Krypto-Betrug (Quelle: Factsheet zu Krypto-Betrug, Dezember 2025).
– Wer dir einredet, du kommst zu spät, will, dass du zahlst, bevor du prüfst.

Die Wahrheit: Ich hab lange gekauft, ohne zu verstehen, was. Meine Verluste kamen daher, nie vom Datum. Zu spät bist du nur, wenn du erst nach dem Kauf verstehst.

Dein Merkzettel:
– Ein Bitcoin hat 100 Mio. Teile. Du brauchst keinen ganzen.
– Den perfekten Tag kennt keiner.
– „Jetzt oder nie“? Stopp. Das ist Druck.
– Erst verstehen, dann kaufen.

Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der seinen ersten Bitcoin an der Börse kaufen will und sich vor Betrug schützen möchte.

Hast du schon mal gedacht, du bist für Bitcoin zu spät dran? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, der glaubt, er ist für Bitcoin zu spät dran.''')

# ---------- Beitrag 59: Erfolgsgeschichte (Seed-Phrase am Telefon, ausgedachte Wörter gegeben) ----------
POSTS['beitrag-59'] = dict(
    date='2026-11-25', fmt='Erfolgsgeschichte', topic='Seed-Phrase am Telefon zum „Synchronisieren“ verlangt, ausgedachte Wörter gegeben; damals Bestätigung bei anderen gesucht, heute über 250 Kunden und 4 Zeilen für den nächsten Anruf',
    slides=[
        s_hook('ERFOLGSGESCHICHTE', '12 Wörter hätten meine Wallet geleert. Ich gab ihm %s' % A('12 ausgedachte.'),
               sub='Damals und heute. Was zwischen diesen zwei Versionen von mir lag.', cue='Der Satz, mit dem er sie wollte &#8594;', size=''),
        s_proof('DER ANRUF', 'Er wollte meine Seed-Phrase. %s' % A('Zum „Synchronisieren“.'),
                quote='„Zum Synchronisieren brauche ich kurz Ihre Seed-Phrase.“', quote_from='Anrufer aus der Community eines Mining-Anbieters · Nachgestellt, so lief es',
                ps=[D('Ich gab ihm eine ausgedachte. Er rastete aus.')], cue='Warum ich früher anders reagiert hätte &#8594;'),
        s_point('DAMALS', 'Früher hätte ich %s' % A('gehorcht.'),
                ['Lange hab ich bei anderen nach Bestätigung gesucht. Was ich tun soll, sollten andere sagen.',
                 D('Eine ruhige, sichere Stimme am Telefon hätte mich damals überzeugt.')],
                size='m', cue='Was sich dazwischen verändert hat &#8594;'),
        s_point('DER WENDEPUNKT', 'Ich hab verstanden, %s' % A('was die 12 Wörter sind.'),
                ['Sie sind die Wallet. Wer sie hat, braucht kein Passwort und kein Handy.',
                 D('Kein echter Support fragt danach. Schritt für Schritt wurde aus diesem Verstehen ein einfaches, langfristiges System.')],
                size='m', cue='Wie es heute aussieht &#8594;'),
        s_point('HEUTE', 'Jedes Jahr fünfstellig. %s' % A('Über 250 Kunden.'),
                ['Laut meiner eigenen Rechnung ein fünfstelliger Krypto-Gewinn pro Jahr.',
                 D('Meine Zahl, kein Versprechen für dich.')],
                cue='Was das für dich heißt &#8594;'),
        s_point('FÜR DICH', 'Ich bin kein Genie.',
                ['Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.',
                 D('Und deine 12 Wörter sagst du ab heute keinem Menschen.')],
                cue='Dein Merkzettel für den nächsten Anruf &#8594;'),
        s_memo('ZUM SPEICHERN', 'Wenn jemand deine Wörter will, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Seed-Phrase am Telefon verlangt? Auflegen.',
            '„Synchronisieren“, „verifizieren“, „aktualisieren“: dieselbe Falle.',
            'Kein echter Support fragt nach deinen Wörtern.',
            'Die Wörter gehören auf Papier, nie in ein Gespräch.',
        ], 'Speichere dir das, bevor der nächste Anruf kommt.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['Erfolgsgeschichte: 12 Wörter hätten meine Wallet geleert. Ich gab ihm 12 ausgedachte. Damals und heute, was zwischen diesen zwei Versionen von mir lag',
          'Der Anruf, nachgestellt: Ein Anrufer aus der Community eines Mining-Anbieters will zum Synchronisieren kurz meine Seed-Phrase. Ich gab ihm eine ausgedachte, er rastete aus',
          'Damals: Früher hätte ich gehorcht. Lange hab ich bei anderen nach Bestätigung gesucht, eine ruhige, sichere Stimme am Telefon hätte mich damals überzeugt',
          'Der Wendepunkt: Ich hab verstanden, was die 12 Wörter sind. Sie sind die Wallet, wer sie hat, braucht kein Passwort und kein Handy. Kein echter Support fragt danach. Daraus wurde ein einfaches, langfristiges System',
          'Heute: jedes Jahr fünfstellig, über 250 Kunden. Laut meiner eigenen Rechnung ein fünfstelliger Krypto-Gewinn pro Jahr. Meine Zahl, kein Versprechen für dich',
          'Für dich: Ich bin kein Genie. Wenn ich das nach 70.000 Dollar Verlust geschafft habe, schaffst du den sicheren Einstieg auch. Deine 12 Wörter sagst du ab heute keinem Menschen',
          'Merkzettel, wenn jemand deine Wörter will: Seed-Phrase am Telefon verlangt, auflegen; synchronisieren, verifizieren, aktualisieren ist dieselbe Falle; kein echter Support fragt nach deinen Wörtern; die Wörter gehören auf Papier, nie in ein Gespräch. Speichere dir das, bevor der nächste Anruf kommt',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Ein Betrüger hat sich am Telefon über mich aufgeregt. Das war einer meiner besten Tage mit Krypto.

Ich weiß, wie es dir geht. Eine Stimme klingt freundlich und sicher. Sie hat eine Lösung für etwas, das du kaum verstehst. Mitmachen fühlt sich leichter an als nachfragen.

Der Anruf:
– In der Community eines Mining-Anbieters meldete sich jemand am Telefon.
– Er wollte meine Seed-Phrase, die 12 Wörter meiner Wallet. Zum „Synchronisieren“.
– Ich gab ihm eine ausgedachte.
– Er rastete aus.

Damals:
– Lange hab ich bei anderen nach Bestätigung gesucht. Was ich tun soll, sollten andere sagen.
– Eine ruhige, sichere Stimme am Telefon hätte mich damals überzeugt.

Der Wendepunkt:
– Ich hab Schritt für Schritt verstanden, was ich kaufe und was eine Wallet ist.
– Die 12 Wörter sind die Wallet. Wer sie hat, braucht kein Passwort und kein Handy.
– Kein echter Support fragt danach.
– Daraus wurde ein einfaches, langfristiges System.

Heute mache ich laut meiner eigenen Rechnung jedes Jahr einen fünfstelligen Krypto-Gewinn. Dazu über 250 Kunden. Meine Zahl, kein Versprechen für dich.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Dein Merkzettel:
– Seed-Phrase am Telefon verlangt? Auflegen.
– „Synchronisieren“, „verifizieren“, „aktualisieren“: dieselbe Falle.
– Kein echter Support fragt nach deinen Wörtern.
– Die Wörter gehören auf Papier, nie in ein Gespräch.

Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin in einer eigenen Wallet hat oder von der Börse holen will und sich vor Betrug schützen möchte.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 60: Visueller Post (Ablauf mit Pfeilen: Rückhol-Betrug in 5 Stufen, Fall Thomas) ----------
Q_VZH = 'Quelle Stufen 3 bis 5: Verbraucherzentrale Hessen, laut dpa, 07.05.2026'
POSTS['beitrag-60'] = dict(
    date='2026-11-26', fmt='Visueller Post', topic='Ablauf mit Pfeilen: Rückhol-Betrug in 5 Stufen, vom ersten Verlust bis zur Stille (Fall Thomas, 40.000 $, 2,08 BTC „ausgesetzt“; Verbraucherzentrale Hessen; eigene Gebühr vor der Auszahlung)',
    slides=[
        s_flow('ECHTER FALL · NAME GEÄNDERT', '40.000 $ verloren. Dann kommt der Retter. %s' % A('5 Stufen bis zur Stille.'), [
            ('Der erste Verlust', 'Thomas verlor beim Online-Trading nach eigener Aussage rund 40.000 $.'),
            ('Der Retter schreibt zuerst', 'Bei Thomas: eine Kanzlei „im Auftrag der britischen Finanzaufsicht“, ein „BaFin Team“.'),
            ('Die gute Nachricht', 'Dein Geld sei „entdeckt oder sichergestellt“. Bei Thomas: 2,08 BTC „ausgesetzt“.'),
            ('Erst zahlen, dann Auszahlung', 'Steuern, Gebühren, Bearbeitungskosten. Oder Ausweis und Stromrechnung.'),
            ('Stille', 'Nach der Überweisung ist der Kontakt weg. Das Geld auch.'),
        ], 'Schick das jemandem, der schon Geld an Betrüger verloren hat.',
            sub='Der zweite Betrug kommt nach dem ersten. So läuft er, Stufe für Stufe.', src=Q_VZH, hi=3),
    ],
    alts=['Ablauf mit Pfeilen, echter Fall, Name geändert: 40.000 Dollar verloren, dann kommt der Retter, 5 Stufen bis zur Stille. Der zweite Betrug kommt nach dem ersten. 1 Der erste Verlust: Thomas verlor beim Online-Trading nach eigener Aussage rund 40.000 Dollar. 2 Der Retter schreibt zuerst: bei Thomas eine Kanzlei, angeblich im Auftrag der britischen Finanzaufsicht und ein BaFin Team. 3 Die gute Nachricht: Dein Geld sei entdeckt oder sichergestellt, bei Thomas 2,08 BTC ausgesetzt. 4 Erst zahlen, dann Auszahlung: Steuern, Gebühren, Bearbeitungskosten, oder Ausweis und Stromrechnung. 5 Stille: Nach der Überweisung ist der Kontakt weg, das Geld auch. Quelle Stufen 3 bis 5: Verbraucherzentrale Hessen, laut dpa. Schick das jemandem, der schon Geld an Betrüger verloren hat'],
    caption='''Wer einmal Geld verloren hat, steht auf einer Liste. Auf dieser Liste stehen die Retter.

Echter Fall aus meiner Community, Name geändert, veröffentlicht mit Zustimmung. Thomas hat beim Online-Trading nach eigener Aussage rund 40.000 $ verloren. Seitdem bekommt er Mails, die ihm helfen wollen. Jede leitet er mir weiter und fragt: echt?

Die 5 Stufen des Rückhol-Betrugs:
1. Der erste Verlust. Bei Thomas rund 40.000 $.
2. Der Retter schreibt zuerst. Bei Thomas eine angebliche Londoner Kanzlei „im Auftrag der britischen Finanzaufsicht“ und ein „BaFin Team“, das die echte BaFin-Seite verlinkt.
3. Die gute Nachricht. Das Geld sei „entdeckt oder sichergestellt“. Bei Thomas meldete ein „Blockchain Support“ 2,08 BTC, die angeblich ausgesetzt sind.
4. Erst zahlen, dann Auszahlung. Vorher werden Steuern, Gebühren oder Bearbeitungskosten fällig. Bei Thomas wollte der „Blockchain Support“ Ausweis und Stromrechnung.
5. Stille. Nach der Überweisung verschwindet der Kontakt (Quelle für 3 bis 5: Verbraucherzentrale Hessen, laut dpa, 07.05.2026).

Stufe 4 kenne ich selbst. Ein Kontakt auf Instagram wollte vor meiner Auszahlung eine „Netzwerkgebühr“. Ich hab gezahlt. Die Auszahlung kam nie.

Was ich daraus mitnehme:
– Wer nach einem Verlust zuerst schreibt, will etwas von dir.
– Wer Geld zurückholt, verlangt vorher keins.
– Ausweis und Stromrechnung schickst du auf keine Mail hin.

Keine Anbieter-Empfehlung, keine Rückhol-Versprechen. Für jeden Krypto-Anfänger, der schon Geld mit Bitcoin, an einer Börse oder in einer Wallet verloren hat und sich vor dem zweiten Betrug schützen will.

An welcher Stufe hättest du gemerkt, dass es Betrug ist? Schreib die Zahl in die Kommentare.

Schick das jemandem, der schon Geld an Betrüger verloren hat.''')

# ---------- Beitrag 61: Frage an die Zielgruppe (Coin wegen eines bekannten Gesichts gekauft? Influencer-Coin 5.000 $, LIBRA laut Nansen) ----------
POSTS['beitrag-61'] = dict(
    date='2026-11-27', fmt='Frage an die Zielgruppe', topic='Hand aufs Herz: Schon mal einen Coin gekauft, weil ein bekanntes Gesicht dafür warb? (Influencer-Coin 5.000 $, LIBRA: 86 % der Käufer mit Verlust laut Nansen)',
    slides=[
        s_question('FRAGE AN DICH', 'Hand aufs Herz', 'Hast du schon mal einen Coin gekauft, weil ein %s dafür geworben hat?' % A('bekanntes Gesicht'),
                   'Ich fange an: Ja. Seitdem schaue ich auf den Coin, nie auf das Gesicht.',
                   'Schick das jemandem, der Coins aus dem Feed kauft.',
                   pre='5.000 $ weg. Geworben hatte ein Influencer.'),
    ],
    alts=['Hand aufs Herz: 5.000 Dollar weg, geworben hatte ein Influencer. Hast du schon mal einen Coin gekauft, weil ein bekanntes Gesicht dafür geworben hat? Ich fange an: Ja. Seitdem schaue ich auf den Coin, nie auf das Gesicht. Schick das jemandem, der Coins aus dem Feed kauft'],
    caption='''Ein Gesicht im Feed leiht dir Vertrauen. Wissen über den Coin leiht es dir nie.

Ich fange an: Ich hab 5.000 $ in einen Influencer-Coin gesteckt. Das Gesicht kannte ich. Den Coin kannte ich kaum. Das Geld ist weg.

Kein Einzelfall:
– LIBRA wurde durch einen Post des Präsidenten von Argentinien bekannt.
– 86 % der Käufer verkauften mit Verlust, zusammen rund 251 Mio. $ (Quelle: Nansen Research, Februar 2025; gezählt wurden Wallets mit über 1.000 $ Gewinn oder Verlust).

Was ein Gesicht dir nie zeigt:
– Wer den Coin gebaut hat.
– Wer wie viel davon hält.
– Ob du ihn in zwei Sätzen erklären kannst.

Heute schaue ich auf den Coin, nie auf das Gesicht. Fehlt eine Antwort, bleibt mein Geld, wo es ist.

Keine Coin-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der im Feed auf Bitcoin, Memecoins und Promi-Coins stößt und sich vor Betrug schützen will.

Ich will wissen, wie es bei dir war. Hast du schon mal wegen eines bekannten Gesichts gekauft? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, der Coins aus dem Feed kauft.''')

# ---------- Beitrag 62: Schritt-fuer-Schritt (Geldentwertung: 100 € aus 2020 sind 82 €; 14 Nullen in Venezuela; mein System grob in 3 Schritten) ----------
Q_DESTATIS = 'Quelle: Statistisches Bundesamt, Verbraucherpreisindex 2025 (2020 = 100: 121,9). Eigene Rechnung.'
POSTS['beitrag-62'] = dict(
    date='2026-12-01', fmt='Schritt-für-Schritt-Anleitung', topic='Geldentwertung: Von 100 € aus 2020 sind 82 € Kaufkraft übrig, in Venezuela 14 Nullen; mein System grob in 3 Schritten (Destatis, ORF, 70.000 $, Panikverkauf Ende 2024)',
    slides=[
        s_hook('SCHRITT FÜR SCHRITT', 'Von 100 € aus 2020 sind 82 € übrig. Ohne Crash. Mein Erspartes folgt heute %s' % A('3 Schritten.'),
               sub='Mein System, grob. Die Tiefe im Training.', cue='Woher die 82 € kommen &#8594;', size=''),
        s_proof('DER BELEG', 'Gleiches Geld, weniger Einkauf.', big='82 €',
                big_sub='kaufen heute so viel wie 100 € im Jahr 2020.',
                ps=['Die Verbraucherpreise lagen 2025 im Schnitt 21,9 % über 2020.',
                    D('Der Kontostand bleibt gleich. Der Einkaufswagen wird leerer.')],
                src=Q_DESTATIS, cue='Wo ich lebe, ging es schneller &#8594;'),
        s_point('WO ICH LEBE', 'Venezuela hat seit 2008 %s gestrichen.' % A('14 Nullen'),
                ['2008 drei, 2018 fünf, 2021 sechs. Preise stehen hier in Dollar, Krypto ist Alltag.',
                 D('Trotzdem hat mich Krypto zuerst viel Geld gekostet. Weil ich ohne Plan gekauft hab.')],
                src=Q_ORF, cue='Schritt 1 kostet kein Geld &#8594;'),
        s_point('SCHRITT 1 VON 3', 'Verstehen, %s' % A('bevor ich kaufe.'),
                ['Ich kaufe nur, was ich in zwei Sätzen erklären kann.',
                 D('Ohne diesen Schritt hab ich 70.000 $ an eine Wallet-App verloren, die echt aussah.')],
                cue='Schritt 2 nimmt dem Puls die Entscheidung ab &#8594;'),
        s_point('SCHRITT 2 VON 3', 'Fester Tag, %s' % A('feste Summe.'),
                ['Ich rate keinen besten Tag. Der Kalender entscheidet, nie der Puls.',
                 D('Ende 2024 hab ich ohne Plan alle Bitcoin in Panik verkauft. Seitdem steht der Plan vorher fest.')],
                cue='Schritt 3 entscheidet, wem das Geld gehört &#8594;'),
        s_point('SCHRITT 3 VON 3', 'Der Schlüssel liegt %s' % A('bei mir.'),
                ['Was lange bleiben soll, ziehe ich von der Börse in meine eigene Wallet.',
                 D('Wer den Schlüssel hält, hat das Geld. Auf der Börse ist das die Börse.')],
                cue='Dein Merkzettel in 4 Zeilen &#8594;'),
        s_memo('ZUM SPEICHERN', 'Drei Schritte, %s' % A('bevor dein Erspartes umzieht.'), 'Dein Merkzettel', [
            'Nur kaufen, was du in zwei Sätzen erklären kannst.',
            'Fester Tag, feste Summe. Kein Raten.',
            'Was lange bleibt, liegt in deiner eigenen Wallet.',
            'Krypto schwankt stark. Nie das Geld für die Miete.',
        ], 'Speichere dir das für deinen ersten Kauf.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['Schritt für Schritt: Von 100 Euro aus 2020 sind 82 Euro übrig, ohne Crash. Mein Erspartes folgt heute 3 Schritten. Mein System, grob, die Tiefe im Training',
          'Der Beleg: 82 Euro kaufen heute so viel wie 100 Euro im Jahr 2020. Die Verbraucherpreise lagen 2025 im Schnitt 21,9 Prozent über 2020. Der Kontostand bleibt gleich, der Einkaufswagen wird leerer. Quelle: Statistisches Bundesamt, Verbraucherpreisindex 2025, eigene Rechnung',
          'Wo ich lebe: Venezuela hat seit 2008 14 Nullen gestrichen, 2008 drei, 2018 fünf, 2021 sechs. Preise stehen hier in Dollar, Krypto ist Alltag. Trotzdem hat mich Krypto zuerst viel Geld gekostet, weil ich ohne Plan gekauft hab. Quelle: ORF',
          'Schritt 1 von 3: Verstehen, bevor ich kaufe. Ich kaufe nur, was ich in zwei Sätzen erklären kann. Ohne diesen Schritt hab ich 70.000 Dollar an eine Wallet-App verloren, die echt aussah',
          'Schritt 2 von 3: Fester Tag, feste Summe. Ich rate keinen besten Tag, der Kalender entscheidet, nie der Puls. Ende 2024 hab ich ohne Plan alle Bitcoin in Panik verkauft',
          'Schritt 3 von 3: Der Schlüssel liegt bei mir. Was lange bleiben soll, ziehe ich von der Börse in meine eigene Wallet. Wer den Schlüssel hält, hat das Geld',
          'Merkzettel, drei Schritte, bevor dein Erspartes umzieht: nur kaufen, was du in zwei Sätzen erklären kannst; fester Tag, feste Summe, kein Raten; was lange bleibt, liegt in deiner eigenen Wallet; Krypto schwankt stark, nie das Geld für die Miete. Speichere dir das für deinen ersten Kauf',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Dein Kontostand ist seit 2020 gleich geblieben. Dein Einkauf ist kleiner geworden.

Die Zahl dazu: Die Verbraucherpreise in Deutschland lagen 2025 im Schnitt 21,9 % über 2020. Von 100 € aus 2020 sind damit rund 82 € Kaufkraft übrig (Quelle: Statistisches Bundesamt, Verbraucherpreisindex 2025, Basis 2020 = 100: 121,9; eigene Rechnung). Ohne Crash, ohne Krise.

Ich lebe in Venezuela. Hier ging es schneller: Seit 2008 wurden vom Bolívar 14 Nullen gestrichen, 2008 drei, 2018 fünf, 2021 sechs (Quelle: ORF, „Venezuela streicht sechs Nullen aus seiner Währung“, 2021). Preise stehen hier in Dollar, Krypto ist Alltag.

Trotzdem hat mich Krypto zuerst viel Geld gekostet. Ich hab gekauft, ohne zu verstehen, was. Erst danach wurde daraus Schritt für Schritt ein einfaches, langfristiges System.

Mein System, grob in 3 Schritten:
1. Verstehen, bevor ich kaufe. Ich kaufe nur, was ich in zwei Sätzen erklären kann. Ohne diesen Schritt hab ich 70.000 $ an eine Wallet-App verloren, die echt aussah.
2. Fester Tag, feste Summe. Ich rate keinen besten Tag. Ende 2024 hab ich ohne Plan alle Bitcoin in Panik verkauft. Seitdem steht der Plan vorher fest.
3. Der Schlüssel liegt bei mir. Was lange bleiben soll, ziehe ich von der Börse in meine eigene Wallet. Wer den Schlüssel hält, hat das Geld.

Dein Merkzettel:
– Nur kaufen, was du in zwei Sätzen erklären kannst.
– Fester Tag, feste Summe. Kein Raten.
– Was lange bleibt, liegt in deiner eigenen Wallet.
– Krypto schwankt stark. Nie das Geld für die Miete.

Bitcoin ersetzt bei mir kein Konto. Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der sich um sein Erspartes sorgt, seinen ersten Bitcoin an der Börse kaufen will und sich vor Betrug schützen möchte.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Das kostenlose Training findest du im Link in meiner Bio.

''' + TAGS)

# ---------- Beitrag 63: FAQ (Kann man Bitcoin hacken? 3 Tueren: Boerse, App, Mensch; Chainalysis 2025) ----------
Q_CHA = 'Quelle: Chainalysis, laut The Block, 18.12.2025'
POSTS['beitrag-63'] = dict(
    date='2026-12-02', fmt='FAQ beantworten', topic='FAQ: „Kann man Bitcoin hacken?“ 3,4 Mrd. $ Krypto 2025 gestohlen, die Diebe kamen durch 3 Türen: Börse, App, Mensch (Chainalysis laut The Block; gefälschte Wallet-App 70.000 $; Seed-Phrase am Telefon)',
    slides=[
        s_hook('FAQ', '„Kann man Bitcoin hacken?“ 3,4 Mrd. $ wurden 2025 gestohlen. Die Diebe kamen durch %s' % A('3 Türen.'),
               sub='Meine 70.000 $ gingen durch Tür 2.', cue='Woher die 3,4 Mrd. $ kommen &#8594;', size=''),
        s_proof('DER BELEG', 'Den größten Teil holten Diebe %s' % A('aus einer Börse.'), big='3,4 Mrd. $',
                big_sub='Krypto wurden 2025 gestohlen. Ein einziger Hack bei einer Börse brachte rund 1,4 Mrd. $.',
                ps=[D('Dazu rund 158.000 Fälle bei privaten Wallets, mindestens 80.000 Menschen.')],
                src=Q_CHA, cue='Tür 1 liegt außerhalb deiner Hand &#8594;'),
        s_point('TÜR 1 VON 3', 'Die %s' % A('Börse.'),
                ['Liegt dein Bitcoin auf der Börse, hält sie den Schlüssel.',
                 D('Wird sie gehackt, steckst du mit drin. Was dort liegt, ist ein Versprechen des Anbieters.')],
                size='m', cue='Tür 2 hat mich 70.000 $ gekostet &#8594;'),
        s_point('TÜR 2 VON 3', 'Die %s' % A('App.'),
                ['Ich hab eine Wallet-App geladen, weil sie echt aussah. 70.000 $ weg.',
                 D('Gehackt wurde dabei keine Blockchain. Die Tür hab ich selbst aufgemacht.')],
                size='m', cue='Tür 3 klingt freundlich &#8594;'),
        s_point('TÜR 3 VON 3', 'Der %s' % A('Mensch.'),
                ['Am Telefon wollte einer meine 12 Wörter. Zum „Synchronisieren“. Ich gab ihm ausgedachte.',
                 D('Wer deine Wörter hat, braucht keinen Hack. Er gibt sie einfach ein.')],
                size='m', cue='Die Frage, die wirklich zählt &#8594;'),
        s_point('DIE ANTWORT', 'Frag statt „Ist Bitcoin sicher?“ lieber: %s' % A('Wer hält meinen Schlüssel?'),
                ['Bei meinen 70.000 $ lief alles über die App, nie über die Blockchain.',
                 D('Wer seine drei Türen kennt, schützt sein Geld. Schritt für Schritt wurde daraus mein einfaches, langfristiges System.')],
                size='m', cue='Deine 3 Türen zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Drei Türen, %s' % A('drei Fragen.'), 'Dein Merkzettel', [
            'Börse: Liegt dort nur, was ich gerade brauche?',
            'App: Kommt der Download-Link vom Anbieter selbst?',
            'Mensch: Will jemand meine 12 Wörter? Auflegen.',
        ], 'Speichere dir das für deinen ersten Kauf.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['FAQ: Kann man Bitcoin hacken? 3,4 Milliarden Dollar wurden 2025 gestohlen. Die Diebe kamen durch 3 Türen. Meine 70.000 Dollar gingen durch Tür 2',
          'Der Beleg: 3,4 Milliarden Dollar Krypto wurden 2025 gestohlen, ein einziger Hack bei einer Börse brachte rund 1,4 Milliarden Dollar. Dazu rund 158.000 Fälle bei privaten Wallets, mindestens 80.000 Menschen. Quelle: Chainalysis, laut The Block, 18.12.2025',
          'Tür 1 von 3: Die Börse. Liegt dein Bitcoin auf der Börse, hält sie den Schlüssel. Wird sie gehackt, steckst du mit drin. Was dort liegt, ist ein Versprechen des Anbieters',
          'Tür 2 von 3: Die App. Ich hab eine Wallet-App geladen, weil sie echt aussah, 70.000 Dollar weg. Gehackt wurde dabei keine Blockchain, die Tür hab ich selbst aufgemacht',
          'Tür 3 von 3: Der Mensch. Am Telefon wollte einer meine 12 Wörter zum Synchronisieren, ich gab ihm ausgedachte. Wer deine Wörter hat, braucht keinen Hack, er gibt sie einfach ein',
          'Die Antwort: Frag statt ist Bitcoin sicher lieber, wer hält meinen Schlüssel. Bei meinen 70.000 Dollar lief alles über die App, nie über die Blockchain. Wer seine drei Türen kennt, schützt sein Geld',
          'Merkzettel, drei Türen, drei Fragen: Börse, liegt dort nur, was ich gerade brauche; App, kommt der Download-Link vom Anbieter selbst; Mensch, will jemand meine 12 Wörter, auflegen. Speichere dir das für deinen ersten Kauf',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Meine 70.000 $ hat kein Hacker geholt. Ich hab sie selbst rausgetragen.

„Kann man Bitcoin hacken?“ Diese Frage stellen mir Krypto-Anfänger immer wieder. Dahinter steckt die Angst: Ich kaufe, und morgen ist alles weg.

Ich weiß, wie es dir geht. Mir ging es genauso. Ich hab auf die Technik geschaut. Gestohlen wurde mein Geld an einer ganz anderen Stelle.

Die Zahl dazu: 2025 wurden rund 3,4 Mrd. $ Krypto gestohlen. Ein einziger Hack bei einer Börse brachte rund 1,4 Mrd. $. Dazu kamen rund 158.000 Fälle bei privaten Wallets mit mindestens 80.000 Betroffenen (Quelle: Chainalysis, laut The Block, 18.12.2025).

Die 3 Türen, durch die die Diebe kommen:
1. Die Börse. Liegt dein Bitcoin dort, hält sie den Schlüssel. Wird sie gehackt, steckst du mit drin.
2. Die App. Ich hab eine Wallet-App geladen, weil sie echt aussah. 70.000 $ weg. Gehackt wurde dabei keine Blockchain.
3. Der Mensch. Am Telefon wollte einer meine 12 Wörter, zum „Synchronisieren“. Ich gab ihm ausgedachte. Wer deine Wörter hat, braucht keinen Hack.

Die bessere Frage lautet darum: Wer hält meinen Schlüssel?

Dein Merkzettel:
– Börse: Liegt dort nur, was ich gerade brauche?
– App: Kommt der Download-Link vom Anbieter selbst?
– Mensch: Will jemand meine 12 Wörter? Auflegen.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin an einer Börse kaufen oder in einer eigenen Wallet halten will und sich vor Betrug schützen möchte.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 64: Aufzaehlung (Die 5 Phasen, die ich als Krypto-Anfaenger durchlebt hab, je ein Satz zum Erkennen) ----------
POSTS['beitrag-64'] = dict(
    date='2026-12-03', fmt='Aufzählung', topic='Die 5 Phasen, die ich als Krypto-Anfänger durchlebt hab, und der Satz, an dem du jede erkennst (Influencer-Coin 5.000 $, Cloud-Mining 4.000 bis 5.000 $, Bestätigungssuche, Panikverkauf Ende 2024, Verstehen)',
    slides=[
        s_hook('AUFZÄHLUNG', '5.000 $ weg in Phase 1. Alle Bitcoin verkauft in Phase 4. %s' % A('Die 5 Phasen, die ich als Anfänger durchlebt hab.'),
               sub='Und der Satz, an dem du jede Phase erkennst.', cue='Phase 1 beginnt mit einem Gesicht &#8594;', size=''),
        s_point('PHASE 1 VON 5', 'Der %s' % A('Hype.'),
                ['Ich hab 5.000 $ in einen Influencer-Coin gesteckt. Das Gesicht kannte ich, den Coin kaum.',
                 D('Der Satz dazu: „Den kennt doch jeder.“')],
                size='m', cue='Phase 2 verspricht dir Ruhe &#8594;'),
        s_point('PHASE 2 VON 5', 'Die %s' % A('feste Zahl.'),
                ['4.000 bis 5.000 $ in ein Cloud-Mining mit festen Renditen.',
                 D('Der Satz dazu: „Jeden Monat fest, egal was der Kurs macht.“')],
                size='m', cue='Phase 3 hat bei mir am längsten gedauert &#8594;'),
        s_point('PHASE 3 VON 5', 'Die Suche nach %s' % A('einem Ja.'),
                ['Lange hab ich bei anderen nach Bestätigung gesucht. Entscheiden sollten die.',
                 D('Der Satz dazu: „Was meint ihr, soll ich?“')],
                size='m', cue='Phase 4 hat mich alle Bitcoin gekostet &#8594;'),
        s_point('PHASE 4 VON 5', 'Die %s' % A('Panik.'),
                ['Ende 2024 hab ich alle Bitcoin in Panik verkauft. Einen Plan für rote Tage gab es keinen.',
                 D('Der Satz dazu: „Morgen wird es schlimmer.“')],
                size='m', cue='Phase 5 hat alles gedreht &#8594;'),
        s_point('PHASE 5 VON 5', 'Das %s' % A('Verstehen.'),
                ['Schritt für Schritt hab ich selbst verstanden, was ich kaufe. Daraus wurde ein einfaches, langfristiges System.',
                 D('Der Satz dazu: „Was genau kaufe ich hier?“')],
                size='m', cue='Alle 5 Sätze zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'An diesen Sätzen erkennst du %s' % A('deine Phase.'), 'Dein Merkzettel', [
            '„Den kennt doch jeder.“ Phase 1.',
            '„Jeden Monat fest.“ Phase 2.',
            '„Was meint ihr, soll ich?“ Phase 3.',
            '„Morgen wird es schlimmer.“ Phase 4.',
            '„Was genau kaufe ich hier?“ Phase 5.',
        ], 'Speichere dir das und schau nach, in welcher Phase du gerade steckst.'),
    ],
    alts=['Aufzählung: 5.000 Dollar weg in Phase 1, alle Bitcoin verkauft in Phase 4. Die 5 Phasen, die ich als Anfänger durchlebt hab, und der Satz, an dem du jede Phase erkennst',
          'Phase 1 von 5: Der Hype. Ich hab 5.000 Dollar in einen Influencer-Coin gesteckt, das Gesicht kannte ich, den Coin kaum. Der Satz dazu: Den kennt doch jeder',
          'Phase 2 von 5: Die feste Zahl. 4.000 bis 5.000 Dollar in ein Cloud-Mining mit festen Renditen. Der Satz dazu: Jeden Monat fest, egal was der Kurs macht',
          'Phase 3 von 5: Die Suche nach einem Ja. Lange hab ich bei anderen nach Bestätigung gesucht, entscheiden sollten die. Der Satz dazu: Was meint ihr, soll ich',
          'Phase 4 von 5: Die Panik. Ende 2024 hab ich alle Bitcoin in Panik verkauft, einen Plan für rote Tage gab es keinen. Der Satz dazu: Morgen wird es schlimmer',
          'Phase 5 von 5: Das Verstehen. Schritt für Schritt hab ich selbst verstanden, was ich kaufe, daraus wurde ein einfaches, langfristiges System. Der Satz dazu: Was genau kaufe ich hier',
          'Merkzettel, an diesen Sätzen erkennst du deine Phase: Den kennt doch jeder, Phase 1; jeden Monat fest, Phase 2; was meint ihr, soll ich, Phase 3; morgen wird es schlimmer, Phase 4; was genau kaufe ich hier, Phase 5. Speichere dir das und schau nach, in welcher Phase du gerade steckst'],
    caption='''Vier Phasen haben mich Geld gekostet. Erst die fünfte hat alles gedreht.

Ich weiß, wie es dir geht. Am Anfang fühlt sich jeder Schritt richtig an. Was schiefging, siehst du erst im Rückblick.

Mir ging es genauso. Als Krypto-Anfänger bin ich durch diese 5 Phasen gegangen. Jede hat einen Satz, an dem du sie erkennst:

1. Der Hype. Ich hab 5.000 $ in einen Influencer-Coin gesteckt. Das Gesicht kannte ich, den Coin kaum. Der Satz: „Den kennt doch jeder.“
2. Die feste Zahl. 4.000 bis 5.000 $ in ein Cloud-Mining mit festen Renditen. Der Satz: „Jeden Monat fest, egal was der Kurs macht.“
3. Die Suche nach einem Ja. Lange hab ich bei anderen nach Bestätigung gesucht. Der Satz: „Was meint ihr, soll ich?“
4. Die Panik. Ende 2024 hab ich alle Bitcoin in Panik verkauft. Einen Plan für rote Tage gab es keinen. Der Satz: „Morgen wird es schlimmer.“
5. Das Verstehen. Schritt für Schritt hab ich selbst verstanden, was ich kaufe. Daraus wurde ein einfaches, langfristiges System. Der Satz: „Was genau kaufe ich hier?“

Das habe ich herausgefunden: Phase 1 bis 4 musst du nie selbst bezahlen. Du kannst mit der Frage aus Phase 5 anfangen.

Dein Merkzettel:
– „Den kennt doch jeder.“ Phase 1.
– „Jeden Monat fest.“ Phase 2.
– „Was meint ihr, soll ich?“ Phase 3.
– „Morgen wird es schlimmer.“ Phase 4.
– „Was genau kaufe ich hier?“ Phase 5.

Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin kaufen will, sich vor Betrug schützen möchte und Gier, Panik und die Informationsflut kennt.

In welcher Phase steckst du gerade? Schreib die Zahl in die Kommentare.

Speichere dir das und schau nach, in welcher Phase du gerade steckst.''')

# ---------- Beitrag 65: Statement-Karussell (Bitcoin fiel 2022 um 65 %; Schwankungen aushalten, Panikverkauf Ende 2024) ----------
Q_BTC22 = 'Quelle: The Block, 28.12.2022; 2018: Arcane Research, laut CryptoSlate'
POSTS['beitrag-65'] = dict(
    date='2026-12-04', fmt='Statement-Karussell', topic='Bitcoin fiel 2022 um 65 %: Haut dich das um, kauf keinen, oder nur so wenig, dass minus die Hälfte dich kalt lässt (The Block; Panikverkauf Ende 2024; Schwankungen aushalten)',
    slides=[
        s_hook('STATEMENT', 'Bitcoin fiel 2022 um 65 %%. Haut dich das um, %s' % A('kauf keinen.'),
               sub='Klingt hart. Warum ich das trotzdem sage und was du stattdessen tun kannst.',
               cue='Zuerst die Zahl, die jeder vergisst &#8594;', size=''),
        s_proof('DER BELEG', 'Ein Jahr, %s' % A('zwei Drittel weg.'),
                big='&minus;65 %', big_sub='Bitcoin im Jahr 2022. Im Jahr 2018 waren es sogar &minus;73 %.',
                src=Q_BTC22, cue='Was so ein Minus mit mir gemacht hat &#8594;'),
        s_point('MEIN FALL', 'Ende 2024 hab ich %s' % A('alle Bitcoin in Panik verkauft.'),
                ['Einen Plan für rote Tage hatte ich keinen.',
                 D('Das Minus auf dem Bildschirm war schneller als jeder Gedanke.')],
                size='m', cue='Darum stelle ich dir vor dem Kauf diese Frage &#8594;'),
        s_point('DIE FRAGE', 'Was tust du, wenn dein Geld %s' % A('um die Hälfte fällt?'),
                ['Verkaufen, nachkaufen oder liegen lassen. Entscheide es heute, bevor es passiert.',
                 D('Wer erst bei Rot entscheidet, entscheidet mit Angst.')],
                size='m', cue='Und wenn deine Antwort „verkaufen“ ist &#8594;'),
        s_point('FAIR BLEIBEN', 'Dann kauf %s' % A('kleiner, nie größer.'),
                ['Nimm nur so viel, dass dich minus die Hälfte kalt lässt.',
                 D('Krypto schwankt stark. Das Geld für die Miete gehört nie hinein.')],
                size='m', cue='Dein Merkzettel für rote Tage &#8594;'),
        s_memo('ZUM SPEICHERN', 'Bevor du kaufst, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Bitcoin fiel 2022 um 65 %. Rechne damit.',
            'Deine Antwort für rote Tage steht vor dem Kauf fest.',
            'Nur so viel, dass minus die Hälfte dich kalt lässt.',
            'Nie das Geld für die Miete.',
        ], 'Speichere dir das, bevor der nächste rote Tag kommt.'),
    ],
    alts=['Statement: Bitcoin fiel 2022 um 65 Prozent. Haut dich das um, kauf keinen. Klingt hart, warum ich das trotzdem sage und was du stattdessen tun kannst',
          'Der Beleg: Ein Jahr, zwei Drittel weg. Minus 65 Prozent bei Bitcoin im Jahr 2022, im Jahr 2018 sogar minus 73 Prozent. Quelle: The Block, 28.12.2022; Arcane Research, laut CryptoSlate',
          'Mein Fall: Ende 2024 hab ich alle Bitcoin in Panik verkauft. Einen Plan für rote Tage hatte ich keinen. Das Minus auf dem Bildschirm war schneller als jeder Gedanke',
          'Die Frage: Was tust du, wenn dein Geld um die Hälfte fällt? Verkaufen, nachkaufen oder liegen lassen, entscheide es heute, bevor es passiert. Wer erst bei Rot entscheidet, entscheidet mit Angst',
          'Fair bleiben: Dann kauf kleiner, nie größer. Nimm nur so viel, dass dich minus die Hälfte kalt lässt. Krypto schwankt stark, das Geld für die Miete gehört nie hinein',
          'Merkzettel, bevor du kaufst: Bitcoin fiel 2022 um 65 Prozent, rechne damit; deine Antwort für rote Tage steht vor dem Kauf fest; nur so viel, dass minus die Hälfte dich kalt lässt; nie das Geld für die Miete. Speichere dir das, bevor der nächste rote Tag kommt'],
    caption='''Wer bei minus 50 % verkauft, hat zu viel gekauft. So war es bei mir.

Mein Statement: Haut dich ein Minus von 65 % um, kauf keinen Bitcoin. Oder kauf so wenig, dass es dich kalt lässt.

Die Zahl dazu:
– Bitcoin fiel im Jahr 2022 um rund 65 % (Quelle: The Block, 28.12.2022).
– Im Jahr 2018 waren es rund 73 % (Quelle: Arcane Research, laut CryptoSlate).

Mein Fall:
– Ende 2024 hab ich alle Bitcoin in Panik verkauft.
– Einen Plan für rote Tage hatte ich keinen. Das Minus auf dem Bildschirm war schneller als jeder Gedanke.

Die Frage, bevor du kaufst:
– Was tust du, wenn dein Geld um die Hälfte fällt? Verkaufen, nachkaufen oder liegen lassen?
– Entscheide es heute. Wer erst bei Rot entscheidet, entscheidet mit Angst.

Fair bleiben: Lautet deine Antwort „verkaufen“, dann kauf kleiner, nie größer. Nimm nur so viel, dass dich minus die Hälfte kalt lässt.

Dein Merkzettel:
– Bitcoin fiel 2022 um 65 %. Rechne damit.
– Deine Antwort für rote Tage steht vor dem Kauf fest.
– Nur so viel, dass minus die Hälfte dich kalt lässt.
– Nie das Geld für die Miete.

Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Vergangene Kurse sind kein Versprechen für künftige. Für jeden Krypto-Anfänger, der Bitcoin an der Börse kaufen will und Angst vor dem Minus hat.

Hast du schon mal bei Rot verkauft? Schreib Ja oder Nein in die Kommentare.

Speichere dir das, bevor der nächste rote Tag kommt.''')

# ---------- Beitrag 66: Gegenueberstellung (Fall Elena, Markus, Leon, Sabine: falscher AML-Supporter; ESAs) ----------
POSTS['beitrag-66'] = dict(
    date='2026-12-05', fmt='Gegenüberstellung', topic='Falscher „AML-Supporter“: was er schreibt vs. was ich tue (Elena, Markus, Leon, Sabine: 4 von 4 gaben die Seed-Phrase, das Geld war weg; Factsheet der EU-Aufsicht)',
    slides=[
        s_vs('WAS ER SCHREIBT · WAS ICH TUE', '4 von 4 gaben ihm ihre Wörter. %s' % A('Danach war das Geld weg.'),
             'DER „AML-SUPPORTER“', ['„Neue Geldwäscheregeln“', '„Wallet aktualisieren“', '„Jetzt verifizieren“', '„Schick die Seed-Phrase“'],
             'WAS ICH TUE', ['Ich frage die Börse selbst, in ihrer App', 'Updates nur aus dem App-Store', 'Wer drängt, bekommt keine Antwort', 'Meine Wörter bekommt keiner'],
             'Schick das jemandem, der gerade mit Krypto anfängt.',
             src='Fall Elena, Markus, Leon, Sabine (Namen geändert), Sätze nachgestellt. Quelle: EBA, ESMA, EIOPA, Factsheet zu Krypto-Betrug, 12/2025'),
    ],
    alts=['Gegenüberstellung, was er schreibt und was ich tue: 4 von 4 gaben ihm ihre Wörter, danach war das Geld weg. Der falsche AML-Supporter schreibt: neue Geldwäscheregeln; Wallet aktualisieren; jetzt verifizieren; schick die Seed-Phrase. Was ich tue: Ich frage die Börse selbst, in ihrer App; Updates nur aus dem App-Store; wer drängt, bekommt keine Antwort; meine Wörter bekommt keiner. Fall Elena, Markus, Leon, Sabine, Namen geändert, Sätze nachgestellt. Quelle: EBA, ESMA, EIOPA, Factsheet zu Krypto-Betrug, Dezember 2025. Schick das jemandem, der gerade mit Krypto anfängt'],
    caption='''„Wegen neuer Geldwäscheregeln müssen Sie Ihre Wallet verifizieren.“ Klingt nach Behörde. Ist Betrug.

Vier Menschen aus meiner Community haben diese Nachricht bekommen: Elena, Markus, Leon und Sabine (Namen geändert, sie haben der anonymen Veröffentlichung zugestimmt).

So lief es:
– Ein angeblicher „AML-Supporter“ schrieb, wegen neuer Geldwäscheregeln müssten sie ihre Wallet aktualisieren und verifizieren.
– Er verlangte ihre Seed-Phrase, die Wörter ihrer Wallet.
– Alle vier gaben sie heraus. Danach war das Geld weg.

Was er schreibt, was ich tue:
– „Neue Geldwäscheregeln“: Ich frage die Börse selbst, in ihrer App, die ich selbst öffne.
– „Wallet aktualisieren“: Updates kommen bei mir nur aus dem offiziellen App-Store.
– „Jetzt verifizieren“: Wer drängt, bekommt keine Antwort.
– „Schick die Seed-Phrase“: Meine Wörter bekommt keiner. Nie.

Die EU-Finanzaufsichten EBA, ESMA und EIOPA sagen dasselbe: Teile nie Passwörter, private Schlüssel oder Seed-Phrasen (Quelle: Factsheet zu Krypto-Betrug, Dezember 2025). Wer deine Wörter hat, hat dein Geld.

Am Telefon wollte einer auch meine 12 Wörter, zum „Synchronisieren“. Ich gab ihm ausgedachte. Er rastete aus.

Keine Anbieter-Empfehlung. Die Sätze im Bild sind nachgestellt. Für jeden Krypto-Anfänger, der eine Börse oder eine eigene Wallet nutzt und sich vor Betrug schützen will.

Hat dir schon mal jemand geschrieben, du müsstest deine Wallet verifizieren? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, der gerade mit Krypto anfängt.''')

# ---------- Beitrag 67: Nischenmythos (Feste Rendite heisst sicheres Geld; Cloud-Mining 4.000 bis 5.000 $, HashFlare 577 Mio. $ laut US-Justizministerium) ----------
Q_HF = 'Quelle: US-Justizministerium, 14.02.2025 (Schuldbekenntnis der Betreiber von HashFlare)'
POSTS['beitrag-67'] = dict(
    date='2026-12-06', fmt='Nischenmythos entlarven', topic='Mythos: „Feste Rendite heißt sicheres Geld“ (Cloud-Mining mit festen Renditen 4.000 bis 5.000 $; HashFlare über 577 Mio. $, Rechenleistung fehlte zum Großteil, laut US-Justizministerium)',
    slides=[
        s_hook('MYTHOS', '„Feste Rendite heißt %s' % A('sicheres Geld.“'),
               sub='Über 577 Mio. $ flossen in Mining-Verträge, für die zum Großteil die Rechner fehlten. Ich selbst hab 4.000 bis 5.000 $ einer festen Zahl geglaubt.',
               cue='Zuerst mein eigenes Lehrgeld &#8594;', size=''),
        s_proof('MEIN LEHRGELD', 'Fest klang für mich %s' % A('nach sicher.'),
                big='4.000&ndash;5.000 $', big_sub='hab ich in ein Cloud-Mining mit festen Renditen gesteckt.',
                cue='Wie groß diese Masche werden kann &#8594;'),
        s_proof('DER BELEG', 'Verkauft wurde Mining, %s' % A('das es kaum gab.'),
                big='577 Mio. $', big_sub='zahlten Hunderttausende für Cloud-Mining-Verträge. Für den Großteil fehlte die Rechenleistung.',
                src=Q_HF, cue='Warum „fest“ dich blind macht &#8594;'),
        s_point('DIE LOGIK', 'Mining schwankt. %s' % A('Eine feste Zahl schwankt nie.'),
                ['Was Mining bringt, hängt am Kurs, am Strom und an den Rechnern. Alles davon ändert sich.',
                 D('Bleibt die Zahl trotzdem jeden Monat gleich, frag dich, woher sie kommt.')],
                size='m', cue='Die Frage, die ich heute stelle &#8594;'),
        s_point('DIE WAHRHEIT', 'Fest heißt nur: %s' % A('Jemand hat dir eine Zahl versprochen.'),
                ['Ein Versprechen ist kein Beleg. Ich frage heute: Womit wird das Geld verdient, und kann ich es sehen?',
                 D('Bekomme ich keine Antwort, bleibt mein Geld, wo es ist.')],
                size='m', cue='Dein Merkzettel zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Bevor du einer festen Zahl glaubst, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            '„Jeden Monat fest“ ist ein Versprechen, kein Beleg.',
            'Mining hängt an Kurs, Strom und Rechnern. Alles schwankt.',
            'Frag: Womit wird das Geld verdient? Kann ich es sehen?',
            'Keine Antwort? Kein Geld.',
        ], 'Schick das jemandem, dem gerade jemand eine feste Rendite verspricht.'),
    ],
    alts=['Mythos: Feste Rendite heißt sicheres Geld. Über 577 Millionen Dollar flossen in Mining-Verträge, für die zum Großteil die Rechner fehlten. Ich selbst hab 4.000 bis 5.000 Dollar einer festen Zahl geglaubt',
          'Mein Lehrgeld: Fest klang für mich nach sicher. 4.000 bis 5.000 Dollar hab ich in ein Cloud-Mining mit festen Renditen gesteckt',
          'Der Beleg: Verkauft wurde Mining, das es kaum gab. 577 Millionen Dollar zahlten Hunderttausende für Cloud-Mining-Verträge, für den Großteil fehlte die Rechenleistung. Quelle: US-Justizministerium, 14.02.2025, Schuldbekenntnis der Betreiber von HashFlare',
          'Die Logik: Mining schwankt, eine feste Zahl schwankt nie. Was Mining bringt, hängt am Kurs, am Strom und an den Rechnern, alles davon ändert sich. Bleibt die Zahl trotzdem jeden Monat gleich, frag dich, woher sie kommt',
          'Die Wahrheit: Fest heißt nur, jemand hat dir eine Zahl versprochen. Ein Versprechen ist kein Beleg. Ich frage heute: Womit wird das Geld verdient, und kann ich es sehen? Bekomme ich keine Antwort, bleibt mein Geld, wo es ist',
          'Merkzettel, bevor du einer festen Zahl glaubst: Jeden Monat fest ist ein Versprechen, kein Beleg; Mining hängt an Kurs, Strom und Rechnern, alles schwankt; frag, womit wird das Geld verdient, kann ich es sehen; keine Antwort, kein Geld. Schick das jemandem, dem gerade jemand eine feste Rendite verspricht'],
    caption='''„Jeden Monat fest, egal was der Kurs macht.“ Genau dieser Satz hat mich Geld gekostet.

Der Mythos: Eine feste Rendite heißt sicheres Geld.

Mein Lehrgeld:
– 4.000 bis 5.000 $ hab ich in ein Cloud-Mining mit festen Renditen gesteckt.
– Fest klang für mich nach sicher. Geprüft hab ich nie, womit das Geld verdient wird.

Wie groß diese Masche werden kann:
– Die Betreiber von HashFlare haben sich in den USA schuldig bekannt. Von 2015 bis 2019 verkauften sie Cloud-Mining-Verträge für über 577 Mio. $ an Hunderttausende Kunden.
– Für den Großteil des verkauften Minings fehlte laut US-Justizministerium die Rechenleistung (Quelle: US-Justizministerium, 14.02.2025).

Die Logik dahinter:
– Was Mining bringt, hängt am Bitcoin-Kurs, am Strom und an den Rechnern. Alles davon ändert sich.
– Bleibt die Zahl trotzdem jeden Monat gleich, frag dich, woher sie kommt.

Die Wahrheit: Fest heißt nur, dass dir jemand eine Zahl versprochen hat. Ein Versprechen ist kein Beleg.

Dein Merkzettel:
– „Jeden Monat fest“ ist ein Versprechen, kein Beleg.
– Mining hängt an Kurs, Strom und Rechnern. Alles schwankt.
– Frag: Womit wird das Geld verdient? Kann ich es sehen?
– Keine Antwort? Kein Geld.

Keine Anbieter-Empfehlung, keine Kursprognose, keine Coin-Empfehlung. Für jeden Krypto-Anfänger, dem Bitcoin-Mining oder feste Renditen angeboten werden und der sich vor Betrug schützen will.

Wie viel Prozent im Monat wurden dir schon versprochen? Schreib die Zahl in die Kommentare.

Schick das jemandem, dem gerade jemand eine feste Rendite verspricht.''')

# ---------- Beitrag 68: Erfolgsgeschichte (Bestaetigungssuche: damals ein fremdes Ja, heute ueber 250 Kunden) ----------
POSTS['beitrag-68'] = dict(
    date='2026-11-29', fmt='Erfolgsgeschichte', topic='Informationsflut und Bestätigungssuche: damals 5.000 $ für ein fremdes Ja (Influencer-Coin), heute über 250 Kunden; die Frage umgedreht: „Verstehe ich, was ich kaufe?“',
    slides=[
        s_hook('ERFOLGSGESCHICHTE', '5.000 $ für ein fremdes Ja. Heute fragen mich %s' % A('über 250 Kunden.'),
               sub='Damals und heute. Dazwischen lag eine einzige Frage.', cue='Wie mich das Fragen damals Geld gekostet hat &#8594;', size=''),
        s_proof('DAMALS', 'Ich hab lange %s' % A('nach einem Ja gesucht.'),
                big='5.000 $', big_sub='in einen Influencer-Coin. Ein bekanntes Gesicht war mir Bestätigung genug.',
                cue='Warum ein fremdes Ja nie reicht &#8594;'),
        s_point('DAS MUSTER', 'Wer mir ein Ja gab, %s' % A('verlor nie etwas.'),
                ['Das Risiko lag immer bei mir. Die Entscheidung bei anderen.',
                 D('Je mehr Stimmen ich gehört hab, desto lauter wurde es. Ruhiger wurde ich davon nie.')],
                size='m', cue='Die Frage, die alles gedreht hat &#8594;'),
        s_point('DER WENDEPUNKT', 'Ich hab die Frage %s' % A('umgedreht.'),
                ['Statt „Soll ich?“ frage ich heute: Verstehe ich, was ich kaufe?',
                 D('Schritt für Schritt hab ich selbst verstanden, was ich kaufe. Daraus wurde ein einfaches, langfristiges System.')],
                size='m', cue='Wie es heute aussieht &#8594;'),
        s_point('HEUTE', 'Jedes Jahr fünfstellig. %s' % A('Über 250 Kunden.'),
                ['Laut meiner eigenen Rechnung ein fünfstelliger Krypto-Gewinn pro Jahr.',
                 D('Meine Zahl, kein Versprechen für dich.')],
                cue='Was das für dich heißt &#8594;'),
        s_point('FÜR DICH', 'Ich bin kein Genie.',
                ['Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.',
                 D('Die Antwort auf „Soll ich?“ liegt ab heute bei dir.')],
                cue='Dein Merkzettel für den nächsten Kauf &#8594;'),
        s_memo('ZUM SPEICHERN', 'Bevor du andere fragst, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            '„Soll ich?“ fragt nach Mut. „Verstehe ich es?“ fragt nach Wissen.',
            'Ein bekanntes Gesicht ist kein Beleg.',
            'Wer dir ein Ja gibt, trägt dein Risiko nie.',
            'Kannst du es in zwei Sätzen erklären? Erst dann kaufen.',
        ], 'Speichere dir das für deinen nächsten Kauf.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['Erfolgsgeschichte: 5.000 Dollar für ein fremdes Ja. Heute fragen mich über 250 Kunden. Damals und heute, dazwischen lag eine einzige Frage',
          'Damals: Ich hab lange nach einem Ja gesucht. 5.000 Dollar in einen Influencer-Coin, ein bekanntes Gesicht war mir Bestätigung genug',
          'Das Muster: Wer mir ein Ja gab, verlor nie etwas. Das Risiko lag immer bei mir, die Entscheidung bei anderen. Je mehr Stimmen ich gehört hab, desto lauter wurde es, ruhiger wurde ich davon nie',
          'Der Wendepunkt: Ich hab die Frage umgedreht. Statt soll ich frage ich heute: Verstehe ich, was ich kaufe? Schritt für Schritt hab ich selbst verstanden, was ich kaufe, daraus wurde ein einfaches, langfristiges System',
          'Heute: jedes Jahr fünfstellig, über 250 Kunden. Laut meiner eigenen Rechnung ein fünfstelliger Krypto-Gewinn pro Jahr. Meine Zahl, kein Versprechen für dich',
          'Für dich: Ich bin kein Genie. Wenn ich das nach 70.000 Dollar Verlust geschafft habe, schaffst du den sicheren Einstieg auch. Die Antwort auf soll ich liegt ab heute bei dir',
          'Merkzettel, bevor du andere fragst: Soll ich fragt nach Mut, verstehe ich es fragt nach Wissen; ein bekanntes Gesicht ist kein Beleg; wer dir ein Ja gibt, trägt dein Risiko nie; kannst du es in zwei Sätzen erklären, erst dann kaufen. Speichere dir das für deinen nächsten Kauf',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''„Soll ich kaufen?“ Diese Frage hat mich 5.000 $ gekostet. Heute stellen sie mir über 250 Kunden.

Ich weiß, wie es dir geht. Im Feed sagt jeder etwas anderes. Einer ruft „kaufen“, der nächste „Betrug“. Du suchst jemanden, der dir sagt, was richtig ist.

Mir ging es genauso.

Damals:
– Lange hab ich bei anderen nach Bestätigung gesucht.
– 5.000 $ in einen Influencer-Coin. Ein bekanntes Gesicht war mir Bestätigung genug.
– Das Geld war weg.

Das Muster:
– Wer mir ein Ja gab, verlor nie etwas, wenn es schiefging.
– Das Risiko lag immer bei mir. Die Entscheidung bei anderen.
– Je mehr Stimmen ich gehört hab, desto lauter wurde es. Ruhiger wurde ich davon nie.

Der Wendepunkt:
– Ich hab die Frage umgedreht. Statt „Soll ich?“ frage ich: Verstehe ich, was ich kaufe?
– Schritt für Schritt hab ich selbst verstanden, was ich kaufe.
– Daraus wurde ein einfaches, langfristiges System.

Heute mache ich laut meiner eigenen Rechnung jedes Jahr einen fünfstelligen Krypto-Gewinn. Dazu über 250 Kunden. Meine Zahl, kein Versprechen für dich.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Dein Merkzettel:
– „Soll ich?“ fragt nach Mut. „Verstehe ich es?“ fragt nach Wissen.
– Ein bekanntes Gesicht ist kein Beleg.
– Wer dir ein Ja gibt, trägt dein Risiko nie.
– Kannst du es in zwei Sätzen erklären? Erst dann kaufen.

Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin kaufen will, in der Informationsflut nach einem Ja sucht und sich vor Betrug schützen möchte.

Das kostenlose Training findest du im Link in meiner Bio.''')

# ---------- Beitrag 69: Visueller Post (Venn-Diagramm: Kontakt, Forderung, Druck; Seed-Phrase am Telefon) ----------
Q_ESA_VENN = 'Quelle: EBA, ESMA, EIOPA, Factsheet zu Krypto-Betrug, Dezember 2025'
POSTS['beitrag-69'] = dict(
    date='2026-11-30', fmt='Visueller Post', topic='Venn-Diagramm: 3 Kreise bei Krypto-Betrug, Kontakt, Forderung nach den 12 Wörtern, Druck (Factsheet der EU-Aufsicht; Seed-Phrase am Telefon zum „Synchronisieren“)',
    slides=[
        s_venn('VISUELL · ZUM SPEICHERN', '3 Kreise. In der Mitte %s' % A('ist dein Geld weg.'), [
            ('1 Kontakt', ['Er meldet sich', 'zuerst']),
            ('2 Forderung', ['deine 12 Wörter,', 'dein Passwort']),
            ('3 Druck', ['Frist, „jetzt', 'oder nie“']),
        ], 'BETRUG', 'Speichere dir das, bevor die nächste Nachricht kommt.',
            sub='Ein Kreis reicht zum Stoppen. Alle drei: Betrug.',
            note='Mein Anruf lag in Kreis 2: Er wollte meine 12 Wörter zum „Synchronisieren“. Ich gab ihm ausgedachte.',
            src=Q_ESA_VENN),
    ],
    alts=['Venn-Diagramm: 3 Kreise, in der Mitte ist dein Geld weg. Kreis 1 Kontakt: Er meldet sich zuerst. Kreis 2 Forderung: deine 12 Wörter, dein Passwort. Kreis 3 Druck: Frist, jetzt oder nie. In der Mitte steht Betrug. Ein Kreis reicht zum Stoppen, alle drei sind Betrug. Mein Anruf lag in Kreis 2, er wollte meine 12 Wörter zum Synchronisieren, ich gab ihm ausgedachte. Quelle: EBA, ESMA, EIOPA, Factsheet zu Krypto-Betrug, Dezember 2025. Speichere dir das, bevor die nächste Nachricht kommt'],
    caption='''Am Telefon wollte einer meine 12 Wörter. Ich hab ihm ausgedachte gegeben. Er ist ausgerastet.

Krypto-Betrug sieht jedes Mal anders aus. Mal ist es ein „Support“, mal eine Börse, mal ein Freund. Die Kreise darunter bleiben gleich.

Die 3 Kreise:
1. Kontakt. Er meldet sich zuerst. Eine Nachricht, ein Anruf, ein Hallo in der Gruppe. Oft im Namen einer Börse, eines Wallet-Anbieters oder eines Bekannten.
2. Forderung. Er will deine 12 Wörter, deine Seed-Phrase, dein Passwort oder deinen privaten Schlüssel. Wer die hat, hat deine Wallet.
3. Druck. Eine Frist, ein Angebot, das nur heute gilt. „Jetzt oder nie.“

Die EU-Finanzaufsichten EBA, ESMA und EIOPA nennen genau diese Zeichen: unerwartete Nachrichten im Namen vertrauter Stellen, Angebote, die zu sofortigem Handeln drängen, und die Frage nach Seed-Phrase, Passwort oder privatem Schlüssel. Ihr Rat: diese Daten nie teilen (Quelle: Factsheet zu Krypto-Betrug, Dezember 2025).

Mein Anruf lag in Kreis 2. In der Community eines Mining-Anbieters wollte jemand meine Seed-Phrase zum „Synchronisieren“. Ein Kreis reichte, um zu wissen, was los ist.

So lese ich das Bild:
– Ein Kreis: Stopp. Ich prüfe selbst, über die App oder Seite, die ich selbst öffne.
– Zwei Kreise: Ich antworte nie mehr.
– Alle drei: Betrug. Blockieren.

Keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin an einer Börse oder in einer eigenen Wallet hat und sich vor Betrug schützen will.

In welchem Kreis lag die letzte fremde Nachricht an dich? Schreib die Zahl in die Kommentare.

Speichere dir das, bevor die nächste Nachricht kommt.''')


# ---------- Beitrag 70: Frage an die Zielgruppe (Fall Lena: Hilfe in der Krypto-Gruppe, rund 1.000 €; eigene Bestätigungssuche) ----------
POSTS['beitrag-70'] = dict(
    date='2026-12-07', fmt='Frage an die Zielgruppe', topic='Hand aufs Herz: In einer Krypto-Gruppe schon mal öffentlich um Hilfe gebeten? (Fall Lena: falscher „Community Support“, rund 1.000 € aus zwei Wallets; eigene Bestätigungssuche)',
    slides=[
        s_question('FRAGE AN DICH', 'Hand aufs Herz', 'Hast du in einer Krypto-Gruppe schon mal öffentlich %s?' % A('um Hilfe gebeten'),
                   'Ich fange an: Ja. Ich hab lange bei Fremden nach einem Ja gesucht.',
                   'Schick das jemandem, der in Krypto-Gruppen um Hilfe fragt.',
                   pre='Lena bat in einer Krypto-Gruppe um Hilfe. Die Antwort kostete rund 1.000 €.',
                   src='Fall aus meiner Community, Name geändert.'),
    ],
    alts=['Hand aufs Herz: Lena bat in einer Krypto-Gruppe um Hilfe, die Antwort kostete rund 1.000 Euro. Hast du in einer Krypto-Gruppe schon mal öffentlich um Hilfe gebeten? Ich fange an: Ja. Ich hab lange bei Fremden nach einem Ja gesucht. Schick das jemandem, der in Krypto-Gruppen um Hilfe fragt. Fall aus meiner Community, Name geändert'],
    caption='''In einer Krypto-Gruppe ist die schnellste Antwort auf deine Frage oft die teuerste.

Lena (Name geändert) hat es erlebt. Sie hat der anonymen Veröffentlichung zugestimmt.

So lief es:
– Sie bat in einer Krypto-Gruppe um Hilfe.
– Ein „Community Support“ meldete sich bei ihr.
– Sie folgte seinen Anweisungen. Währenddessen wurde ihre Wallet leergeräumt.
– In wenigen Wochen waren rund 1.000 € aus zwei Wallets weg.

Ein Satz des falschen Supports: „Sie werden sicherlich Ihr gesamtes Geld zurückbekommen.“

Lena hat den „Support“ blockiert und sich Hilfe vor Ort gesucht.

Ich fange an: Ich hab früher lange bei anderen nach Bestätigung gesucht. In Gruppen, bei Fremden. Wer öffentlich fragt, zeigt allen, dass er unsicher ist. Betrüger lesen mit.

Meine Regeln heute:
– Wer sich nach meiner Frage privat meldet, bekommt keine Antwort.
– Hilfe hole ich mir über die App oder Seite der Börse, die ich selbst öffne.
– Meine 12 Wörter bekommt keiner, egal wie hilfsbereit er klingt.

Keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin an einer Börse oder in einer eigenen Wallet hat, in Krypto-Gruppen unterwegs ist und sich vor Betrug schützen will.

Hast du in einer Krypto-Gruppe schon mal öffentlich um Hilfe gebeten? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, der in Krypto-Gruppen um Hilfe fragt.''')


# ---------- Beitrag 71: Schritt-fuer-Schritt (Wallet-App: 70.000 $ an eine App, die echt aussah; 26 FakeWallet-Apps laut Kaspersky; 3 Schritte vor dem Download) ----------
Q_FW = 'Quelle: Kaspersky, laut The Hacker News, April 2026'
POSTS['beitrag-71'] = dict(
    date='2026-12-08', fmt='Schritt-für-Schritt-Anleitung', topic='Wallet-App: 70.000 $ weg, weil eine App echt aussah; meine 3 Schritte vor jedem Download (26 gefälschte Wallet-Apps in Apples App Store laut Kaspersky)',
    slides=[
        s_hook('SCHRITT FÜR SCHRITT', '70.000 $ weg, weil eine App echt aussah. Seitdem lade ich eine Wallet-App nur nach %s' % A('3 Schritten.'),
               sub='Mein Vorgehen, grob. Die Tiefe im Training.', cue='Wie viele Kopien im Store standen &#8594;', size=''),
        s_proof('DER BELEG', 'Auch ein offizieller Store ist %s' % A('kein Beweis.'), big='26',
                big_sub='gefälschte Wallet-Apps fand Kaspersky in Apples App Store. Verkleidet als MetaMask, Ledger, Coinbase und andere.',
                ps=[D('Aufgefallen im März 2026, im chinesischen App Store. Ziel: deine 12 Wörter.')],
                src=Q_FW, cue='Wie es bei mir lief &#8594;'),
        s_point('MEIN FALL', 'Ich hab sie geladen, %s' % A('weil sie echt aussah.'),
                ['Logo, Farben, Name. Für mich sah alles aus wie das Original.',
                 D('Sie war gefälscht. 70.000 $ waren weg. Aussehen beweist null.')],
                size='m', cue='Schritt 1 beginnt vor dem Store &#8594;'),
        s_point('SCHRITT 1 VON 3', 'Den Link hole ich mir %s' % A('beim Anbieter selbst.'),
                ['Ich gebe die Adresse des Anbieters selbst ein. Von dort geht es in den Store.',
                 D('Kein Link aus Anzeige, Chat, Gruppe oder Mail. Genau dort warten die Kopien.')],
                size='m', cue='Schritt 2 dauert 30 Sekunden &#8594;'),
        s_point('SCHRITT 2 VON 3', 'Ich prüfe, wer die App %s' % A('gebaut hat.'),
                ['Der Name des Entwicklers im Store muss zum Namen auf der Seite des Anbieters passen.',
                 D('Weicht er ab, lösche ich die App. Egal, wie gut sie aussieht.')],
                size='m', cue='Schritt 3 entlarvt jede Kopie &#8594;'),
        s_point('SCHRITT 3 VON 3', 'Will eine App meine 12 Wörter zur %s, ist sie raus.' % A('„Prüfung“'),
                ['Eine echte Wallet zeigt dir beim Einrichten neue Wörter. Eine „Prüfung“ deiner alten braucht sie nie.',
                 D('Kaspersky rät, die Wörter nur auf der Hardware-Wallet selbst einzugeben, in keiner App.')],
                size='m', src=Q_FW, cue='Dein Merkzettel vor dem nächsten Download &#8594;'),
        s_memo('ZUM SPEICHERN', 'Drei Schritte, %s' % A('bevor du eine Wallet-App lädst.'), 'Dein Merkzettel', [
            'Link nur über die Seite des Anbieters, selbst eingegeben.',
            'Name des Entwicklers im Store gegen die Seite des Anbieters.',
            'Will die App deine 12 Wörter zur „Prüfung“? Löschen.',
            'Aussehen beweist null.',
        ], 'Speichere dir das vor deinem nächsten Download.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['Schritt für Schritt: 70.000 Dollar weg, weil eine App echt aussah. Seitdem lade ich eine Wallet-App nur nach 3 Schritten. Mein Vorgehen, grob, die Tiefe im Training',
          'Der Beleg: 26 gefälschte Wallet-Apps fand Kaspersky in Apples App Store, verkleidet als MetaMask, Ledger, Coinbase und andere. Aufgefallen im März 2026 im chinesischen App Store, Ziel sind deine 12 Wörter. Quelle: Kaspersky, laut The Hacker News, April 2026',
          'Mein Fall: Ich hab die App geladen, weil sie echt aussah. Logo, Farben, Name wie beim Original. Sie war gefälscht, 70.000 Dollar waren weg. Aussehen beweist null',
          'Schritt 1 von 3: Den Link hole ich mir beim Anbieter selbst. Ich gebe die Adresse selbst ein und gehe von dort in den Store. Kein Link aus Anzeige, Chat, Gruppe oder Mail',
          'Schritt 2 von 3: Ich prüfe, wer die App gebaut hat. Der Name des Entwicklers im Store muss zum Namen auf der Seite des Anbieters passen. Weicht er ab, lösche ich die App',
          'Schritt 3 von 3: Will eine App meine 12 Wörter zur Prüfung, ist sie raus. Eine echte Wallet zeigt beim Einrichten neue Wörter. Kaspersky rät, die Wörter nur auf der Hardware-Wallet selbst einzugeben, in keiner App',
          'Merkzettel, drei Schritte, bevor du eine Wallet-App lädst: Link nur über die Seite des Anbieters, selbst eingegeben; Name des Entwicklers im Store gegen die Seite des Anbieters; will die App deine 12 Wörter zur Prüfung, löschen; Aussehen beweist null. Speichere dir das vor deinem nächsten Download',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Logo echt, Farben echt, Name echt. Die App war es nie.

Ich weiß, wie es dir geht. Du willst deine Coins sicher in einer eigenen Wallet haben. Du suchst die App, du findest sie, du lädst sie. Fühlt sich an wie der sichere Schritt.

Mir ging es genauso. Ich hab eine Wallet-App geladen, weil sie echt aussah. Sie war gefälscht. 70.000 $ waren weg.

Die Zahl dazu: Kaspersky fand 26 gefälschte Wallet-Apps in Apples App Store, verkleidet als MetaMask, Ledger, Coinbase und andere. Aufgefallen sind sie im März 2026 im chinesischen App Store. Ziel war jedes Mal die Seed-Phrase, deine 12 Wörter (Quelle: Kaspersky, laut The Hacker News, April 2026).

Das habe ich herausgefunden. Meine 3 Schritte vor jedem Download:
1. Den Link hole ich mir beim Anbieter selbst. Ich gebe die Adresse selbst ein und gehe von dort in den Store. Kein Link aus Anzeige, Chat, Gruppe oder Mail.
2. Ich prüfe, wer die App gebaut hat. Der Name des Entwicklers im Store muss zur Seite des Anbieters passen. Weicht er ab, lösche ich die App.
3. Will eine App meine 12 Wörter zur „Prüfung“, ist sie raus. Kaspersky rät, die Wörter nur auf der Hardware-Wallet selbst einzugeben, in keiner App (Quelle: Kaspersky).

Dein Merkzettel:
– Link nur über die Seite des Anbieters, selbst eingegeben.
– Name des Entwicklers im Store gegen die Seite des Anbieters.
– Will die App deine 12 Wörter zur „Prüfung“? Löschen.
– Aussehen beweist null.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Keine Anbieter-Empfehlung, keine Coin-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der Bitcoin von der Börse in eine eigene Wallet holen will und sich vor Betrug schützen möchte.

Das kostenlose Training findest du im Link in meiner Bio.

''' + TAGS)

# ---------- Beitrag 72: FAQ (Kann ich mit Bitcoin im Alltag bezahlen? BTC Map 21.823 Orte Ende 2025; 2 Wege; Venezuela) ----------
Q_BTCMAP = 'Quelle: BTC Map, Jahresrückblick 2025'
POSTS['beitrag-72'] = dict(
    date='2026-12-09', fmt='FAQ beantworten', topic='FAQ: „Kann ich mit Bitcoin im Alltag bezahlen?“ 21.823 Orte nehmen ihn an, 2 Wege und nur bei einem bekommt der Laden Bitcoin (BTC Map Jahresrückblick 2025, Krypto-Karte, Alltag in Venezuela)',
    slides=[
        s_hook('FAQ', '„Kann ich mit Bitcoin bezahlen?“ 21.823 Orte nehmen ihn an. Die Antwort hängt an %s' % A('2 Wegen.'),
               sub='Ich lebe in Venezuela. Hier ist Krypto Alltag.', cue='Woher die 21.823 kommen &#8594;', size=''),
        s_proof('DER BELEG', 'Eine Karte zählt die Orte, die %s' % A('Bitcoin annehmen.'), big='21.823',
                big_sub='Orte weltweit nahmen Ende 2025 Bitcoin an, laut BTC Map. Ein Jahr davor waren es 13.672.',
                ps=[D('Eine kostenlose Karte, gepflegt von Nutzern. Vor Ort zählt, was an der Kasse steht.')],
                src=Q_BTCMAP, cue='Weg 1 kennt kaum ein Anfänger &#8594;'),
        s_point('WEG 1 VON 2', 'Bitcoin aus der Wallet, %s' % A('beim Laden auf der Karte.'),
                ['QR-Code an der Kasse scannen, aus der eigenen Wallet zahlen. Der Laden bekommt Bitcoin.',
                 D('Dafür fällt eine Netzwerkgebühr an. Und es geht nur dort, wo der Laden mitmacht.')],
                size='m', cue='Weg 2 geht überall mit Kartenzahlung &#8594;'),
        s_point('WEG 2 VON 2', 'Die %s' % A('Krypto-Karte.'),
                ['Hinhalten wie jede Bankkarte. Überall, wo Kartenzahlung geht.',
                 D('Der Laden bekommt Euro. Dein Guthaben wird im Bezahlmoment getauscht, gegen eine Gebühr je nach Anbieter.')],
                size='m', src=Q_CARD, cue='Die Frage, die vor beiden Wegen steht &#8594;'),
        s_point('DIE ANTWORT', 'Ja. Davor steht %s' % A('eine andere Frage.'),
                ['Wo liegen meine Coins, und wer hält den Schlüssel?',
                 D('Ich hab lange gekauft, ohne zu verstehen, was. Das hat mich viel Geld gekostet. Bezahlen ist der letzte Schritt, nie der erste.')],
                size='m', cue='Dein Merkzettel für den ersten Einkauf &#8594;'),
        s_memo('ZUM SPEICHERN', 'Bitcoin im Alltag, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Orte, die Bitcoin annehmen, zeigt BTC Map.',
            'Aus der Wallet zahlen kostet eine Netzwerkgebühr.',
            'Mit der Krypto-Karte bekommt der Laden Euro.',
            'Zuerst wissen, wer den Schlüssel hält. Dann zahlen.',
        ], 'Speichere dir das für deinen ersten Einkauf mit Bitcoin.'),
        s_point('KOSTENLOSES TRAINING', 'Das kostenlose Training findest du %s' % A('im Link in meiner Bio.'), meta=True, size='m'),
    ],
    alts=['FAQ: Kann ich mit Bitcoin bezahlen? 21.823 Orte nehmen ihn an, die Antwort hängt an 2 Wegen. Ich lebe in Venezuela, hier ist Krypto Alltag',
          'Der Beleg: 21.823 Orte weltweit nahmen Ende 2025 Bitcoin an, laut BTC Map, ein Jahr davor waren es 13.672. Eine kostenlose Karte, gepflegt von Nutzern. Quelle: BTC Map, Jahresrückblick 2025',
          'Weg 1 von 2: Bitcoin aus der Wallet, beim Laden auf der Karte. QR-Code an der Kasse scannen, aus der eigenen Wallet zahlen, der Laden bekommt Bitcoin. Dafür fällt eine Netzwerkgebühr an',
          'Weg 2 von 2: Die Krypto-Karte. Hinhalten wie jede Bankkarte, überall, wo Kartenzahlung geht. Der Laden bekommt Euro, dein Guthaben wird im Bezahlmoment getauscht, gegen eine Gebühr je nach Anbieter. Quelle: BTC-ECHO zur OKX Card, 2026',
          'Die Antwort: Ja. Davor steht eine andere Frage: Wo liegen meine Coins, und wer hält den Schlüssel? Ich hab lange gekauft, ohne zu verstehen, was. Bezahlen ist der letzte Schritt, nie der erste',
          'Merkzettel, Bitcoin im Alltag in 4 Zeilen: Orte, die Bitcoin annehmen, zeigt BTC Map; aus der Wallet zahlen kostet eine Netzwerkgebühr; mit der Krypto-Karte bekommt der Laden Euro; zuerst wissen, wer den Schlüssel hält, dann zahlen. Speichere dir das für deinen ersten Einkauf mit Bitcoin',
          'Das kostenlose Training findest du im Link in meiner Bio'],
    caption='''Mit Bitcoin bezahlen geht. Ob der Laden dabei Bitcoin bekommt, entscheidet dein Weg.

„Kann ich mit Bitcoin im Alltag bezahlen?“ Diese Frage stellen mir Krypto-Anfänger immer wieder. Dahinter steckt oft die Sorge: Ich kaufe etwas, das ich nie benutzen kann.

Ich lebe in Venezuela. Hier ist Krypto Alltag.

Die Zahl dazu: Ende 2025 nahmen weltweit 21.823 Orte Bitcoin an, ein Jahr davor waren es 13.672 (Quelle: BTC Map, Jahresrückblick 2025). BTC Map ist eine kostenlose Karte, die Nutzer pflegen. Vor Ort zählt, was an der Kasse steht.

Die 2 Wege:
1. Bitcoin aus der Wallet. Nur bei Läden, die Bitcoin annehmen. QR-Code an der Kasse scannen, aus der eigenen Wallet zahlen. Der Laden bekommt Bitcoin. Dafür fällt eine Netzwerkgebühr an.
2. Die Krypto-Karte. Hinhalten wie jede Bankkarte, überall, wo Kartenzahlung geht. Der Laden bekommt Euro, dein Guthaben wird im Bezahlmoment getauscht, gegen eine Gebühr je nach Anbieter (Quelle: BTC-ECHO zur OKX Card, 2026).

Die Antwort lautet also Ja. Davor steht eine andere Frage: Wo liegen meine Coins, und wer hält den Schlüssel? Ich hab lange gekauft, ohne zu verstehen, was. Das hat mich viel Geld gekostet. Bezahlen ist der letzte Schritt, nie der erste.

Dein Merkzettel:
– Orte, die Bitcoin annehmen, zeigt BTC Map.
– Aus der Wallet zahlen kostet eine Netzwerkgebühr.
– Mit der Krypto-Karte bekommt der Laden Euro.
– Zuerst wissen, wer den Schlüssel hält. Dann zahlen.

Keine Anbieter-Empfehlung, keine Kursprognose, keine Coin-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin an der Börse kaufen will und wissen möchte, was er damit im Alltag anfangen kann.

Das kostenlose Training findest du im Link in meiner Bio.

''' + TAGS)

# ---------- Beitrag 73: Aufzählung (Gebühr vor der Auszahlung: 4 Namen, eigene Netzwerkgebühr, Verbraucherzentrale) ----------
Q_VZ_TRADING = 'Quelle: Verbraucherzentrale, „So erkennen Sie unseriöse Online-Tradingplattformen“'
POSTS['beitrag-73'] = dict(
    date='2026-12-10', fmt='Aufzählung', topic='Gebühr vor der Auszahlung: 4 Namen, eine Falle (eigene „Netzwerkgebühr“, ausgezahlt 0 $; Gewinnsteuer, Liquiditätsnachweis, Versicherung laut Verbraucherzentrale; ein Satz als Test)',
    slides=[
        s_hook('AUFZÄHLUNG', 'Ich hab für meine eigene Auszahlung bezahlt. Ausgezahlt: 0 $. %s' % A('Diese 4 Namen trägt die Falle.'),
               sub='Ein Name hat mich Geld gekostet. Die anderen 3 laufen genauso.', cue='Wie es bei mir lief &#8594;', size=''),
        s_proof('DER BELEG', 'Erst die Gebühr. Dann %s' % A('Stille.'), big='0 $',
                big_sub='kamen bei mir an, nach der „Netzwerkgebühr“.',
                ps=['Ein Fremder auf Instagram. Vor der Auszahlung verlangte er eine Gebühr. Ich hab gezahlt. Die Auszahlung kam nie.'],
                cue='Name 1 klingt nach Technik &#8594;'),
        s_point('NAME 1 VON 4', 'Die %s' % A('„Netzwerkgebühr“.'),
                ['Diesen Namen kenne ich aus eigener Tasche. Er klingt nach Blockchain, nach Technik, nach normal.',
                 D('Der Satz dazu: „Vor der Auszahlung fällt eine Netzwerkgebühr an.“ (nachgestellt)')],
                size='m', cue='Name 2 klingt nach Finanzamt &#8594;'),
        s_point('NAME 2 VON 4', 'Die %s' % A('„Gewinnsteuer“.'),
                ['Auf dem Bildschirm steht ein Gewinn. Bevor er fließt, sollst du die Steuer darauf zahlen. Vorab, an die Plattform.',
                 D('Der Satz dazu: „Erst die Steuer, dann die Auszahlung.“ (nachgestellt)')],
                size='m', src=Q_VZ_TRADING, cue='Name 3 will einen Beweis von dir &#8594;'),
        s_point('NAME 3 VON 4', 'Der %s' % A('„Liquiditätsnachweis“.'),
                ['Du sollst zeigen, dass du selbst Geld hast. Mit einer neuen Einzahlung.',
                 D('Der Satz dazu: „Zur Freigabe weisen Sie Ihre Liquidität nach.“ (nachgestellt)')],
                size='m', src=Q_VZ_TRADING, cue='Name 4 klingt nach Schutz &#8594;'),
        s_point('NAME 4 VON 4', 'Die %s' % A('„Versicherung“.'),
                ['Dein Gewinn sei in Gefahr. Gegen eine Prämie wird er angeblich abgesichert.',
                 D('Der Satz dazu: „Ohne Versicherung kein Schutz für Ihr Guthaben.“ (nachgestellt)')],
                size='m', src=Q_VZ_TRADING, cue='Der eine Satz, der alle 4 entlarvt &#8594;'),
        s_point('DER TEST', 'Ein Satz entlarvt %s' % A('alle 4.'),
                ['„Zieht die Gebühr bitte von meinem Guthaben ab.“',
                 D('Liegt das Geld wirklich da, lässt sich die Gebühr davon abziehen. Will die Plattform trotzdem frisches Geld, ist dein Guthaben nur eine Zahl auf dem Bildschirm.')],
                size='m', cue='Alle 4 Namen zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Vor der Auszahlung %s' % A('kein neues Geld.'), 'Dein Merkzettel', [
            '„Netzwerkgebühr“ vorab: Stopp.',
            '„Gewinnsteuer“ an die Plattform: Stopp.',
            '„Liquiditätsnachweis“ per Einzahlung: Stopp.',
            '„Versicherung“ für dein Guthaben: Stopp.',
            'Dein Satz: „Zieht es vom Guthaben ab.“',
        ], 'Speichere dir das, bevor jemand für deine Auszahlung Geld will.'),
    ],
    alts=['Aufzählung: Ich hab für meine eigene Auszahlung bezahlt, ausgezahlt wurden 0 Dollar. Diese 4 Namen trägt die Falle. Ein Name hat mich Geld gekostet, die anderen 3 laufen genauso',
          'Der Beleg: Erst die Gebühr, dann Stille. 0 Dollar kamen bei mir an, nach der Netzwerkgebühr. Ein Fremder auf Instagram verlangte vor der Auszahlung eine Gebühr, ich hab gezahlt, die Auszahlung kam nie',
          'Name 1 von 4: Die Netzwerkgebühr. Diesen Namen kenne ich aus eigener Tasche, er klingt nach Blockchain, nach Technik, nach normal. Nachgestellter Satz: Vor der Auszahlung fällt eine Netzwerkgebühr an',
          'Name 2 von 4: Die Gewinnsteuer. Auf dem Bildschirm steht ein Gewinn, bevor er fließt, sollst du die Steuer darauf vorab an die Plattform zahlen. Nachgestellter Satz: Erst die Steuer, dann die Auszahlung. Quelle: Verbraucherzentrale',
          'Name 3 von 4: Der Liquiditätsnachweis. Du sollst mit einer neuen Einzahlung zeigen, dass du selbst Geld hast. Nachgestellter Satz: Zur Freigabe weisen Sie Ihre Liquidität nach. Quelle: Verbraucherzentrale',
          'Name 4 von 4: Die Versicherung. Dein Gewinn sei in Gefahr, gegen eine Prämie wird er angeblich abgesichert. Nachgestellter Satz: Ohne Versicherung kein Schutz für Ihr Guthaben. Quelle: Verbraucherzentrale',
          'Der Test: Ein Satz entlarvt alle 4. Zieht die Gebühr bitte von meinem Guthaben ab. Liegt das Geld wirklich da, lässt sich die Gebühr davon abziehen. Will die Plattform trotzdem frisches Geld, ist dein Guthaben nur eine Zahl auf dem Bildschirm',
          'Merkzettel, vor der Auszahlung kein neues Geld: Netzwerkgebühr vorab, Stopp; Gewinnsteuer an die Plattform, Stopp; Liquiditätsnachweis per Einzahlung, Stopp; Versicherung für dein Guthaben, Stopp; dein Satz: Zieht es vom Guthaben ab. Speichere dir das, bevor jemand für deine Auszahlung Geld will'],
    caption='''Dein Guthaben steht auf dem Bildschirm. Nur rauskommen soll es erst gegen eine Zahlung.

Ich weiß, wie es dir geht. Die Zahl ist da, der Gewinn sieht echt aus. Eine kleine Gebühr wirkt da wie der letzte Schritt.

Mir ging es genauso. Ein Fremder auf Instagram wollte vor meiner Auszahlung eine „Netzwerkgebühr“. Ich hab gezahlt. Die Auszahlung kam nie. Ausgezahlt: 0 $.

Das habe ich herausgefunden: Dieselbe Falle trägt viele Namen. Die Verbraucherzentrale beschreibt bei unseriösen Trading-Plattformen genau diese Forderungen vor der Auszahlung: Gewinnsteuern, sonstige Gebühren, einen Nachweis der eigenen Liquidität, eine angeblich nötige Versicherung. Eine Auszahlung erfolgt laut Verbraucherzentrale praktisch nie (Quelle: Verbraucherzentrale, „So erkennen Sie unseriöse Online-Tradingplattformen“).

Die 4 Namen:
1. Die „Netzwerkgebühr“. Klingt nach Blockchain und Technik. Hat mich Geld gekostet.
2. Die „Gewinnsteuer“. Vorab an die Plattform, sonst keine Auszahlung.
3. Der „Liquiditätsnachweis“. Du sollst mit einer neuen Einzahlung zeigen, dass du Geld hast.
4. Die „Versicherung“. Dein Gewinn sei in Gefahr, eine Prämie soll ihn absichern.

Der Test: „Zieht die Gebühr bitte von meinem Guthaben ab.“ Liegt das Geld wirklich da, lässt sich die Gebühr davon abziehen. Will die Plattform trotzdem frisches Geld, ist dein Guthaben nur eine Zahl auf dem Bildschirm.

Dein Merkzettel:
– „Netzwerkgebühr“ vorab: Stopp.
– „Gewinnsteuer“ an die Plattform: Stopp.
– „Liquiditätsnachweis“ per Einzahlung: Stopp.
– „Versicherung“ für dein Guthaben: Stopp.
– Dein Satz: „Zieht es vom Guthaben ab.“

Die Sätze im Bild sind nachgestellt. Keine Anbieter-Empfehlung, keine Coin-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der auf einer Börse oder Plattform Geld liegen hat und sich vor Betrug schützen will.

Hat eine Plattform vor der Auszahlung schon mal Geld von dir verlangt? Schreib Ja oder Nein in die Kommentare.

Speichere dir das, bevor jemand für deine Auszahlung Geld will.

''' + TAGS)


# ---------- Beitrag 74: Statement-Karussell (Hype-Coin mit Absicht verpassen; Memecoin-Verlust, Solidus Labs) ----------
Q_PUMP = 'Quelle: Solidus Labs, Mai 2025, laut BeInCrypto'
POSTS['beitrag-74'] = dict(
    date='2026-12-11', fmt='Statement-Karussell', topic='Den nächsten Hype-Coin verpasse ich mit Absicht (über 7 Mio. neue Memecoins, unter 100.000 mit über 1.000 $ im Handel laut Solidus Labs; eigener Memecoin-Verlust; Gier)',
    slides=[
        s_hook('STATEMENT', 'Über 98 von 100 neuen Memecoins enden fast wertlos. Den nächsten Hype verpasse ich %s' % A('mit Absicht.'),
               sub='Viele haben Angst, etwas zu verpassen. Ich hab Angst vor dem Gegenteil.',
               cue='Die Zahl hinter den 98 &#8594;', size=''),
        s_proof('DER BELEG', '7 Millionen Coins, %s' % A('fast alle wertlos.'),
                big='7 Mio.', big_sub='neue Memecoins auf Pump.fun, Januar 2024 bis März 2025. Bei weniger als 100.000 lagen später über 1.000 $ im Handel.',
                src=Q_PUMP + '. Pump.fun weist die Einordnung zurück.', cue='Auch ich hab so einen gekauft &#8594;'),
        s_point('MEIN FALL', 'Ich hab mit einem Memecoin %s' % A('Geld verloren.'),
                ['Gekauft hab ich ihn, weil er stieg.',
                 D('Was ich da kaufe, hätte ich damals keinem erklären können.')],
                size='m', cue='Warum Verpassen die billigere Seite ist &#8594;'),
        s_point('DIE RECHNUNG', 'Verpassen kostet %s' % A('0 €.'),
                ['Steigt ein Coin ohne mich, hab ich keinen Cent verloren.',
                 D('Erwische ich einen der vielen, die fast wertlos enden, ist mein Geld meist weg.')],
                size='m', cue='Dein Test, bevor dich ein Hype packt &#8594;'),
        s_point('DER TEST', 'Kannst du in einem Satz sagen, %s' % A('was der Coin kann?'),
                ['Kein Satz, kein Kauf.',
                 D('„Alle reden drüber“ und „er steigt gerade“ zählen nie als Satz.')],
                size='m', cue='Fair bleiben: wann Verpassen weh tut &#8594;'),
        s_point('FAIR BLEIBEN', 'Manchmal steigt einer %s' % A('wirklich.'),
                ['Dann schaue ich zu. Das ist der Preis meiner Regel.',
                 D('Ich zahle ihn lieber als den Preis eines wertlosen Coins.')],
                size='m', cue='Dein Merkzettel für den nächsten Hype &#8594;'),
        s_memo('ZUM SPEICHERN', 'Bevor dich ein Hype packt, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Über 7 Mio. neue Memecoins, unter 100.000 mit über 1.000 $ im Handel.',
            'Verpassen kostet 0 €.',
            'Kein Satz, was der Coin kann? Kein Kauf.',
            '„Alle reden drüber“ ist kein Grund.',
        ], 'Schick das jemandem, der gerade einem Hype-Coin hinterherläuft.'),
    ],
    alts=['Statement: Über 98 von 100 neuen Memecoins enden fast wertlos. Den nächsten Hype verpasse ich mit Absicht. Viele haben Angst, etwas zu verpassen, ich hab Angst vor dem Gegenteil',
          'Der Beleg: 7 Millionen Coins, fast alle wertlos. 7 Millionen neue Memecoins auf Pump.fun, Januar 2024 bis März 2025, bei weniger als 100.000 lagen später über 1.000 Dollar im Handel. Quelle: Solidus Labs, Mai 2025, laut BeInCrypto. Pump.fun weist die Einordnung zurück',
          'Mein Fall: Ich hab mit einem Memecoin Geld verloren. Gekauft hab ich ihn, weil er stieg. Was ich da kaufe, hätte ich damals keinem erklären können',
          'Die Rechnung: Verpassen kostet 0 Euro. Steigt ein Coin ohne mich, hab ich keinen Cent verloren. Erwische ich einen der vielen, die fast wertlos enden, ist mein Geld meist weg',
          'Der Test: Kannst du in einem Satz sagen, was der Coin kann? Kein Satz, kein Kauf. Alle reden drüber und er steigt gerade zählen nie als Satz',
          'Fair bleiben: Manchmal steigt einer wirklich. Dann schaue ich zu, das ist der Preis meiner Regel. Ich zahle ihn lieber als den Preis eines wertlosen Coins',
          'Merkzettel, bevor dich ein Hype packt: über 7 Millionen neue Memecoins, unter 100.000 mit über 1.000 Dollar im Handel; Verpassen kostet 0 Euro; kein Satz, was der Coin kann, kein Kauf; alle reden drüber ist kein Grund. Schick das jemandem, der gerade einem Hype-Coin hinterherläuft'],
    caption='''Alle jagen den Coin, der sich verhundertfachen soll. Ich lasse ihn mit Absicht vorbeiziehen.

Mein Statement: Den nächsten Hype-Coin verpasse ich gern.

Die Zahl dazu:
– Auf der Plattform Pump.fun entstanden von Januar 2024 bis März 2025 über 7 Millionen neue Memecoins.
– Bei weniger als 100.000 davon lagen später mehr als 1.000 $ im Handel. Das sind weniger als 2 von 100 (Quelle: Solidus Labs, Mai 2025, laut BeInCrypto).
– Pump.fun weist die Einordnung der Studie zurück.

Mein Fall:
– Ich hab mit einem Memecoin Geld verloren.
– Gekauft hab ich ihn, weil er stieg. Was ich da kaufe, hätte ich damals keinem erklären können.

Die Rechnung:
– Steigt ein Coin ohne mich, verliere ich 0 €.
– Erwische ich einen der vielen, die fast wertlos enden, ist mein Geld meist weg.

Der Test: Kannst du in einem Satz sagen, was der Coin kann? Kein Satz, kein Kauf. „Alle reden drüber“ und „er steigt gerade“ zählen nie als Satz.

Fair bleiben: Manchmal steigt einer wirklich. Dann schaue ich zu. Das ist der Preis meiner Regel. Ich zahle ihn lieber als den Preis eines wertlosen Coins.

Dein Merkzettel:
– Über 7 Mio. neue Memecoins, unter 100.000 mit über 1.000 $ im Handel.
– Verpassen kostet 0 €.
– Kein Satz, was der Coin kann? Kein Kauf.
– „Alle reden drüber“ ist kein Grund.

Keine Kursprognose, keine Coin-Empfehlung, keine Anbieter-Empfehlung. Für jeden Krypto-Anfänger, der Bitcoin oder andere Coins an einer Börse kaufen will und sich vor Hype und Betrug schützen möchte.

Hast du schon mal einen Coin gekauft, weil alle drüber sprachen? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, der gerade einem Hype-Coin hinterherläuft.

''' + TAGS)


# ---------- Beitrag 75: Gegenueberstellung (Fall Peter: 83.000 € angezeigt, 5 € ausgezahlt; was er sah vs. was es heisst) ----------
POSTS['beitrag-75'] = dict(
    date='2026-12-12', fmt='Gegenüberstellung', topic='Fall Peter: 83.000 € auf dem Bildschirm, 5 € ausgezahlt; was er sah vs. was es heißt („Laura“, Anrufe mehrmals täglich, 5.000 € „privat“ dazugelegt; rund 62.000 € laut Anzeige)',
    slides=[
        s_vs('WAS ER SAH · WAS ES HEISST', '83.000 € auf dem Bildschirm. %s' % A('5 € ausgezahlt.'),
             'WAS PETER SAH', ['„Laura“, Abteilungsleiterin, zehn Jahre Erfahrung', 'Anrufe mehrmals am Tag', '„Ich lege 5.000 € privat dazu.“', '83.000 € im Handelskonto'],
             'WAS ES HEISST', ['Ein Titel am Telefon beweist null', 'Wer so oft anruft, will die nächste Einzahlung', 'Geschenktes Geld ist der Köder für deins', 'Zählen tut nur, was ausgezahlt wird'],
             'Schick das jemandem, dem gerade jemand am Telefon beim Traden hilft.',
             src='Fall Peter (Name geändert), Schaden laut seiner Anzeige rund 62.000 €. Satz im Bild nachgestellt.'),
    ],
    alts=['Gegenüberstellung, was er sah und was es heißt: 83.000 Euro auf dem Bildschirm, 5 Euro ausgezahlt. Was Peter sah: Laura, Abteilungsleiterin, zehn Jahre Erfahrung; Anrufe mehrmals am Tag; ich lege 5.000 Euro privat dazu; 83.000 Euro im Handelskonto. Was es heißt: Ein Titel am Telefon beweist null; wer so oft anruft, will die nächste Einzahlung; geschenktes Geld ist der Köder für deins; zählen tut nur, was ausgezahlt wird. Fall Peter, Name geändert, Schaden laut seiner Anzeige rund 62.000 Euro, Satz im Bild nachgestellt. Schick das jemandem, dem gerade jemand am Telefon beim Traden hilft'],
    caption='''Eine „Abteilungsleiterin“ rief ihn mehrmals am Tag an. Am Ende fehlten rund 62.000 €.

Peter (Name geändert) aus meiner Community hat der anonymen Veröffentlichung zugestimmt.

So lief es:
– Er kam über eine Werbung auf Instagram. Versprochen: gute Gewinne, ein Nebeneinkommen.
– Für gut 250 € wurde sein Handelskonto „aktiviert“.
– „Laura“, angeblich zehn Jahre Erfahrung und Abteilungsleiterin, telefonierte mehrmals täglich mit ihm und handelte für ihn.
– Für ein Sechs-Monats-Angebot über 10.000 € wollte sie 5.000 € privat dazulegen. Er holte 5.000 € als Bargeld von der Kreditkarte.
– Sein Handelskonto zeigte 83.000 €. Ausgezahlt wurden 5 €.
– Schaden laut seiner Anzeige: rund 62.000 €, einschließlich Forderungen aus zurückgebuchten Zahlungen.

Was er sah, was es heißt:
– „Abteilungsleiterin, zehn Jahre Erfahrung“: Ein Titel am Telefon beweist null.
– Anrufe mehrmals am Tag: Wer so oft anruft, will die nächste Einzahlung.
– „Ich lege 5.000 € privat dazu“: Geschenktes Geld ist der Köder für deins.
– 83.000 € im Konto: Zählen tut nur, was ausgezahlt wird.

Ich kenne die Zahl auf dem Bildschirm. Bei mir wollte ein Fremder von Instagram vor der Auszahlung eine „Netzwerkgebühr“. Ich hab gezahlt. Die Auszahlung kam nie.

Der Satz im Bild ist nachgestellt. Keine Anbieter-Empfehlung, keine Coin-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der über eine Werbung auf eine Trading-Plattform gestoßen ist und sich vor Betrug schützen will.

Hat dich nach einer Werbung schon mal jemand angerufen und Hilfe beim Traden angeboten? Schreib Ja oder Nein in die Kommentare.

Schick das jemandem, dem gerade jemand am Telefon beim Traden hilft.

''' + TAGS)



# ---------- Beitrag 76: Nischenmythos (Für den Einstieg brauchst du viel Geld; 70.000 $, Verbraucherzentrale höchstens 5 %) ----------
Q_VZ5 = 'Quelle: Verbraucherzentrale, „Bitcoin: Vom alternativen Zahlungsmittel zum Spekulationsobjekt“, Stand 26.01.2026'
POSTS['beitrag-76'] = dict(
    date='2026-12-13', fmt='Nischenmythos entlarven', topic='Mythos: „Für den Einstieg brauchst du viel Geld“ (70.000 $ an eine gefälschte Wallet-App, die Summe schützte null; höchstens 5 % des Vermögens laut Verbraucherzentrale; 3 Fragen vor dem ersten Kauf)',
    slides=[
        s_hook('MYTHOS', '„Für den Einstieg brauchst du %s' % A('viel Geld.“'),
               sub='Ich hab 70.000 $ verloren. Die Summe hat mich null geschützt. Sie hat den Fehlgriff nur teurer gemacht.',
               cue='Zuerst meine 70.000 $ &#8594;', size=''),
        s_proof('MEIN LEHRGELD', 'Viel Geld, %s' % A('null Schutz.'),
                big='70.000 $', big_sub='weg durch eine gefälschte Wallet-App. Geladen hab ich sie, weil sie echt aussah.',
                cue='Was die Verbraucherzentrale zur Summe sagt &#8594;'),
        s_proof('DER BELEG', 'Die Verbraucherzentrale nennt %s' % A('eine Obergrenze.'),
                big='5 %', big_sub='deines Vermögens, höchstens. Und nur Geld, auf das du notfalls verzichten kannst.',
                src=Q_VZ5, cue='Was die Summe wirklich entscheidet &#8594;'),
        s_point('DIE WAHRHEIT', 'Die Summe entscheidet nur, %s' % A('wie teuer ein Fehlgriff wird.'),
                ['Mit viel Geld war mein Fehlgriff fünfstellig.',
                 D('Ein kleiner Betrag macht einen Fehlgriff klein. Sicherer macht ihn nur eins.')],
                size='m', cue='Was dich vor dem Fehlgriff schützt &#8594;'),
        s_point('WAS SCHÜTZT', 'Verstehen, was du kaufst. %s' % A('Vor dem ersten Euro.'),
                ['Mein Wendepunkt kam ohne neues Geld. Ich hab Schritt für Schritt verstanden, was ich kaufe.',
                 D('Daraus wurde ein einfaches, langfristiges System.')],
                size='m', cue='Deine 3 Fragen vor dem ersten Kauf &#8594;'),
        s_point('DEIN TEST', 'Drei Fragen %s' % A('vor dem ersten Kauf.'),
                ['1. Kann ich in einem Satz sagen, was ich kaufe?',
                 '2. Darf das Geld lange liegen, auch bei minus der Hälfte?',
                 D('3. Sind es höchstens 5 % meines Vermögens?')],
                size='m', cue='Dein Merkzettel zum Speichern &#8594;'),
        s_memo('ZUM SPEICHERN', 'Bevor du anfängst, %s' % A('in 4 Zeilen.'), 'Dein Merkzettel', [
            'Viel Geld schützt null. Es macht Fehlgriffe teurer.',
            'Höchstens 5 % deines Vermögens, laut Verbraucherzentrale.',
            'Nur Geld, auf das du notfalls verzichten kannst.',
            'Erst verstehen, dann kaufen.',
        ], 'Speichere dir das für deinen ersten Kauf.'),
    ],
    alts=['Mythos: Für den Einstieg brauchst du viel Geld. Ich hab 70.000 Dollar verloren, die Summe hat mich null geschützt, sie hat den Fehlgriff nur teurer gemacht',
          'Mein Lehrgeld: Viel Geld, null Schutz. 70.000 Dollar weg durch eine gefälschte Wallet-App, geladen hab ich sie, weil sie echt aussah',
          'Der Beleg: Die Verbraucherzentrale nennt eine Obergrenze. Höchstens 5 Prozent deines Vermögens, und nur Geld, auf das du notfalls verzichten kannst. Quelle: Verbraucherzentrale, Bitcoin: Vom alternativen Zahlungsmittel zum Spekulationsobjekt, Stand 26.01.2026',
          'Die Wahrheit: Die Summe entscheidet nur, wie teuer ein Fehlgriff wird. Mit viel Geld war mein Fehlgriff fünfstellig. Ein kleiner Betrag macht einen Fehlgriff klein, sicherer macht ihn nur eins',
          'Was schützt: Verstehen, was du kaufst, vor dem ersten Euro. Mein Wendepunkt kam ohne neues Geld, ich hab Schritt für Schritt verstanden, was ich kaufe. Daraus wurde ein einfaches, langfristiges System',
          'Dein Test, drei Fragen vor dem ersten Kauf: Kann ich in einem Satz sagen, was ich kaufe? Darf das Geld lange liegen, auch bei minus der Hälfte? Sind es höchstens 5 Prozent meines Vermögens?',
          'Merkzettel, bevor du anfängst: Viel Geld schützt null, es macht Fehlgriffe teurer; höchstens 5 Prozent deines Vermögens, laut Verbraucherzentrale; nur Geld, auf das du notfalls verzichten kannst; erst verstehen, dann kaufen. Speichere dir das für deinen ersten Kauf'],
    caption='''Ich dachte, mit mehr Geld wird der Einstieg sicherer. Dann waren 70.000 $ weg.

Der Mythos: Für den Einstieg in Krypto brauchst du viel Geld.

Ich weiß, wie es dir geht. Du willst warten, bis genug auf dem Konto liegt. Damit es sich lohnt. Damit es nach etwas aussieht.

Mein Lehrgeld:
– 70.000 $ hab ich durch eine gefälschte Wallet-App verloren.
– Geladen hab ich sie, weil sie echt aussah.
– Die Summe hat mich null geschützt. Sie hat den Fehlgriff nur teurer gemacht.

Der Beleg:
– Die Verbraucherzentrale nennt für Krypto eine Obergrenze: höchstens 5 % des Vermögens, und nur Geld, auf das man notfalls verzichten kann (Quelle: Verbraucherzentrale, „Bitcoin: Vom alternativen Zahlungsmittel zum Spekulationsobjekt“, Stand 26.01.2026).

Die Wahrheit:
– Die Summe entscheidet nur, wie teuer ein Fehlgriff wird.
– Ein kleiner Betrag macht einen Fehlgriff klein.
– Sicherer macht ihn nur eins: verstehen, was du kaufst. Vor dem ersten Euro.

Mein Wendepunkt kam ohne neues Geld. Ich hab Schritt für Schritt verstanden, was ich kaufe. Daraus wurde ein einfaches, langfristiges System.

Dein Test, drei Fragen vor dem ersten Kauf:
1. Kann ich in einem Satz sagen, was ich kaufe?
2. Darf das Geld lange liegen, auch bei minus der Hälfte?
3. Sind es höchstens 5 % meines Vermögens?

Dein Merkzettel:
– Viel Geld schützt null. Es macht Fehlgriffe teurer.
– Höchstens 5 % deines Vermögens, laut Verbraucherzentrale.
– Nur Geld, auf das du notfalls verzichten kannst.
– Erst verstehen, dann kaufen.

Ich bin kein Genie. Wenn ich das nach 70.000 $ Verlust geschafft habe, schaffst du den sicheren Einstieg auch.

Keine Anbieter-Empfehlung, keine Coin-Empfehlung, keine Kursprognose. Für jeden Krypto-Anfänger, der Bitcoin an einer Börse kaufen will und sich vor Betrug und teuren Fehlgriffen schützen möchte.

Hast du mit dem Einstieg gewartet, weil du dachtest, du brauchst mehr Geld? Schreib Ja oder Nein in die Kommentare.

Speichere dir das für deinen ersten Kauf.

''' + TAGS)

if __name__ == '__main__':
    which = sys.argv[1:] or list(POSTS)
    allpng = {}
    ok_all = True
    for name in which:
        p = POSTS[name]
        ok = check_text(name + ' Caption', p['caption']) and all(check_text(name + ' Alt', a) for a in p['alts'])
        ok_all = ok_all and ok
        assert len(p['alts']) == len(p['slides']), name + ': Zahl der Alt-Texte weicht ab'
        allpng[name] = build(name, p['slides'])
    json.dump(allpng, open(os.path.join(OUT, 'pngs.json'), 'w'), indent=1)
    print('Texte sauber:', ok_all)
