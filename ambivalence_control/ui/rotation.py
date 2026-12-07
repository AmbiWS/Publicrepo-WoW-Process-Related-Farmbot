"""Rotation editor; each row owns its widgets and selected spell family."""

import tkinter as tk
from dataclasses import dataclass, field
from tkinter import ttk

from ambivalence_control.config.settings import ROTATION_ATTACK_SPELLS

EMPTY_SPELL = "—"


@dataclass
class RotationRow:
    frame: ttk.Frame
    value: tk.StringVar
    number: ttk.Label
    choice: ttk.Combobox
    remove: ttk.Button
    once_var: tk.BooleanVar = field(default_factory=lambda: tk.BooleanVar(value=False))
    once_check: ttk.Checkbutton = None  # type: ignore


class RotationEditor(ttk.Frame):
    def __init__(self, master, families, on_change, learned_families=None):
        super().__init__(master, style="Overlay.TFrame")
        self.on_change = on_change
        self.rows: list[RotationRow] = []
        # If learned_families is provided, use only those; otherwise use all attack spells as fallback
        if learned_families is not None:
            self.label_to_key = {label: key for key, label in learned_families.items()}
            self.choices = tuple(learned_families.values())
            # learned_keys is the set of spell family keys that are learned
            learned_keys = set(learned_families.keys())
        else:
            # Before MageBook loads, use all attack spells as fallback for display
            self.label_to_key = {label: key for key, label in ROTATION_ATTACK_SPELLS.items()}
            self.choices = tuple(ROTATION_ATTACK_SPELLS.values())
            # Accept all saved families as valid — will be filtered by set_catalog() later
            learned_keys = set(ROTATION_ATTACK_SPELLS.keys())

        for family in families:
            # Support dict format {"spell": name, "once": bool}
            if isinstance(family, dict):
                spell_key = family["spell"]
                # Only add the row if the spell is in our catalog
                if spell_key in learned_keys:
                    # Get the label for this spell key
                    label = next((label for label, key in self.label_to_key.items() if key == spell_key), ROTATION_ATTACK_SPELLS.get(spell_key, EMPTY_SPELL))
                    self.add_row(
                        label,
                        once=bool(family.get("once", False)),
                        notify=False,
                    )
            else:
                # Only add the row if the spell is in our catalog
                if family in learned_keys:
                    # Get the label for this spell key
                    label = next((label for label, key in self.label_to_key.items() if key == family), ROTATION_ATTACK_SPELLS.get(family, EMPTY_SPELL))
                    self.add_row(label, notify=False)

    def add_row(self, text=EMPTY_SPELL, notify=True, once=False):
        first = not self.rows
        value = tk.StringVar(master=self, value=text)
        once_var = tk.BooleanVar(value=once)
        frame = ttk.Frame(self, style="Overlay.TFrame")
        frame.pack(fill="x", pady=2)
        number = ttk.Label(frame, text=f"{len(self.rows) + 1}.", style="Muted.TLabel")
        number.pack(side="left", padx=(0, 8))
        choice = ttk.Combobox(
            frame,
            textvariable=value,
            values=self.choices if first else (EMPTY_SPELL, *self.choices),
            state="readonly",
            style="Overlay.TCombobox",
            width=22,
        )
        choice.pack(side="left", fill="x", expand=True)
        once_check = ttk.Checkbutton(
            frame,
            text="1 раз",
            variable=once_var,
            style="Overlay.TCheckbutton",
        )
        once_check.pack(side="right", padx=(4, 4))
        remove = ttk.Button(
            frame,
            text="−",
            width=3,
            state="disabled" if first else "normal",
            command=lambda: self.remove_row(row),
            style="Quiet.TButton",
        )
        remove.pack(side="right", padx=(6, 0))
        row = RotationRow(frame, value, number, choice, remove, once_var, once_check)
        self.rows.append(row)
        value.trace_add("write", self.on_change)
        once_var.trace_add("write", self.on_change)
        if notify:
            self.on_change()

    def remove_row(self, row):
        if not self.rows or row is self.rows[0] or row not in self.rows:
            return
        row.frame.destroy()
        self.rows.remove(row)
        for index, remaining in enumerate(self.rows, 1):
            remaining.number.configure(text=f"{index}.")
        self.on_change()

    def families(self):
        """Return rotation entries: strings or dicts with "spell" and "once" keys."""
        result = []
        for row in self.rows:
            key = self.label_to_key.get(row.value.get(), "unknown")
            if key == "unknown":
                continue
            if row.once_var.get():
                result.append({"spell": key, "once": True})
            else:
                result.append(key)
        return tuple(result)

    def set_catalog(self, labels):
        # Display labels include ranks, but persistence uses stable spell families.
        # Capture the families before replacing the old label-to-key mapping.
        learned_keys = set(labels.keys())
        keys = [self.label_to_key.get(row.value.get()) for row in self.rows]

        # Remove rows for spells that are not in the learned catalog
        rows_to_remove = []
        rows_to_keep = []
        for row, key in zip(self.rows, keys):
            if key is None or key in learned_keys:
                rows_to_keep.append((row, key))
            else:
                rows_to_remove.append(row)

        for row in rows_to_remove:
            row.frame.destroy()
            self.rows.remove(row)

        # Renumber remaining rows
        for index, row in enumerate(self.rows, 1):
            row.number.configure(text=f"{index}.")

        # Update label-to-key mapping and choices
        self.label_to_key = {label: key for key, label in labels.items()}
        self.choices = tuple(labels.values())

        # Update ALL rows' combobox values, not just the ones we kept
        for index, row in enumerate(self.rows):
            row.choice.configure(
                values=self.choices if index == 0 else (EMPTY_SPELL, *self.choices)
            )
            # If the previously selected spell is no longer in the learned catalog, clear it
            key = keys[index] if index < len(keys) else None
            row.value.set(
                labels.get(key, EMPTY_SPELL)
                if key
                else EMPTY_SPELL
            )
