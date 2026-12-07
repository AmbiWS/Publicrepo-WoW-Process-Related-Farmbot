"""Persistent overlay and farming preferences, independent of legacy macros."""

import json
import math
from dataclasses import asdict, dataclass, fields
from pathlib import Path

from ambivalence_control.paths import SETTINGS_PATH

ROTATION_NAMES = {
    "fireball": "Fireball",
    "frostbolt": "Frostbolt",
    "fireblast": "Fire Blast",
    "scorch": "Scorch",
    "arcane_missiles": "Arcane Missiles",
    "frostfire_bolt": "Frostfire Bolt",
    "blizzard": "Blizzard",
    "ice_block": "Ice Block",
    "polymorph": "Polymorph",
    "counterspell": "Counterspell",
    "arcane_explosion": "Arcane Explosion",
    "magic_missile": "Magic Missile",
    "dragonbreath": "Dragon's Breath",
    "cone_of_cold": "Cone of Cold",
    "fire_storm": "Fire Storm",
    "meteor": "Meteor",
    "pyroblast": "Pyroblast",
    "frozen_orb": "Frozen Orb",
    "ice_lance": "Ice Lance",
    "arcane_blast": "Arcane Blast",
    "arcane_brilliance": "Arcane Brilliance",
    "mage_armor": "Mage Armor",
    "molten_armor": "Molten Armor",
    "frost_armor": "Frost Armor",
    "greater_invisibility": "Greater Invisibility",
    "mirror_image": "Mirror Image",
    "blink": "Blink",
    "teleport": "Teleport",
}

# Only offensive spells for the rotation dropdown
ROTATION_ATTACK_SPELLS = {
    "fireball": "Fireball",
    "frostbolt": "Frostbolt",
    "fireblast": "Fire Blast",
    "scorch": "Scorch",
    "arcane_missiles": "Arcane Missiles",
    "frostfire_bolt": "Frostfire Bolt",
    "blizzard": "Blizzard",
    "arcane_explosion": "Arcane Explosion",
    "magic_missile": "Magic Missile",
    "dragonbreath": "Dragon's Breath",
    "cone_of_cold": "Cone of Cold",
    "fire_storm": "Fire Storm",
    "meteor": "Meteor",
    "pyroblast": "Pyroblast",
    "frozen_orb": "Frozen Orb",
    "ice_lance": "Ice Lance",
    "arcane_blast": "Arcane Blast",
}


@dataclass
class FarmSettings:
    radius: float = 150
    regen_hp: float = 80
    regen_mp: float = 80
    rotation: tuple = ("fireball",)
    include_neutral: bool = True
    maintain_buffs: bool = True
    fixed_camera: bool = True
    ignore_above_level: int = 0

    def validate(self):
        for value, low, high in (
            (self.radius, 0.01, 1000),
            (self.regen_hp, 1, 100),
            (self.regen_mp, 1, 100),
        ):
            if (
                isinstance(value, bool)
                or not isinstance(value, (int, float))
                or not math.isfinite(value)
                or not low <= value <= high
            ):
                raise ValueError("Радиус: до 1000 ярдов; пороги HP/MP: от 1 до 100%.")
        if not isinstance(self.ignore_above_level, int) or self.ignore_above_level < 0:
            raise ValueError("Уровень игнорирования должен быть неотрицательным целым.")
        # Rotation can be simple strings or dicts with "spell" and "once" keys
        rotation_list = list(self.rotation)
        if not rotation_list:
            raise ValueError("Выбери хотя бы одно заклинание ротации.")
        spell_names = []
        for entry in rotation_list:
            if isinstance(entry, dict):
                if "spell" not in entry:
                    raise ValueError("Элемент ротации должен содержать ключ 'spell'.")
                spell_names.append(entry["spell"])
            else:
                spell_names.append(entry)
        if any(k not in ROTATION_NAMES for k in spell_names):
            raise ValueError("Некорректное заклинание в ротации.")
        for name in ("include_neutral", "maintain_buffs", "fixed_camera"):
            if not isinstance(getattr(self, name), bool):
                raise ValueError("Некорректный переключатель настроек.")


def load_farm_settings(path=SETTINGS_PATH):
    path = Path(path)
    if not path.exists():
        return FarmSettings()
    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        raise ValueError("Файл настроек должен содержать объект.")
    settings = FarmSettings(
        **{f.name: data[f.name] for f in fields(FarmSettings) if f.name in data}
    )
    settings.validate()
    settings.rotation = tuple(settings.rotation)
    return settings


def save_farm_settings(settings, path=SETTINGS_PATH):
    settings.validate()
    path = Path(path)
    temporary = path.with_suffix(".tmp")
    temporary.write_text(
        json.dumps(asdict(settings), ensure_ascii=False, indent=2), encoding="utf-8"
    )
    temporary.replace(path)
