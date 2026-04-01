import random

class HospitalEnv:
    def __init__(self):
        self.reset()

    def reset(self):
        self.time = 0
        self.doctors = [None, None]  # 2 doctors
        self.patients = self.generate_patients()
        return self.state()

    def generate_patients(self):
        patients = []
        for i in range(5):
            patients.append({
                "id": i,
                "severity": random.choice(["normal", "urgent", "emergency"]),
                "wait_time": 0
            })
        return patients

    def state(self):
        return {
            "patients": self.patients,
            "doctors": self.doctors
        }

    def step(self, action):
        reward = 0

        # increase waiting time
        for p in self.patients:
            p["wait_time"] += 1

        # assign doctor
        if action < len(self.patients):
            patient = self.patients.pop(action)

            if patient["severity"] == "emergency":
                reward += 20
            elif patient["severity"] == "urgent":
                reward += 10
            else:
                reward += 5

            reward -= patient["wait_time"]  # penalty for delay

        # new patient arrives
        if random.random() < 0.5:
            self.patients.append({
                "id": random.randint(100, 999),
                "severity": random.choice(["normal", "urgent", "emergency"]),
                "wait_time": 0
            })

        self.time += 1
        done = self.time > 20

        return self.state(), reward, done