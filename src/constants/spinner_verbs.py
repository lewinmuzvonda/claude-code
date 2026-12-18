"""Whimsical loading verbs shown while the agent is thinking."""

from __future__ import annotations

import random

SPINNER_VERBS: list[str] = [
    "Pondering",
    "Mulling",
    "Cogitating",
    "Ruminating",
    "Percolating",
    "Recombobulating",
    "Combobulating",
    "Noodling",
    "Marinating",
    "Simmering",
    "Brewing",
    "Fermenting",
    "Synthesizing",
    "Distilling",
    "Untangling",
    "Deciphering",
    "Unraveling",
    "Contemplating",
    "Deliberating",
    "Musing",
    "Digesting",
    "Churning",
    "Concocting",
    "Wrangling",
    "Assembling",
    "Conjuring",
    "Calibrating",
    "Harmonizing",
    "Orchestrating",
    "Crunching",
    "Reshuffling",
    "Rearranging",
    "Polishing",
    "Tinkering",
    "Fiddling",
    "Juggling",
    "Decoding",
    "Extrapolating",
    "Interpolating",
    "Reverse-engineering",
    "Spelunking",
    "Consulting the oracle",
    "Rummaging",
    "Sifting",
    "Prospecting",
    "Excavating",
    "Composing",
    "Incubating",
    "Gestating",
    "Crystallizing",
]


def random_verb() -> str:
    """Return a random spinner verb."""
    return random.choice(SPINNER_VERBS)


def random_status() -> str:
    """Return a random spinner verb formatted as a status line (e.g. 'Mulling...')."""
    return f"{random_verb()}..."
