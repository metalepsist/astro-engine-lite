# astro-engine-lite

An astrology skill for AI agents. It calculates charts from birth data with a
deterministic ephemeris built on the Python standard library, then reads them
using the rulesets in `references/`.

It covers five specialties: Western tropical astrology (natal, transits, solar,
lunar and planetary returns, progressions, moon phase), Vedic astrology (rashi
chart, nakshatras, dashas, navamsa and other vargas, panchang), numerology,
synastry with a compatibility score, and composite charts. For Tibetan astrology
there is a reading guide, but the engine doesn't calculate it.

BaZi (Saju), Tojeong Bigyeol, Sukuyo, I Ching and tarot are out of scope, as are
horary, astrocartography, planetary hours and event charts.

- SKILL.md: how the agent gathers birth data, runs the engine and gives a reading
- scripts/: the engine (Python 3.10+, standard library only)
- references/: interpretation rulesets
- assets/: template for saving a birth profile to memory

License: MIT (see LICENSE).
