from graphviz import Digraph

g = Digraph()

g.edge("UserInput", "RoundsController")
g.edge("RoundsController", "AgentA")
g.edge("RoundsController", "AgentB")
g.edge("AgentA", "Memory")
g.edge("AgentB", "Memory")
g.edge("Memory", "RoundsController")
g.edge("Memory", "Judge")

g.render("dag", format="png")
