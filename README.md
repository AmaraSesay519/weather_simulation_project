# Weather Simulation (Python + Pygame)

A small real-time weather simulation built with Pygame and procedural graphics. It demonstrates rain and snow particle systems, storm lightning, adjustable wind, wet ground/puddles, snow accumulation, and live performance counters.

## Requirements
- Python 3.9 or newer
- Pygame 2.x
- Windows, macOS, or Linux with a graphical desktop

## Installation
Open a terminal in this folder and run:

```bash
python -m pip install -r requirements.txt
```

## Run
```bash
python main.py
```

## Controls
- `1`: Rain preset
- `2`: Snow preset
- `3`: Storm preset (rain and lightning)
- `Left` / `Right`: decrease/increase wind direction and strength
- `+` / `-`: increase/decrease particle intensity
- `Space`: pause/resume
- `R`: reset environmental effects
- `Esc`: quit

## How it works
Each particle stores its position, speed, size, and (for snow) a drift phase. The update loop moves particles and respawns them after they reach the ground. Rain impacts increase ground wetness and may create puddles. Snow impacts increase the height of a simple ground accumulation profile. The storm preset periodically draws a lightning flash. FPS and particle count are displayed in the HUD.

## Testing
Use the testing matrix in `report.pdf`. Record the actual FPS observed on your own computer. Results depend on hardware and window environment; do not report unmeasured values.

## Project structure
- `main.py`: complete simulation source
- `requirements.txt`: dependency list
- `screenshots/`: save labelled evidence screenshots here
- `report.pdf`: project report template

## Reproducibility
No external assets or API keys are required. Particle positions and lightning timing use random values, so each run is visually different. The target frame rate is 60 FPS.

## Known limitations
- This is a visual educational simulation, not a meteorological forecast.
- Wetness, puddles and snow depth are simplified visual effects.
- Lightning is represented by a brief drawn bolt and screen flash; thunder audio is not included.
- Performance varies by computer.

## Attribution and licences
The project source is original and uses Pygame. Pygame is distributed under the GNU LGPL; see https://www.pygame.org/docs/ and https://www.pygame.org/wiki/about for details. No third-party images, sounds, or other assets are included.

## Submission details to complete
- Student/group member names and IDs: [ADD DETAILS]
- Individual contributions: [ADD DETAILS]
- Git repository URL: [ADD AFTER PUSHING]
- Final tag or commit: [ADD AFTER COMMITTING]
