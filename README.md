# bambu-filament-preset

An agent skill for creating and installing custom user filament presets directly into **Bambu Studio** on macOS (with cloud-sync `.info` metadata) for your configured Bambu Lab printer and nozzle.

Includes a complete catalog of **33 SUNLU filament lines** (grounded in Bambu Studio's built-in `SUNLU/* @base.json` profiles plus SUNLU's published specifications) as well as generic defaults for any other brand.

## What's included

- [`SKILL.md`](./SKILL.md) — Agent instructions, workflow, material defaults, safety rules, and verification steps.
- [`references/sunlu-catalog.md`](./references/sunlu-catalog.md) — Full SUNLU filament reference catalog (PLA, PLA+, PLA+ 2.0, PLA Meta, High Speed PLA, Matte, Silk, Silk+, Rainbow, Marble, Wood, Glow, Sparkle, PLA-CF, PETG, High Speed/Matte PETG, PETG-CF, ABS/Easy ABS/High Speed ABS, ASA, PC/PC-ABS, Easy PA/PA-CF/PA6-GF, TPU 95A/90A/Silk/High Speed, PVA, HIPS).
- [`scripts/add_filament.py`](./scripts/add_filament.py) — Zero-dependency Python 3 CLI helper that reads your active printer, user ID, and Bambu Studio version from `BambuStudio.conf`, resolves the matching system parent preset and `base_id`, and writes both `.json` and `.info` files.

## Installation

Copy this folder into your global agent skills directory:

```bash
cp -R . ~/.gemini/config/skills/bambu-filament-preset
```

## Quick CLI usage

List all built-in SUNLU filament profiles:

```bash
python3 scripts/add_filament.py --list-sunlu
```

Create a new preset (dry run first):

```bash
python3 scripts/add_filament.py --vendor "SUNLU" --material "Silk PLA" --color "Gold" --dry-run
```

Write the preset to Bambu Studio:

```bash
python3 scripts/add_filament.py --vendor "SUNLU" --material "PLA+ 2.0" --color "Black"
```

Then quit and reopen Bambu Studio so it loads and cloud-syncs the new preset under **User Presets**.

## License

MIT
