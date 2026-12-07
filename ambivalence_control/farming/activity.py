"""Detect missing game progress, rather than counting submitted commands."""

import math

IDLE_SECONDS = 3.0
SPELL_RANGE_MARGIN = 5.0


class IdleRestart(Exception):
    def __init__(self, phase, guid=None):
        self.phase, self.guid = phase, guid
        super().__init__(f"{phase}: 3 секунды без прогресса")


def spell_reach(spell):
    return max(3.5, spell.range - SPELL_RANGE_MARGIN)


class ActivityWatch:
    def __init__(self, phase, now, guid=None):
        self.phase, self.guid = phase, guid
        self.last = now
        self.position = None
        self.angle = None
        self.values = None
        self.cast = None
        self.cast_started = now

    def touch(self, now):
        self.last = now

    def check(self, state, now, cast_seconds=0, goal=None):
        p = state["player"]
        target = next((u for u in state["units"] if u["guid"] == self.guid), None)
        values = (
            p["health"],
            p["mana"],
            frozenset(p["auras"]),
            tuple(sorted((i["guid"], i["count"]) for i in state["items"])),
            target["health"] if target else None,
            p["swing"],
            state["loot_rows"],
            state["loot_money"],
        )
        if goal is not None:
            values = None
        if self.values != values:
            self.values = values
            self.touch(now)
        pos = p["position"]
        if self.position is None:
            self.position = pos
        else:
            progress = (
                math.dist(self.position[:2], goal[:2]) - math.dist(pos[:2], goal[:2])
                if goal is not None
                else math.dist(pos, self.position)
            )
            if progress >= 0.25:
                self.position = pos
                self.touch(now)
        if goal is None and (
            self.angle is None
            or abs((p["facing"] - self.angle + math.pi) % (2 * math.pi) - math.pi)
            >= 0.08
        ):
            self.angle = p["facing"]
            self.touch(now)
        sid = p["casting_spell"]
        if sid != self.cast:
            self.cast = sid
            self.cast_started = now
        if sid and sid != 5019 and now - self.cast_started <= cast_seconds + 1:
            self.touch(now)
        if now - self.last >= IDLE_SECONDS:
            raise IdleRestart(self.phase, self.guid)
