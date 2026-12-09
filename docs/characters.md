# *The Master and Margarita* — Crossword Character Scope

**Project:** generated crossword web app  
**Status:** initial character inventory  
**Scope:** central and highly recognizable characters from Mikhail Bulgakov’s novel, grouped by narrative strand. The first puzzle should use the normalized answer names in the table below; clues can refer to aliases and roles.

## Selection principles

- Include the title characters and the principal figures who connect the Moscow, Yershalaim, and supernatural strands.
- Prefer names that are distinctive enough to make fair crossword entries.
- Preserve alternate names where a translation commonly uses them; the app can accept one canonical answer while showing aliases in clues or notes.
- Keep the first puzzle focused rather than attempting every named minor character.

## Proposed first-puzzle roster

### Core / connective characters

| Canonical answer | Common aliases | Role / clue material | Strand |
|---|---|---|---|
| **MARGARITA** | Margarita Nikolayevna | The novel’s heroine; the Master’s beloved and a courageous participant in Woland’s world. | Moscow / supernatural |
| **MASTER** | the Master | A persecuted writer whose novel about Pilate and Yeshua becomes central to the story. | Moscow / Yershalaim |
| **WOLAND** | Satan; the foreign professor | Mysterious visitor to Moscow and master of the supernatural retinue. | Moscow / supernatural |
| **IVAN** | Ivan Bezdomny; Ivan Ponyryov; Homeless | Young poet whose encounter with Woland changes his understanding of reality. | Moscow |
| **PILATE** | Pontius Pilate | Procurator of Judea, tormented by his decision concerning Yeshua. | Yershalaim |
| **YESHUA** | Yeshua Ha-Notsri; Yeshua Ha-Nozri | Itinerant philosopher and healer at the center of the Master’s novel. | Yershalaim |

### Woland’s retinue

| Canonical answer | Common aliases | Role / clue material | Strand |
|---|---|---|---|
| **KOROVYEV** | Korovyev-Fagot; Fagot | Flamboyant, deceptive interpreter and chief accomplice in Woland’s entourage. | Supernatural |
| **BEHEMOTH** | Behemoth the cat | Enormous black cat, trickster, gunman, and comic agent of chaos. | Supernatural |
| **AZAZELLO** | Azazello | Red-haired demon and enforcer who helps draw Margarita into Woland’s orbit. | Supernatural |
| **HELLA** | Hella | Vampire-like member of Woland’s retinue. | Supernatural |
| **ABADONNA** | Abadonna | Silent figure associated with death and destruction in Woland’s circle. | Supernatural |

### Moscow literary and institutional world

| Canonical answer | Common aliases | Role / clue material | Strand |
|---|---|---|---|
| **BERLIOZ** | Mikhail Alexandrovich Berlioz | Chairman of MASSOLIT who meets Woland at Patriarch’s Ponds. | Moscow |
| **LATUNSKY** | Mstislav Lavrovich Latunsky | Literary critic whose attack on the Master has personal consequences. | Moscow |
| **STRAVINSKY** | Dr. Stravinsky | Director of the psychiatric clinic where Ivan and the Master are treated. | Moscow |
| **BOSOI** | Nikanor Ivanovich Bosoi | Housing official drawn into one of Woland’s absurd financial episodes. | Moscow |
| **VARENUKHA** | Ivan Savelyevich Varenukha | Variety-theater administrator caught up in the supernatural disturbances. | Moscow |

### Yershalaim and the Master’s novel

| Canonical answer | Common aliases | Role / clue material | Strand |
|---|---|---|---|
| **LEVI** | Levi Matvei; Matthew Levi | Former tax collector and devoted follower of Yeshua. | Yershalaim |
| **AFRANIUS** | Afranius | Head of Pilate’s secret police and an important intermediary in the Jerusalem chapters. | Yershalaim |
| **KAIFA** | Caiaphas; Joseph Caiaphas | High priest who opposes Yeshua. | Yershalaim |
| **BANGA** | Banga | Pilate’s loyal dog and companion. | Yershalaim |

## Recommended crossword answer policy

1. **Canonical answer:** use the bold form as the generated grid entry.
2. **Normalization:** uppercase letters only; remove spaces, hyphens, and punctuation when generating the grid.
3. **Aliases:** accept aliases in clue text and character notes, but do not create duplicate entries for the same character in the first puzzle.
4. **Difficulty tiers:**
   - **Easy:** MARGARITA, MASTER, WOLAND, IVAN, PILATE, YESHUA, BEHEMOTH.
   - **Medium:** KOROVYEV, AZAZELLO, BERLIOZ, LEVI, HELLA, STRAVINSKY.
   - **Hard:** ABADONNA, LATUNSKY, BOSOI, VARENUKHA, AFRANIUS, KAIFA, BANGA.
5. **Translation note:** spellings vary across English translations. The app should eventually let us choose a translation profile and display variants in the clue/reference panel.

## Hint policy

- Every character has at least five hints in `data/characters.json`.
- Hints are ordered from hardest to easiest.
- The interface reveals the first hint by default, then exposes the next hint only when the player asks for help.
- The final hint should be the most accessible clue and may identify the character's role directly.

## Pevear–Volokhonsky name display

The crossword grid keeps its existing canonical entries, while the live name list shows translation-specific spellings as `grid entry = Pevear–Volokhonsky form` when they differ:

| Grid entry | Pevear–Volokhonsky display |
|---|---|
| IVAN | IVAN PONYRYOV |
| PILATE | PONTIUS PILATE |
| YESHUA | YESHUA HA-NOZRI |
| KOROVYEV | KOROVIEV |
| ABADONNA | ABADDON |
| BOSOI | BOSOY |
| LEVI | LEVI MATVEI |
| AFRANIUS | APHRANIUS |

## Deferred characters

These are important supporting figures but are better reserved for a larger or advanced puzzle: Natasha, Frieda, Baron Meigel, Stepan Likhodeyev, Rimsky, Bengalsky, Aloisy Mogarych, Annushka, Nikolai Ivanovich, Mark Krysoboy, and Pontius Pilate’s executioners Dismas and Gestas.

## Sources consulted

- [Middlebury College — “Master and Margarita: Characters”](https://cweb.middlebury.edu/Bulgakov/PUBLIC_HTML/chars.html), a broad character index.
- [The Master and Margarita reference site — Biblical characters](https://www.masterandmargarita.eu/en/03karakters/personagesbijbel.html), for the Yershalaim names and translation variants.
- [The Master and Margarita character map](https://www.davidlapadat.com/post/the-master-and-margarita-character-map), for the relationships among the Moscow, Yershalaim, and supernatural strands.

The source material supports the central roster above; the exact first-puzzle count and clue wording remain product decisions.
