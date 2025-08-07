from simulation.environment.arena import Arena
from simulation.robots.wheeled import WheeledRobot
from ai.agents.simple_ai import SimpleAIAgent

def main():
    arena = Arena(width=10, height=10)
    robot = WheeledRobot("Robo1", x=5, y=5)
    ai = SimpleAIAgent()
    arena.place_robot(robot)

    for step in range(50):
        sensors = arena.get_sensor_data(robot)
        action = ai.decide(sensors)
        arena.update(robot, action)
        arena.render()

if __name__ == "__main__":
    main()
