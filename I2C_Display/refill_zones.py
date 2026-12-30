#!/usr/bin/env python3
"""Refill every copper zone of a KiCad 9 board and save it (needs KiCad 9's bundled Python / pcbnew).

Run after any track edit made outside KiCad (finish_router.py, scripted polish) so pours flow
around the new copper before DRC:
    python refill_zones.py Board.kicad_pcb
Close the board in KiCad first: KiCad overwrites the file when it saves.
"""
import sys

import pcbnew  # noqa: E402  (KiCad 9 Python only)


def main():
    if len(sys.argv) < 2:
        print(__doc__)
        return 1
    path = sys.argv[1]
    board = pcbnew.LoadBoard(path)
    zones = list(board.Zones())
    pcbnew.ZONE_FILLER(board).Fill(zones)
    pcbnew.SaveBoard(path, board)
    print(f"Refilled {len(zones)} zone(s) -> {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
