# goals/rescue_goals.py

# Goals related to rescuing victims
RESCUE_GOALS = {
    "locate_victims": "Find victims in disaster zones",
    "send_rescue_team": "Deploy rescue team to the location",
    "evacuate_victims": "Move victims to safe areas"
}

def show_rescue_goals():
    print("\nRescue Goals:")
    for key, value in RESCUE_GOALS.items():
        print("-", key, ":", value)
