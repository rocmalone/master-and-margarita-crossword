# Master and Margarita Crossword

A web app that generates crosswords from important characters in Mikhail Bulgakov’s *The Master and Margarita*.

## Current status

The initial character scope is documented in [`docs/characters.md`](docs/characters.md). The first puzzle uses canonical, normalized character names and clue text derived from the three intertwined narrative strands: Moscow, Yershalaim, and Woland’s supernatural retinue. Every character has five hints, ordered hardest to easiest; the first hint is shown by default.

The playable prototype is [`index.html`](index.html). It now uses **Design C**, a fixed 17x19 connected crossword containing all 20 documented characters. Its visual language is an original editorial crossword treatment: black-and-white grid, top timer bar, Across/Down clue tabs, a focused clue pane, and restrained blue selection states. These are general crossword-app cues rather than a copy of The New York Times interface.

Progress is persisted in a browser cookie when served over HTTP, with localStorage as a fallback for direct `file://` opening where browsers may not permit cookies.

## Planned app shape

- Select a puzzle size and difficulty.
- Generate a connected crossword from the character bank.
- Reveal clues and answers progressively.
- Start each character with the hardest hint and reveal easier hints on demand.
- Show aliases and translation variants without duplicating grid entries.
- Keep the character bank as editable data so additional puzzles can be generated later.

## Next step

Turn the documented roster into the first playable crossword generator and add clue data.
