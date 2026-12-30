successfully downloaded text file (SHA: d58a1236d94ed3eb63fb3e0c3a0a499c54f8952a)
# RC Outboard

[![Release](https://img.shields.io/github/v/release/dlx-jz/rc-outboard?include_prereleases)](https://github.com/dlx-jz/rc-outboard/releases) [![Licence: MIT](https://img.shields.io/badge/licence-MIT-blue)](LICENSE) [![PRs welcome](https://img.shields.io/badge/PRs-welcome-brightgreen)](CONTRIBUTING.md)

A 3D-printable, belt-drive outboard motor for radio-controlled boats. The motor lies under the cowl and turns the propeller shaft through a toothed belt, so there are no gears to line up. It was drawn to fit the [RC Speedboat](https://github.com/dlx-jz/rc-speedboat).

![Outboard](docs/view-outboard.png)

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

![Inside](docs/view-inside.png)
![On the speedboat](docs/view-on-boat.png)
![Exploded view](docs/view-exploded.png)

## What's here

- [`docs/build-guide.md`](docs/build-guide.md): print settings, parts to buy, assembly, first tests and sources
- `models/print-parts/`: 7 STL files, already turned for printing. The zip holds the same files plus the guide.
- `models/rc-outboard-rev-A.step`: editable model. Parts named `BUY_` are stand-ins for bought hardware.
- `cad/`: the Python (CadQuery) scripts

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
