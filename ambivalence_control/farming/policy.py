"""Pure decisions about attackers and resource recovery."""

RECOVERY_THRESHOLD = 0.80


def attacker(state):
    candidates = [
        u
        for u in state["units"]
        if u["health"] > 0
        and u["defendable"]
        and u["attacking"] == state["player"]["guid"]
    ]
    return min(candidates, key=lambda u: (u["distance"], u["guid"]), default=None)


def needs_recovery(
    player, hp_threshold=RECOVERY_THRESHOLD, mp_threshold=RECOVERY_THRESHOLD
):
    return player["hp_fraction"] < hp_threshold or player["mp_fraction"] < mp_threshold
