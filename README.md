# astro-engine-lite

An astrology skill for AI agents. It casts real charts from birth data with a
deterministic, standard-library ephemeris, then reads them with grounded rulesets.

It covers Western tropical, Vedic (sidereal) and Chinese BaZi charts, plus
synastry, compatibility, transits, returns, progressions, divisional charts,
panchang, moon phase, planetary hours and numerology.

- SKILL.md: how the agent gathers birth data, runs the engine and gives a reading
- scripts/: the engine (Python 3.10+, standard library only)
- references/: interpretation rulesets
- assets/: template for saving a birth profile to memory

License: MIT (see LICENSE).
