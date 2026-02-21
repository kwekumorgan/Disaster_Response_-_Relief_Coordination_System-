# run_lab3.py

from goals.rescue_goals import show_rescue_goals
from goals.response_goals import show_response_goals
from fsm_agent import DisasterAgent

# Print goals
show_rescue_goals()
show_response_goals()

# Start agent
agent = DisasterAgent()
agent.run()
