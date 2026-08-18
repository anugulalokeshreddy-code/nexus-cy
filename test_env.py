from CybORG import CybORG
from CybORG.Simulator.Scenarios import EnterpriseScenarioGenerator
from CybORG.Agents import SleepAgent

sg = EnterpriseScenarioGenerator()
cyborg = CybORG(sg, "sim", agents={"Red": SleepAgent()})

cyborg.reset()

print("✅ Environment created successfully")

obs = cyborg.get_observation("Blue")
print("Observation type:", type(obs))

action_space = cyborg.get_action_space("Blue")
print("Action space loaded.")

print("Everything is working!")