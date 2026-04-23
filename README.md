# Cellular Automata Playground

A modular research engine for simulating, analyzing, and experimenting with 1D cellular automata — built to explore both classical Wolfram rules and novel CA ideas.

> "It from Bit" — John Archibald Wheeler

---

## What This Is

This is a personal research tool designed around a single principle: **each module does exactly one thing and is fully replaceable.** You can swap the neighborhood strategy, the update rule, or the renderer without touching anything else.

The engine currently supports 1D binary cellular automata (Wolfram-style), with the architecture deliberately designed to extend toward k-color, extended radius, hierarchical, temporal, relativistic, and competing-rule CAs — all documented in `docs/ca.md`.

---

## Project Structure

```
cellular-automata-playground/
├── src/
│   ├── cell_space.py           # Grid state container
│   ├── simulation.py           # Orchestrator (runs the loop, stores history)
│   ├── analyzer.py             # Measurement tools (entropy, stability, change rate)
│   ├── experiment_runner.py    # Automated multi-rule experiments + CSV export
│   ├── logger.py               # (stub — in progress)
│   ├── neighborhood/
│   │   ├── neighborhood.py         # Abstract base
│   │   ├── toroidal_neighborhood.py  # Wrapping edges (ring world)
│   │   └── fixed_neighborhood.py   # Hard edges (0 outside bounds)
│   ├── rule/
│   │   ├── rule.py             # Abstract base
│   │   └── wolfram_rule.py     # Classic binary Wolfram rules (0–255)
│   ├── stepper/
│   │   ├── stepper.py          # Abstract base
│   │   └── synchronous_stepper.py  # All cells update simultaneously
│   └── render/
│       ├── renderer.py         # Abstract base
│       └── matplotlib_renderer.py  # Saves spacetime diagram as PNG
├── test/                       # Manual test scripts (usage examples)
├── docs/
│   ├── architecture.md         # Module design and responsibilities
│   ├── ca.md                   # Research notes and novel CA ideas
│   └── guide.md                # How to do independent research
├── output/                     # Generated plots and experiment CSVs
├── logs/
└── pyproject.toml
```

---

## Modules

### `CellSpace`
The state of the world at one point in time — a flat list of cell values. Starts with a single active cell in the middle. Knows nothing about rules or neighborhoods.

### `Neighborhood`
Answers the question: *which cells does a given cell see?*

| Implementation | Behavior |
|---|---|
| `ToroidalNeighborhood(radius)` | Wraps around — last cell connects to first |
| `FixedNeighborhood(radius)` | Cells outside bounds are treated as 0 |

### `Rule`
Takes a neighborhood (list of cell values) and returns the next state of the cell.

| Implementation | Behavior |
|---|---|
| `WolframRule(number)` | Classic Wolfram binary rule (0–255) |

### `Stepper`
Controls *how* a generation is computed.

| Implementation | Behavior |
|---|---|
| `SynchronousStepper` | All cells update simultaneously (standard) |

### `Simulation`
The orchestrator. Holds everything together and runs N generations. Stores the complete history (every generation) for later analysis or rendering.

### `Analyzer`
A passive observer — measures, never modifies. Methods:

| Method | What it measures |
|---|---|
| `count_living_cells(cell_space)` | Number of active (1) cells |
| `compare_generations(prev, next)` | Difference count + which cells changed |
| `is_stable(history, length)` | No change in the last N generations |
| `is_periodic(history, start, period)` | Repeating pattern with given period |
| `change_rate(prev, next)` | % of cells that changed |
| `average_change_rate(history)` | Mean change rate across all generations |
| `local_entropy(cell_space)` | Shannon entropy of the current state |

### `MatplotlibRenderer`
Renders the full simulation history as a spacetime diagram (time on Y axis, cells on X axis). Saves to a PNG file.

### `ExperimentRunner`
Automates running multiple rules against the same setup. Collects stability and periodicity results for each rule and exports them to a CSV file.

---

## Quick Start

**Requirements:** Python 3.12+, [uv](https://github.com/astral-sh/uv)

```bash
git clone https://github.com/solyshi/cellular-automata-playground.git
cd cellular-automata-playground
uv sync
```

### Run Rule 110 for 50 generations

```python
from src.cell_space import CellSpace
from src.neighborhood.toroidal_neighborhood import ToroidalNeighborhood
from src.rule.wolfram_rule import WolframRule
from src.stepper.synchronous_stepper import SynchronousStepper
from src.simulation import Simulation
from src.render.matplotlib_renderer import MatplotlibRenderer

world = CellSpace(200)
neighborhood = ToroidalNeighborhood(1)
rule = WolframRule(110)
stepper = SynchronousStepper()

sim = Simulation(world, neighborhood, rule, stepper)
sim.step(50)

renderer = MatplotlibRenderer()
renderer.render(sim.history, filepath="output/rule110.png")
```

### Analyze stability across all 256 Wolfram rules

```python
from src.cell_space import CellSpace
from src.neighborhood.toroidal_neighborhood import ToroidalNeighborhood
from src.stepper.synchronous_stepper import SynchronousStepper
from src.analyzer import Analyzer
from src.experiment_runner import ExperimentRunner
from src.rule.wolfram_rule import WolframRule

first_gen = CellSpace(100)
neighborhood = ToroidalNeighborhood(1)
stepper = SynchronousStepper()
analyzer = Analyzer()

rules = [WolframRule(i) for i in range(256)]

runner = ExperimentRunner(first_gen, neighborhood, stepper, 100, analyzer, "wolfram_survey")
result = runner.run_experiment(rules)
runner.export_csv(result)
# → output/wolfram_survey/data.csv
```

### Run test scripts

```bash
uv run python test/test_simulation.py
uv run python test/test_experiment_runner.py
uv run python test/test_analyzer.py
```

---

## Research Ideas

The `docs/ca.md` file contains the full research notes including novel CA ideas not yet implemented:

| ID | Idea | Status |
|---|---|---|
| CA | Extended neighborhood radius (radius 2, 3+) | Planned |
| H | Hierarchical / nested CA (parent cells control child rulesets) | Planned |
| K | k-color CA (more than binary states) | Planned |
| CA-1 | Topologically adaptive CA (neighborhood structure evolves) | Novel |
| CA-2 | Temporal neighborhood (past states as neighbors) | Novel |
| CA-3 | Entropy-driven rule selection | Novel |
| CA-4 | Bidirectional hierarchy (bottom-up + top-down) | Novel — high priority |
| CA-5 | Competing rulesets (rules evolve by fitness) | Novel — high priority |
| CA-6 | Relativistic CA (finite information speed) | Novel — high priority |

---

## Architecture Principle

> One module = one responsibility. If you need "and also..." to describe a module, it does too much.

Modules communicate through interfaces. `Rule` never knows what `CellSpace` is — it only receives a neighbor list. This means extending the system (new rule type, new neighborhood, new stepper strategy) never requires touching the core.

See `docs/architecture.md` for the full design rationale.

---

## Dependencies

- `matplotlib >= 3.10.8` — rendering spacetime diagrams

---

*Research notes: `docs/ca.md` · Architecture: `docs/architecture.md` · Research methodology: `docs/guide.md`*
