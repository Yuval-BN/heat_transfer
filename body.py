class Body:

    def __init__(self, mass, heat_capacity, temperature):
        self.mass = mass
        self.heat_capacity = heat_capacity
        self.temperature = temperature

    def add_heat(self, heat):
        delta_t = heat / (self.mass * self.heat_capacity)
        self.temperature += delta_t
        return self.temperature

