from src.analyzer import Analyzer
from src.neighborhood.toroidal_neighborhood import ToroidalNeighborhood
from src.cell_space import CellSpace
from src.rule.wolfram_rule import WolframRule
from src.simulation import Simulation
from src.stepper.synchronous_stepper import SynchronousStepper


def main():
    world = CellSpace(5)
    neighborhood = ToroidalNeighborhood(1)
    rule = WolframRule(0)
    stepper = SynchronousStepper()
    simulation = Simulation(world, neighborhood, rule, stepper)
    analyzer = Analyzer()
    generations = 10 

    simulation.step(generations)

    test_living_cells(simulation, analyzer)
    test_compare_generations(simulation, analyzer)
    test_is_stable(simulation, analyzer)
    test_is_periodic(simulation, analyzer)
    test_change_rate(simulation, analyzer)
    test_average_change_rate(simulation, analyzer)
    test_local_entropy(simulation, analyzer)


def test_living_cells(simulation, analyzer):
    for gen in simulation.history:
        print(gen.cells)
        print(analyzer.count_living_cells(gen))

def test_compare_generations(simulation: Simulation, analyzer: Analyzer):
    prev_gen = simulation.history[0]
    next_gen = simulation.history[1]

    result = analyzer.compare_generations(prev_gen, next_gen)

    for key, value in result.items():
        print(key, value)

def test_is_stable(simulation: Simulation, analyzer: Analyzer):
    print(analyzer.is_stable(simulation.history, 2))

def test_is_periodic(simulation: Simulation, analyzer: Analyzer):
    print(analyzer.is_periodic(simulation.history, 1, 1))

def test_change_rate(simulation: Simulation, analyzer: Analyzer):
    print(analyzer.change_rate(simulation.history[1], simulation.history[2]))

def test_average_change_rate(simulation: Simulation, analyzer: Analyzer):
    print(analyzer.average_change_rate(simulation.history))

def test_local_entropy(simulation: Simulation, analyzer: Analyzer):
    print(analyzer.local_entropy(simulation.history[0]))

if __name__ == "__main__":
    main()
