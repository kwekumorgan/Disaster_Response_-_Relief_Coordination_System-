# fsm_agent.py

import time
import random

class DisasterAgent:

    def __init__(self):
        self.state = "IDLE"
        self.disaster = None
        self.severity = None
        self.goals = []
        self.resources = []
        self.log_file = open("disaster_log.txt", "w")

    # FSM State 1
    def idle(self):
        print("\n[STATE] IDLE - Agent on standby...")
        self.log("\n[STATE] IDLE - Agent on standby...")
        time.sleep(2)
        print("System activated. Starting environmental scan.")
        self.log("System activated. Starting environmental scan.")
        self.state = "SENSORING"

    # FSM State 2
    def sensoring(self):
        print("\n[STATE] SENSORING - Scanning for disasters...")
        self.log("\n[STATE] SENSORING - Scanning for disasters...")
        disaster, severity = self.get_sensor_data()
        msg = f"Sensor Report: {disaster} | Severity: {severity}"
        print(msg)
        self.log(msg)

        if disaster != "NO_DISASTER":
            self.disaster = disaster
            self.severity = severity
            self.state = "ASSESSING"
        else:
            print("No disasters detected.")
            self.log("No disasters detected.")
            self.state = "IDLE"

    # FSM State 3
    def assessing(self):
        print("\n[STATE] ASSESSING - Evaluating severity...")
        self.log("\n[STATE] ASSESSING - Evaluating severity...")
        msg = f"Disaster: {self.disaster} | Severity: {self.severity}"
        print(msg)
        self.log(msg)

        # Decision making based on severity
        if self.severity >= 7:
            print("CRITICAL severity - Full response required")
            self.log("CRITICAL severity - Full response required")
            self.goals = ["rescue_victims", "provide_medical_aid", "secure_area"]
            self.state = "COORDINATING"
        elif self.severity >= 4:
            print("MODERATE severity - Focused response")
            self.log("MODERATE severity - Focused response")
            self.goals = ["rescue_victims", "provide_aid"]
            self.state = "COORDINATING"
        else:
            print("LOW severity - Assessment only")
            self.log("LOW severity - Assessment only")
            self.goals = ["assess_damage"]
            self.state = "COORDINATING"

    # FSM State 4
    def coordinating(self):
        print("\n[STATE] COORDINATING - Planning response...")
        self.log("\n[STATE] COORDINATING - Planning response...")
        msg = f"Goals Created: {len(self.goals)}"
        print(msg)
        self.log(msg)

        # Allocate resources
        self.resources = []
        if "rescue" in str(self.goals):
            self.resources.append("Rescue Team")
        if "medical" in str(self.goals):
            self.resources.append("Medical Unit")
        if "secure" in str(self.goals) or "assess" in str(self.goals):
            self.resources.append("Security Personnel")

        msg = f"Resources Allocated: {', '.join(self.resources)}"
        print(msg)
        self.log(msg)
        self.state = "RESCUING"

    # FSM State 5
    def rescuing(self):
        print("\n[STATE] RESCUING - Executing operations...")
        self.log("\n[STATE] RESCUING - Executing operations...")
        
        for i, goal in enumerate(self.goals, 1):
            msg = f"[{i}/{len(self.goals)}] Executing: {goal}"
            print(msg)
            self.log(msg)
            time.sleep(2)
            msg = f"Completed: {goal}"
            print(msg)
            self.log(msg)

        print("Mission completed successfully!")
        self.log("Mission completed successfully!")
        print("Returning to SENSORING state.")
        self.log("Returning to SENSORING state.")
        self.state = "SENSORING"

    # Helper method for logging
    def log(self, message):
        """Write message to log file."""
        self.log_file.write(message + "\n")
        self.log_file.flush()

    # Helper method
    def get_sensor_data(self):
        if random.random() < 0.8:
            disasters = ["fire", "flood", "earthquake", "storm"]
            disaster = random.choice(disasters)
            severity = random.randint(1, 10)
            return disaster, severity
        else:
            return "NO_DISASTER", 0

    # FSM Controller Loop
    def run(self):
        try:
            while True:
                if self.state == "IDLE":
                    self.idle()
                elif self.state == "SENSORING":
                    self.sensoring()
                elif self.state == "ASSESSING":
                    self.assessing()
                elif self.state == "COORDINATING":
                    self.coordinating()
                elif self.state == "RESCUING":
                    self.rescuing()

                time.sleep(1)
        except KeyboardInterrupt:
            print("\n\nSystem shutdown")
            self.log("\n\nSystem shutdown")
            self.log_file.close()
            print("Log saved to disaster_log.txt")


if __name__ == "__main__":
    agent = DisasterAgent()
    agent.run()