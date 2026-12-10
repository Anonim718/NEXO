from nexo_arm.core import ArmSim
import pytest

def ready():
    sim = ArmSim()
    assert sim.execute({"action": "distance", "cm": 100})["ok"]
    assert sim.execute({"action": "reset"})["ok"]
    return sim

def move(sim, axis=0, angle=45):
    return sim.execute({"action": "move", "axis": axis, "angle": angle})

def test_boot():
    sim = ArmSim()
    assert sim.status()["locked"]
    assert not sim.status()["physical_outputs"]
    assert not sim.execute({"action": "reset"})["ok"]
    assert not move(sim)["ok"]

def test_valid():
    sim = ready()
    assert move(sim, 4, 65)["positions"] == [90,90,90,90,65]

@pytest.mark.parametrize("axis", [-1,5,True,"0"])
def test_axis(axis):
    assert not move(ready(), axis)["ok"]

@pytest.mark.parametrize("angle", [-1,181,True,"45",float("nan"),float("inf"),10**400])
def test_angle(angle):
    assert not move(ready(), angle=angle)["ok"]

@pytest.mark.parametrize("cm", [-1,True,float("nan"),float("inf"),10**400])
def test_invalid_sensor(cm):
    sim = ready()
    assert not sim.execute({"action":"distance","cm":cm})["ok"]
    assert sim.status()["locked"]
    assert sim.status()["distance_cm"] is None
    assert not sim.execute({"action":"reset"})["ok"]

def test_obstacle_latches():
    sim = ready()
    sim.execute({"action":"distance","cm":10})
    assert not move(sim)["ok"]
    sim.execute({"action":"distance","cm":100})
    assert not move(sim)["ok"]
    assert sim.execute({"action":"reset"})["ok"]

def test_stop_and_snapshot():
    sim = ready()
    snap = sim.execute({"action":"stop"})
    snap["positions"][0] = 0
    assert sim.status()["positions"][0] == 90
    assert not move(sim)["ok"]

@pytest.mark.parametrize("cmd", [None,[],{},{"action":"unknown"},{"action":"reset","extra":1}])
def test_bad_command(cmd):
    assert not ArmSim().execute(cmd)["ok"]
