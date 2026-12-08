# Crossword layout experiments

The previous silhouette experiments were deleted. These new designs are actual word-intersection layouts: letters are shown in the grid, `#` marks an unused/block cell, and each file lists the placed entries with direction and start coordinates.

The generator uses a placement strategy based on the public `genxword` project: start with a word, search for legal crossing coordinates, reject collisions and side-touching placements, score candidates by intersections, and keep the best connected result from repeated attempts.

Reference used:

- `https://github.com/riverrun/genxword`
- Local reference checkout: `/home/rocmal/.hermes/cache/scratch/genxword`

## Designs

### Design A - Compact

- 12 requested / 12 placed
- 12 x 15 trimmed grid
- Good for a short book-club warm-up puzzle
- More open space and fewer entries

File: `design-a-compact.txt`

### Design B - Fuller

- 16 requested / 16 placed
- 17 x 16 trimmed grid
- Denser crossings and a more recognizable crossword texture
- Good candidate for the first real implementation

File: `design-b-fuller.txt`

### Design C - Book club

- 20 requested / 20 placed
- 17 x 19 trimmed grid
- Uses the full current character bank
- Best candidate if the goal is one substantial puzzle containing every documented character

File: `design-c-book-club.txt`

No changes have been made to the web app. These are design artifacts for choosing a layout before implementation.
