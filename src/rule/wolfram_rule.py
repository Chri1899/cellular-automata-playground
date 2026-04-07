from src.rule.rule import Rule


class WolframRule(Rule):

    def __init__(self, number):
        self.number = number

    def apply_rule(self, neighbors):
        shift_by = 0

        exponential = 2 ** (len(neighbors) - 1)
        
        for i in neighbors:
            shift_by += i * exponential
            exponential //= 2

        return (self.number >> shift_by) & 1
