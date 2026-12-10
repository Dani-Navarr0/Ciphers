"""Two full Brunswik pages transcribed by eye from pages/p068.png (3500-3599) and pages/p107.png (7400-7499)."""
P068 = """escadre escalader escalier escapade escarmouche escarpement escarper esclavage esclave escompte escompter
escompteur escroc escroquer espace espacer espece esperance esperer espion espionnage espionner esprit esquisse
esquisser esquiver essai essayer essence essentiel essor essuyer est estafette estaminet estampille estampiller
estimation estime estimer estomac estropier et etablir etablissement etage etain etaler etancher etang etape etat
etat-major etayer eteindre etendre etendue eternel eterniser etinceler etincelle etioler etiquette etoffe etoile
etonnement etonner etouffer etourderie etourdi etourdir etrange etranger etrangler etre etreindre etreinte etrenne
etroit etroitement etude etudiant etudier europeen eux evacuation evacuer evader(s') evaluation evaluer evangile
evanouir(s') evanouissement evaporer evaser evasif evasion eveil eveiller evenement""".split()
P107 = """retablir retablissement retard retardataire retarder retenir retentissement retenue reticence retif retirer
retomber retorquer retors retour retourner retractation retracter retrait retraite retranchement retrancher
retremper retribuer retribution retroactif retroaction retroceder retrocession retrograde retrograder reunion
reunir reussir reussite revanche reve reveil reveiller revelateur revelation reveler revendication revendiquer
revenir revenu rever reverence reverer revers reversible revirement revision revivre revocable revocation revoir
revolte revolter revolu revolution revolutionnaire revolutionner revoquer revue rez-de-chaussee rheteur rhetorique
riche richement richesse ricocher ridicule ridiculiser rien* rieur rigide rigidite rigoureux rigueur riposter rire
risee risque risquer rite rivage rival rivaliser rivalite riverain riviere rixe riz riziere robe robuste
rocailleux rocher roder""".split()
assert len(P068) == 100 and len(P107) == 100, (len(P068), len(P107))
WORDS = {3500 + i: w for i, w in enumerate(P068)}
WORDS.update({7400 + i: w for i, w in enumerate(P107)})
