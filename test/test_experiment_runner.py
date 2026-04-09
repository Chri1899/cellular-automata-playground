from src.cell_space import CellSpace
from src.neighborhood.toroidal_neighborhood import ToroidalNeighborhood
from src.experiment_runner import ExperimentRunner
from src.stepper.synchronous_stepper import SynchronousStepper
from src.analyzer import Analyzer
from src.rule.wolfram_rule import WolframRule


def main():
    first_gen = CellSpace(10)
    neighborhood = ToroidalNeighborhood(1)
    stepper = SynchronousStepper()
    analyzer = Analyzer()

    rules = list()

    for i in range(256):
        rules.append(WolframRule(i))

    generations = 100

    experiment_runner = ExperimentRunner(first_gen, neighborhood, stepper, generations, analyzer)

    result = experiment_runner.run_experiment(rules)

    for k , v in result.items():
        print("======================================")
        print(f"       --- Rule: {k} ---             ")
        print("======================================")

        for key, value in v.items():
            print(f"{key} : {value}")


if __name__ == "__main__":
    main()
