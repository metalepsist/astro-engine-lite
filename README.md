# sky-machine-lite

> **This project is no longer updated. It has moved to [sky-machine](https://github.com/metalepsist/sky-machine).**

sky-machine has every mode and input field of this skill, and adds BaZi, Zi Wei
Dou Shu, computed Tibetan astrology, feng shui, Qimen Dunjia, horary,
astrocartography, planetary hours and event charts.

Calculation errors found after 5.0.0 are fixed only there. In this version Pluto
can be up to 2° off and Chiron up to 30°, and the Vertex, Lilith, several fixed
stars and some return dates are wrong.

## Move to sky-machine

Clone it somewhere other than your skills folder, link the skill folder, and
remove this one. It needs Python 3.10+ and nothing else.

```sh
git clone https://github.com/metalepsist/sky-machine.git
cd sky-machine
mkdir -p ~/.claude/skills
ln -s "$(pwd)/sky-machine" ~/.claude/skills/sky-machine
rm -r ~/.claude/skills/sky-machine-lite
```

Then call it with `/sky-machine`. Charts there include BaZi by default. For the
old selection, ask for Western and Vedic only (`"systems": ["western","vedic"]`).

## About this version

An astrology skill for AI agents. It calculates charts from birth data with a
deterministic ephemeris built on the Python standard library, then reads them
using the rulesets in `references/`.

It covers four specialties: Western tropical astrology (natal, transits, solar,
lunar and planetary returns, progressions, moon phase), Vedic astrology (rashi
chart, nakshatras, dashas, navamsa and other vargas, panchang), synastry
with a compatibility score, and composite charts. For Tibetan astrology there is
a reading guide, but the engine doesn't calculate it.

BaZi (Saju), Tojeong Bigyeol, Sukuyo, I Ching and tarot are out of scope, as are
horary, astrocartography, planetary hours and event charts.

- SKILL.md: how the agent gathers birth data, runs the engine and gives a reading
- scripts/: the engine (Python 3.10+, standard library only)
- references/: interpretation rulesets
- assets/: template for saving a birth profile to memory

To use it as a Claude Code skill, clone it into your skills folder, then call it with `/sky-machine-lite`.

```sh
git clone https://github.com/metalepsist/sky-machine-lite.git ~/.claude/skills/sky-machine-lite
```

If you installed the skill under its old name, rename the folder `~/.claude/skills/astrology` to `~/.claude/skills/sky-machine-lite`.

License: MIT (see LICENSE).
