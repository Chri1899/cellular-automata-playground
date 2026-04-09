from src.analyzer import Analyzer
from src.cell_space import CellSpace
from src.neighborhood.neighborhood import Neighborhood
from src.simulation import Simulation
from src.stepper.stepper import Stepper

import csv


class ExperimentRunner():

    def __init__(self, first_generation: CellSpace, neighborhood: Neighborhood, stepper: Stepper, generations, analyzer: Analyzer):
        self.first_generation = first_generation
        self.neighborhood = neighborhood
        self.stepper = stepper
        self.analyzer = analyzer
        self.generations = generations

    def run_experiment(self, rules: list):
        result = dict() 

        for i, rule in enumerate(rules):
            rule_result = dict()

            simulation = Simulation(self.first_generation, self.neighborhood, rule, self.stepper)
            simulation.step(self.generations)

            rule_result["stability"] = self.analyzer.is_stable(simulation.history, 10)
            rule_result["periodicity"] = self.analyzer.is_periodic(simulation.history, 1, 10)

            result[i] = rule_result
             
        return result

    def export_csv(self, result: dict, filepath: str | None = None):
        if not filepath:
            filepath = "output/data/temp.csv"

        with open(filepath, "w", newline="") as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=["rule", "stability", "periodicity"])
            writer.writeheader()

            for rule_index, rule_result in result.items():
                writer.writerow({
                    "rule": rule_index,
                    **rule_result
                    })
                
