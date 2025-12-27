class JudgeNode:
    def __init__(self, logger):
        self.logger = logger

    def __call__(self, memory):
        turns = memory["turns"]

        a_score = sum("risk" in t["text"].lower() for t in turns)
        b_score = sum("freedom" in t["text"].lower() for t in turns)

        winner = "Scientist" if a_score >= b_score else "Philosopher"

        verdict = {
            "summary": "A structured debate with alternating perspectives.",
            "winner": winner,
            "reason": "Risk-based vs freedom-based argument strength comparison."
        }

        self.logger.log("JudgeNode", memory, verdict)

        return verdict
