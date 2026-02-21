# goals/response_goals.py

# Goals related to disaster response
RESPONSE_GOALS = {
    "detect_disaster": "Detect disasters using sensors",
    "assess_severity": "Determine how serious the disaster is",
    "alert_authorities": "Notify emergency authorities",
    "monitor_environment": "Continue monitoring the environment"
}

def show_response_goals():
    print("\nResponse Goals:")
    for key, value in RESPONSE_GOALS.items():
        print("-", key, ":", value)
