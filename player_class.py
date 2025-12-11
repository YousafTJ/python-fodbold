class FootballPlayer:
    def __init__(self, name, number, goals=0, assists=0, matches=None):
        self.name = name
        self.number = number
        self.goals = goals
        self.assists = assists
        self.matches = matches if matches is not None else []

    def add_match(self, goals, minute):
        # Tilføj kampdata som liste [goals, minute]
        self.matches.append([goals, minute])

    def __repr__(self):
        return f"{self.name} (#{self.number})"
