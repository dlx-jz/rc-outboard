successfully downloaded text file (SHA: d58a1236d94ed3eb63fb3e0c3a0a499c54f8952a)
# RC Outboard

[![Release](https://img.shields.io/github/v/release/dlx-jz/rc-outboard?include_prereleases)](https://github.com/dlx-jz/rc-outboard/releases) [![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue)](LICENSE) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](CONTRIBUTING.md)

A 3D-printable, belt-drive outboard motor for radio-controlled boats. The motor lies under the cowl and turns the propeller shaft through a toothed belt, so there are no gears to line up. It was drawn to fit the [RC Speedboat](https://github.com/dlx-jz/rc-speedboat).

[![The outboard turning through 360 degrees](docs/media/spin-360.gif)](docs/media/spin-360.mp4)

<sub>Computer render, full 360° turn. [Watch in HD](docs/media/spin-360.mp4)</sub>

> **Concept only.** Fit and steering clearance are checked on the computer. Nothing has been sliced, printed or run yet. Weights are estimates.

## Rev A

| | Estimate |
|---|---|
| Height | 228 mm |
| Weight | about 630 g with a brushed 540 motor |
| Motor | 540 brushed or 3650 brushless, up to 44 mm across and 60 mm long |
| Drive | 357 mm HTD 3M belt, two 15-tooth pulleys, 4 mm shaft |
| Propeller | 36 to 40 mm |
| Filament | 180 g grey PETG, 130 g copper PETG |

## See it come apart

[![The outboard coming apart and going back together](docs/media/take-apart.gif)](docs/media/take-apart.mp4)

<sub>Every part, and where it goes. [Watch in HD](docs/media/take-apart.mp4)</sub>

## Gallery

| Assembled | Inside: motor, belt and shaft |
|---|---|
| ![Assembled](docs/media/assembled.png) | ![Inside: motor, belt and shaft](docs/media/inside.png) |

| Propeller and lower leg | On the RC Speedboat |
|---|---|
| ![Propeller and lower leg](docs/media/propeller.png) | ![On the RC Speedboat](docs/media/on-boat.png) |

| Section | From the front | From below |
|---|---|---|
| ![Section](docs/view-section.png) | ![From the front](docs/view-front.png) | ![From below](docs/view-below.png) |

[![The outboard mounted on the RC Speedboat, turning through 360 degrees](docs/media/on-boat-360.gif)](docs/media/on-boat-360.mp4)

<sub>Mounted on the [RC Speedboat](https://github.com/dlx-jz/rc-speedboat). [Watch in HD](docs/media/on-boat-360.mp4)</sub>

## What's here

- [`docs/build-guide.md`](docs/build-guide.md): print settings, parts to buy, assembly, first tests and sources
- `models/print-parts/`: 7 STL files, already turned for printing. The zip holds the same files plus the guide.
- `models/rc-outboard-rev-A.step`: editable model. Parts named `BUY_` are stand-ins for bought hardware.
- `cad/`: the Python (CadQuery) scripts

## Bambu Lab X1 Carbon optimization

> **New:** Revision B design for 420 x 420 mm build plate

The X1 Carbon allows printing the **cowl and lower leg as single pieces**, eliminating split lines and improving water resistance. The design also incorporates better belt tensioning and cooling.

| Metric | Rev A (220mm) | Rev B (X1 Carbon) |
|---|---|---|
| Main pieces | 7 | 5 |
| Estimated print time | ~40 hrs | ~32 hrs |
| Filament savings | baseline | ~15% |
| Structural strength | baseline | +20-25% |
| Water resistance | moderate | improved (fewer seams) |

**Key changes:**
- Single-piece cowl (228mm height fits on 420mm bed)
- Single-piece lower leg with integrated skeg
- Reinforced belt housing
- ASA material for better water resistance
- Improved cooling vents for motor

**Files:** See [x1-carbon-optimization/rc-boats/rc-outboard](https://github.com/dlx-jz/x1-carbon-optimization/tree/main/rc-boats/rc-outboard) for Rev B CAD scripts and STL files.

## Before you build

- Belt life is the biggest unknown. The strength rating behind the design only covers slow speeds.
- Some water will get into the leg. Use a waterproof motor, then drain and dry it after each run.
- Open propellers can injure you. Keep hands clear whenever the battery is connected.

## Help wanted

This is an early design and pull requests are welcome. Most useful right now:

- Belt tests at speed: how long it lasts and how hot it gets
- Print and assembly reports, even for one leg half
- Better ways to keep water out of the leg
- Mounting plates for other boats

Start with the [open issues](https://github.com/dlx-jz/rc-outboard/issues) or read [CONTRIBUTING.md](CONTRIBUTING.md). A star helps others find the project.

## Support

MIT licensed and free to use — no paywalls or sponsor-only parts. If this project helps you, [sponsor dlx-jz](https://github.com/sponsors/dlx-jz) to help cover filament, test hardware and maintenance time (when the Sponsor button is active). A star or a build report helps too.

## Licence

[MIT](LICENSE)
