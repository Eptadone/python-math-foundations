import math



class Projectile:
    def __init__(self, v0: float, angle_deg: float, g: float = 9.81):
        self.v0 = v0
        self.angle_rad = math.radians(angle_deg)  # Convert angle to radians
        self.g = g


    def time_of_flight(self) -> float:
        return (2 * self.v0 * math.sin(self.angle_rad)) / self.g 

    def max_height(self) -> float:
        vy0 = self.v0 * math.sin(self.angle_rad)
        return (vy0 ** 2) / (2 * self.g)

    def horizontal_range(self) -> float:
        return (self.v0 ** 2 * math.sin(2 * self.angle_rad)) / self.g


p1 = Projectile(v0=25.0, angle_deg=30.0)
p2 = Projectile(v0=25.0, angle_deg=45.0)    
print(f"P1 Range: {p1.horizontal_range():.2f} m")
print(f"P2 Range: {p2.horizontal_range():.2f} m")