# Weather Simulation (Python + Pygame)

A small real-time weather simulation built with Pygame and procedural graphics. It demonstrates rain and snow particle systems, storm lightning, adjustable wind, wet ground and puddles, snow accumulation, and live performance counters.

**Git repository:** https://github.com/AmaraSesay519/weather_simulation_project.git 

## Table of Contents
- [Requirements](#requirements)
- [Installation](#installation)
- [Run](#run)
- [Controls](#controls)
- [How It Works](#how-it-works)
- [Testing](#testing)
- [Project Structure](#project-structure)
- [Reproducibility](#reproducibility)
- [Known Limitations](#known-limitations)
- [Attribution and Licences](#attribution-and-licences)
- [Group Members and Individual Contributions](#group-members-and-individual-contributions)

## Requirements
- Python 3.9 or newer
- Pygame 2.x
- Windows, macOS, or Linux with a graphical desktop

## Installation
Open a terminal in the project folder and run:

```bash
python -m pip install -r requirements.txt
```

## Run
```bash
python main.py
```

## Controls

| Key | Action |
|---|---|
| `1` | Rain preset |
| `2` | Snow preset |
| `3` | Storm preset (rain and lightning) |
| `Left` / `Right` | Decrease / increase wind direction and strength |
| `+` / `-` | Increase / decrease particle intensity |
| `Space` | Pause / resume |
| `R` | Reset environmental effects |
| `Esc` | Quit |

## How It Works
Each particle stores its position, speed, size, and (for snow) a drift phase. The update loop moves particles and respawns them after they reach the ground.

- **Rain:** impacts increase ground wetness and may create puddles.
- **Snow:** impacts increase the height of a simple ground accumulation profile.
- **Storm:** the storm preset periodically draws a lightning flash.
- **HUD:** FPS and particle count are displayed on screen.

## Testing
Use the testing matrix in `report.pdf`. Record the actual FPS observed on your own computer. Results depend on hardware and window environment, so do not report unmeasured values.

## Project Structure
```text
.
├── main.py             # Complete simulation source
├── requirements.txt    # Dependency list
├── screenshots/        # Labelled evidence screenshots
└── report.pdf          # Project report template
```

## Reproducibility
No external assets or API keys are required. Particle positions and lightning timing use random values, so each run is visually different. The target frame rate is 60 FPS.

## Known Limitations
- This is a visual educational simulation, not a meteorological forecast.
- Wetness, puddles and snow depth are simplified visual effects.
- Lightning is represented by a brief drawn bolt and screen flash; thunder audio is not included.
- Performance varies by computer.

## Attribution and Licences
The project source is original and uses Pygame. Pygame is distributed under the GNU LGPL; see https://www.pygame.org/docs/ and https://www.pygame.org/wiki/about for details. No third-party images, sounds, or other assets are included.

## Group Members and Individual Contributions

| No. | Name | ID | Contribution |
|---:|---|---:|---|
| 1 | Mustapha Sankoh | 10520 | Project coordination |
| 2 | Theresa W. B. Mansaray | 10730 | Environment setup and configuration |
| 3 | Hawa Koroma | 10734 | Internet provision |
| 4 | Amara Sesay | 10519 | Project building and testing |
| 5 | Abu Bakarr Kargbo | 11768 | Screenshots of the three weather results |
| 6 | Saillieu Turay | 10963 | Report writing | 