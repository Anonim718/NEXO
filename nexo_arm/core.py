"""Deterministic in-memory arm simulator; no physical output."""
from dataclasses import dataclass, field
import math

def finite(value):
    if type(value) not in (int, float):
        return False
    try:
        return math.isfinite(value)
    except OverflowError:
        return False

@dataclass
class ArmSim:
    _positions: list[float] = field(default_factory=lambda: [90.0] * 5, init=False)
    _distance: float | None = field(default=None, init=False)
    _locked: bool = field(default=True, init=False)

    def status(self):
        return {"ok": True, "simulation": True, "physical_outputs": False,
                "positions": self._positions.copy(), "distance_cm": self._distance,
                "locked": self._locked}

    def execute(self, command):
        if not isinstance(command, dict):
            return self.reject("invalid_command")
        action = command.get("action")
        if action == "status" and set(command) == {"action"}:
            return self.status()
        if action == "stop":
            self._locked = True
            return self.status()
        if action == "distance":
            cm = command.get("cm")
            if set(command) != {"action", "cm"} or not finite(cm) or not 0 <= cm <= 10000:
                self._distance = None
                self._locked = True
                return self.reject("invalid_sensor")
            self._distance = float(cm)
            if cm < 20:
                self._locked = True
            return self.status()
        if action == "reset" and set(command) == {"action"}:
            if self._distance is None or self._distance < 20:
                return self.reject("sensor_not_clear")
            self._locked = False
            return self.status()
        if action == "move" and set(command) == {"action", "axis", "angle"}:
            axis, angle = command["axis"], command["angle"]
            if type(axis) is not int or not 0 <= axis < 5:
                return self.reject("invalid_axis")
            if not finite(angle) or not 0 <= angle <= 180:
                return self.reject("invalid_angle")
            if self._locked or self._distance is None or self._distance < 20:
                return self.reject("locked")
            self._positions[axis] = float(angle)
            return self.status()
        return self.reject("invalid_command")

    def reject(self, reason):
        return {**self.status(), "ok": False, "error": reason}
