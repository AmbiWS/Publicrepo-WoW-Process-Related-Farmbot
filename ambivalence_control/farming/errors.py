"""Control-flow signals shared by combat and peaceful maintenance."""


class Cancelled(Exception):
    pass


class Ambush(Exception):
    pass


class InventoryFull(Exception):
    pass


class AreaExit(Exception):
    pass


class TargetCastUnconfirmed(Exception):
    """A dispatched target cast never began; abandon this target, not transport."""

    def __init__(self, guid):
        self.guid = guid
        super().__init__("Каст по цели не начался; возможна преграда.")
