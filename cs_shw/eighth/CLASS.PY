class Taxi:
    def __init__(self, driver, on_duty, num_passengers, location):
        self.driver = driver              # State
        self.on_duty = on_duty            # State
        self.num_passengers = num_passengers  # State
        self.location = location          # State

    # Behavior methods
    def pick_up(self, num_passengers):
        if self.on_duty:
            self.num_passengers += num_passengers
            print(self.driver + " picked up " + str(num_passengers) + " passengers.")
        else:
            print("Taxi is off duty and cannot pick up passengers.")

    def drop_off(self):
        if self.on_duty and self.num_passengers > 0:
            print(self.driver + " dropped off " + str(self.num_passengers) + " passengers.")
            self.num_passengers = 0
        else:
            print("No passengers to drop off.")

    def go_on_duty(self):
        self.on_duty = True
        print(self.driver + " is now on duty.")

    def go_off_duty(self):
        self.on_duty = False
        print(self.driver + " is now off duty.")

    def get_driver(self):
        return self.driver

    def set_driver(self, driver):
        self.driver = driver
        print("Driver set to " + self.driver)

    def get_num_passengers(self):
        return self.num_passengers
taxi1 = Taxi("John Doe", True, 0, "Downtown")  # Identity and initial state

taxi1.pick_up(3)      # Behavior: John picks up 3 passengers
taxi1.drop_off()      # Behavior: John drops off all passengers
taxi1.go_off_duty()    # Behavior: John goes off duty
taxi1.set_driver("Jane Smith")  # Behavior: Change driver to Jane

