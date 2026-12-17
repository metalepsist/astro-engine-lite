# astro-engine-lite

An astrology skill for AI agents. It casts real charts from birth data with a
deterministic, standard-library ephemeris, then reads them with grounded rulesets.

It covers five specialties: Western tropical astrology (natal, transits, solar,
lunar and planetary returns, progressions, moon phase), Vedic astrology (rashi
chart, nakshatras, dashas, navamsa and other vargas, panchang), numerology,
synastry with a compatibility score, and composite charts. Tibetan astrology is
covered as a reading guide without engine computation.

BaZi (Saju), Tojeong Bigyeol, Sukuyo, I Ching and tarot are out of scope, as are
horary, astrocartography, planetary hours and event charts.

- SKILL.md: how the agent gathers birth data, runs the engine and gives a reading
- scripts/: the engine (Python 3.10+, standard library only)
- references/: interpretation rulesets
- assets/: template for saving a birth profile to memory

License: MIT (see LICENSE).
