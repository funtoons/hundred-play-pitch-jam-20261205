#!/usr/bin/env python3
"""Write the four-line game pitch to /output/entry.txt (offline, stdlib only)."""
import os

ENTRY = (
    "Name: Echo Vault\n"
    "Hook: Steal three singing bells from a one-room museum while ghosts of your "
    "last three escapes patrol exactly where you ran.\n"
    "Core loop: In the first 30 seconds you dash between plinths, grab the bells "
    "in any order, vault a laser, and slip out before the door seals, knowing "
    "every step becomes a guard.\n"
    "Why replay: Each route rewrites the patrols, so a greedy shortcut today "
    "becomes tomorrow's ambush; run a decoy loop to park a ghost, chase a "
    "cleaner escape time, and daily plinth layouts plus the oldest ghost "
    "fading away keep forcing new lines through the same room.\n"
)


def main() -> None:
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
