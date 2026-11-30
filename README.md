# Fyn Knorn

**Data Science (M.Sc.) an der Universität Leipzig** · Stadtdaten, Geodaten und Stadtklima

Ich werte offene Daten über Städte aus, vor allem über Leipzig: Wie verändern sich die Viertel,
wo lohnt es sich zu entsiegeln, wie kommt man nachts nach Hause? Jedes Projekt prüfe ich von Hand
gegen andere Quellen und schreibe die Ergebnisse als Bericht auf, den man auch ohne Fachwissen
versteht.

🌐 **[fyn-knorn.netlify.app](https://fyn-knorn.netlify.app)**: Berichte, Karten und Kontakt

## Reihe „Leipzig in Daten“

<table>
<tr>
<td width="300"><a href="https://github.com/FynKnorn/leipzig-stadtentwicklung"><img src="assets/stadtentwicklung.webp" width="280" alt="Karte der Leipziger Ortsteile mit Aufwertungs-Index"></a></td>
<td>
<b>Nr. 1 · Wandel der Leipziger Ortsteile 2011 bis 2025</b><br>
Die Aufwertung wandert durch den Leipziger Osten. 48 kleinräumige Reihen der Stadt, per
Gauß-Prozess geglättet und zu einem Index verdichtet, sechs Entwicklungstypen und eine
„Zeitmaschine“, geprüft mit einem Rückblick-Test.<br>
<sub>Python · pandas · GeoPandas · scikit-learn</sub><br>
<a href="https://github.com/FynKnorn/leipzig-stadtentwicklung">Code</a> ·
<a href="https://fyn-knorn.netlify.app/wandel-der-ortsteile/">Bericht</a>
</td>
</tr>
<tr>
<td><a href="https://github.com/FynKnorn/leipzig-entsiegelung"><img src="assets/entsiegelung.webp" width="280" alt="Karte der versiegelten Flächen in Leipzig"></a></td>
<td>
<b>Nr. 2 · Entsiegelungspotenziale 2025</b><br>
2.591 Flächen ließen sich entsiegeln, Höfe im Blockinneren bringen am meisten. Ein U-Net
erkennt Versiegelung im Luftbild (20 cm), ein Hitzemodell schätzt die Abkühlung, ein
Optimierer verteilt 1000 Bäume dorthin, wo sie den meisten Menschen nützen.<br>
<sub>Python · PyTorch · Rasterio · GeoPandas · Landsat</sub><br>
<a href="https://github.com/FynKnorn/leipzig-entsiegelung">Code</a> ·
<a href="https://fyn-knorn.netlify.app/entsiegelung/">Bericht</a>
</td>
</tr>
<tr>
<td><a href="https://github.com/FynKnorn/leipzig-oepnv-anbindung"><img src="assets/oepnv.webp" width="280" alt="Erreichbarkeit ab Hauptbahnhof mit Rad, am Tag und in der Nacht"></a></td>
<td>
<b>Nr. 3 · Nächtliche Erreichbarkeit 2026</b><br>
Nachts rückt Leipzig auseinander: 38 statt 28 Minuten bis nach Hause. Reisezeiten von Tür zu
Tür aus dem GTFS-Fahrplan für jede Stunde der Woche, dazu Szenarien für das Nachtnetz.<br>
<sub>Python · GTFS · GeoPandas · Folium</sub><br>
<a href="https://github.com/FynKnorn/leipzig-oepnv-anbindung">Code</a> ·
<a href="https://fyn-knorn.netlify.app/naechtliche-erreichbarkeit/">Bericht</a>
</td>
</tr>
<tr>
<td><img src="assets/sensor.webp" width="280" alt="Feinstaub-Zeitreihen: lokales Ereignis, Defekt, stadtweite Episode"></td>
<td>
<b>Nr. 4 · Luftlage in Leipzig</b> <sub>(erscheint Anfang 2027)</sub><br>
Kaputter Sensor, Ofen nebenan oder Smog in der ganzen Stadt? Ein Jahr Daten der
Bürger-Feinstaubsensoren, abgeglichen mit den amtlichen Messstationen, dazu ein eigener
Sensor auf dem Dach.<br>
<sub>Python · Zeitreihen · Anomalie-Erkennung · Kalibrierung</sub>
</td>
</tr>
</table>

## Weitere Projekte

<table>
<tr>
<td width="300"><a href="https://github.com/FynKnorn/krankenhausfaelle-kreise"><img src="assets/krankenhaus.webp" width="280" alt="Karte der Krankenhausfälle je Kreis, altersbereinigt"></a></td>
<td>
<b>Krankenhausfälle je Kreis</b> <sub>(in Arbeit)</sub><br>
Wo landen Menschen häufiger im Krankenhaus, wenn man das Alter herausrechnet? Offene
Diagnosestatistik 2016 bis 2024 für rund 400 Kreise, ETL mit SQL in ein kleines Sternschema,
indirekte Standardisierung.<br>
<sub>Python · SQL · DuckDB · GeoPandas</sub><br>
<a href="https://github.com/FynKnorn/krankenhausfaelle-kreise">Code</a>
</td>
</tr>
</table>

## Werkzeuge

Python (pandas, GeoPandas, Rasterio, scikit-learn, PyTorch) · SQL · R · QGIS · Git

<details>
<summary>English summary</summary>

I am a Data Science master's student at Leipzig University, working with open urban data:
how neighbourhoods change, where unsealing paved surfaces would cool the city most, and how
well public transport works at night. Every project is checked by hand against other sources
and ends in a plain-language report. The reports are in German; each repository has an
English summary. More at [fyn-knorn.netlify.app](https://fyn-knorn.netlify.app).

</details>
