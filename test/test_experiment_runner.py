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

    test_run_experiment_cli(experiment_runner, result)
    test_export_csv(experiment_runner, result)

    
def test_run_experiment_cli(experiment_runner: ExperimentRunner, result: dict):
    for k , v in result.items():
        print("======================================")
        print(f"       --- Rule: {k} ---             ")
        print("======================================")

        for key, value in v.items():
            print(f"{key} : {value}")

def test_export_csv(experiment_runner: ExperimentRunner, result: dict):
    experiment_runner.export_csv(result, "output/data/test.csv")

if __name__ == "__main__":
    main()
