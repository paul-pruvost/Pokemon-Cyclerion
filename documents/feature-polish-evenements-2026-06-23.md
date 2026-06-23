# Feature — Pass qualité d'écriture des événements (custom) — 2026-06-23

- **Date :** 2026-06-23
- **Statut :** appliqué (24 maps custom scannées, 11 modifiées), **à tester en jeu**
- **Résumé :** Polissage conservateur des dialogues d'events authorés (le démo stock n'est pas touché). 100 corrections via script de remplacements précis (`scratchpad/polish_events.py`), backup `.bak` + round-trip vérifié sur chaque map.

## Décisions (PE-D)

- **PE-D-1** — **Polissage conservateur** : on corrige l'objectif (résidus de dev, fautes, mauvais mots, capitalisation, ponctuation, mots français, bug objet/texte) et on lisse les phrases les plus maladroites, en **préservant la formulation, l'intention et la voix des personnages**. Aucun contenu inventé.
- **PE-D-2** — **Humour conservé** : les vannes assumées sont gardées telles quelles (ex. rival « What a jerk name... », Hyacinth « So why the fu** are you here?! ») ; seule la forme autour est corrigée.
- **PE-D-3** — Périmètre : maps custom uniquement. Démo stock (Battle Frontier, Safari, Nurse, fossiles, etc.) **non touché**.

## Catégories corrigées (100 changements)

- **Résidus de dev supprimés** : Map001 intro — message « …the exact same as in FireRed… » et « Enjoy the Starter Kit. You should give credit… » (retirés en entier).
- **Nom de personnage** : Map032 — « Oak: » → « Hyacinth: » ; macro « \Pn » → « \PN ».
- **Fautes / mots** : « budy »→buddy, « bicyclette »→bicycle, « Nett Balls »→Net Balls, « nevermind »→never mind, « day break »→day off, « gyms badge »→Gym Badges, « you can one these outside »→find one of these, etc.
- **Style Pokémon** : pokemon/pokemons→Pokémon, pokeball(s)→Poké Ball(s).
- **Ponctuation** : espaces avant `! ? .` resserrés (réflexe FR) sur tout le custom.
- **Grammaire/clarté** : « I made you come to talk about something with you »→« I called you here to talk about something important », « boys your age »→« kids your age », « It seems not to react »→« It doesn't seem to react », « my dream all catch them all »→« my dream: catching them all », etc.
- **🐛 Bug objet/texte** : Map084 ev10 donnait `:ORANBERRY` mais affichait « Paralyze Heal » → message corrigé « Oran Berry ».
- **🔗 Cohérence canon** : Map081 (récit de la région) disait « **50 years ago** » → **« 60 years ago »** (aligne sur INC-1, cf. [lore-histoire-region](lore-histoire-region.md)).

## Découverte technique

Les textes d'events sont stockés en **deux types** : `bytes` (ASCII-8BIT, RMXP) **et** `RubyString` (UTF-8). `isinstance(x, str)` est **faux** pour `RubyString` → un 1er passage les ratait (ex. « Hey budy! »). Le script gère désormais `bytes`/`str`/`RubyString`. (Note ajoutée au playbook.)

## Maps modifiées (backup `.bak` + round-trip OK)

001, 003, 005, 022, 032, 033, 081, 084, 086, 101, 105.

## À tester en jeu

Relire les scènes clés : intro (001), labo/choix starter (032), maison de Mom (003), rival + villageois (022), récit Valora (081, vérifier « 60 years »), routes/Bramblepath/Driftshore (083-086). Si une formulation ne te plaît pas, dis-le et j'ajuste (rollback possible via `.bak`).
