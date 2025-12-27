class AgentNode:
    def __init__(self, name, persona, llm, logger):
        self.name = name
        self.persona = persona
        self.llm = llm
        self.logger = logger

    def __call__(self, state, memory_slice):
        prompt = f"""
You are {self.name}.
Persona: {self.persona}

Debate topic: {state['topic']}
Relevant context: {memory_slice}

Rules:
- Provide ONE clear argument.
- Do NOT repeat earlier ideas.
- Stay coherent and on-topic.
"""

        response = self.llm(prompt)

        self.logger.log(self.name, {"prompt": prompt}, {"response": response})

        return response
