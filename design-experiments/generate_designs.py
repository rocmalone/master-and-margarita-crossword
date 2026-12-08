#!/usr/bin/env python3
"""Generate readable crossword-layout experiments from character names."""
from __future__ import annotations

import json
import random
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = json.loads((ROOT / "data" / "characters.json").read_text())


def can_place(grid, word, row, col, direction):
    rows, cols = len(grid), len(grid[0])
    dr, dc = (1, 0) if direction == "D" else (0, 1)
    end_r, end_c = row + dr * len(word), col + dc * len(word)
    if row < 0 or col < 0 or end_r > rows or end_c > cols:
        return False
    before = (row - dr, col - dc)
    after = (end_r, end_c)
    if 0 <= before[0] < rows and 0 <= before[1] < cols and grid[before[0]][before[1]]:
        return False
    if 0 <= after[0] < rows and 0 <= after[1] < cols and grid[after[0]][after[1]]:
        return False
    for i, letter in enumerate(word):
        r, c = row + dr * i, col + dc * i
        current = grid[r][c]
        if current and current != letter:
            return False
        if not current:
            if direction == "A":
                neighbors = ((r - 1, c), (r + 1, c))
            else:
                neighbors = ((r, c - 1), (r, c + 1))
            for nr, nc in neighbors:
                if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc]:
                    return False
    return True


def intersections(grid, word, row, col, direction):
    dr, dc = (1, 0) if direction == "D" else (0, 1)
    return sum(bool(grid[row + dr * i][col + dc * i]) for i in range(len(word)))


def place(grid, word, row, col, direction):
    dr, dc = (1, 0) if direction == "D" else (0, 1)
    for i, letter in enumerate(word):
        grid[row + dr * i][col + dc * i] = letter


def generate(words, size, seed, attempts=160):
    rng = random.Random(seed)
    best = None
    for _ in range(attempts):
        grid = [[None for _ in range(size)] for _ in range(size)]
        placements = []
        ordered = sorted(words, key=lambda w: (-len(w), rng.random()))
        first = ordered[0]
        first_dir = rng.choice(["A", "D"])
        if first_dir == "A":
            first_row, first_col = size // 2, (size - len(first)) // 2
        else:
            first_row, first_col = (size - len(first)) // 2, size // 2
        place(grid, first, first_row, first_col, first_dir)
        placements.append((first, first_row, first_col, first_dir))
        for word in ordered[1:]:
            candidates = []
            for placed_word, pr, pc, pd in placements:
                pdr, pdc = (1, 0) if pd == "D" else (0, 1)
                for pi, pletter in enumerate(placed_word):
                    for wi, wletter in enumerate(word):
                        if pletter != wletter:
                            continue
                        direction = "A" if pd == "D" else "D"
                        dr, dc = (1, 0) if direction == "D" else (0, 1)
                        row = pr + pdr * pi - dr * wi
                        col = pc + pdc * pi - dc * wi
                        if can_place(grid, word, row, col, direction):
                            cross = intersections(grid, word, row, col, direction)
                            center = -abs(row - size / 2) - abs(col - size / 2)
                            candidates.append((cross * 20 + center + rng.random(), row, col, direction))
            if candidates:
                _, row, col, direction = max(candidates)
                place(grid, word, row, col, direction)
                placements.append((word, row, col, direction))
        score = (len(placements), sum(intersections(grid, w, r, c, d) for w, r, c, d in placements))
        if best is None or score > best[0]:
            best = (score, grid, placements)
        if len(placements) == len(words):
            break
    assert best is not None
    return best


def trim(grid, placements):
    occupied = [(r, c) for r, row in enumerate(grid) for c, value in enumerate(row) if value]
    min_r, max_r = min(r for r, _ in occupied), max(r for r, _ in occupied)
    min_c, max_c = min(c for _, c in occupied), max(c for _, c in occupied)
    trimmed = [row[min_c:max_c + 1] for row in grid[min_r:max_r + 1]]
    shifted = [(w, r - min_r, c - min_c, d) for w, r, c, d in placements]
    return trimmed, shifted


def render(name, grid, placements, seed, requested):
    grid, placements = trim(grid, placements)
    lines = [
        f"{name}",
        f"seed={seed}  requested={requested}  placed={len(placements)}  size={len(grid)}x{len(grid[0])}",
        "# = block / unused cell; letters show the actual intersecting entries",
        "",
    ]
    for row in grid:
        lines.append("".join(ch if ch else "#" for ch in row))
    lines += ["", "PLACEMENTS (row, col are zero-based in this trimmed grid)"]
    for index, (word, row, col, direction) in enumerate(sorted(placements, key=lambda x: (x[1], x[2], x[3])), 1):
        lines.append(f"{index:02d} {direction} {word:<10} start=({row},{col})")
    return "\n".join(lines) + "\n"


def main():
    out = Path(__file__).parent
    names = [item["answer"] for item in DATA]
    designs = [
        ("design-a-compact.txt", "DESIGN A - COMPACT CONNECTED CROSSWORD", names[:12], 15, 11),
        ("design-b-fuller.txt", "DESIGN B - FULLER CROSSWORD", names[:16], 17, 22),
        ("design-c-book-club.txt", "DESIGN C - BOOK CLUB CROSSWORD", names, 21, 37),
    ]
    for filename, title, words, size, seed in designs:
        score, grid, placements = generate(words, size, seed)
        (out / filename).write_text(render(title, grid, placements, seed, len(words)))


if __name__ == "__main__":
    main()
