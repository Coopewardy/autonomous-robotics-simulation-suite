from simulation.environment.arena import Arena
from simulation.robots.wheeled import WheeledRobot

def test_robot_placement():
    arena = Arena(5, 5)
    robot = WheeledRobot("TestBot")
    arena.place_robot(robot)
    assert robot in arena.robots
