class RoundsController:
    def __init__(self, logger):
        self.round = 1
        self.logger = logger

    def next_turn(self):
        if self.round > 8:
            return "END"
        return "AgentA" if self.round % 2 == 1 else "AgentB"

    def advance(self):
        self.logger.log("RoundsController", {"round": self.round}, {})
        self.round += 1


        
