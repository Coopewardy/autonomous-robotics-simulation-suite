class Arena:
    def __init__(self, width, height):
        self.width = width
        self.height = height
        self.grid = [["." for _ in range(width)] for _ in range(height)]
        self.robots = []

    def place_robot(self, robot):
        self.robots.append(robot)

    def get_sensor_data(self, robot):
        return {"position": (robot.x, robot.y)}

    def update(self, robot, action):
        dx, dy = {"UP": (0, -1), "DOWN": (0, 1), "LEFT": (-1, 0), "RIGHT": (1, 0)}.get(action, (0, 0))
        robot.x = max(0, min(self.width - 1, robot.x + dx))
        robot.y = max(0, min(self.height - 1, robot.y + dy))

    def render(self):
        display = [["." for _ in range(self.width)] for _ in range(self.height)]
        for r in self.robots:
            display[r.y][r.x] = "R"
        print("\n".join("".join(row) for row in display))
        print("-" * self.width)
