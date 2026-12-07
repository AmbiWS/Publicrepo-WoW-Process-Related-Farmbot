"""Shared overlay palette and DPI-aware widget styling."""

from tkinter import PhotoImage, ttk
from tkinter import font as tkfont

BG = "#252628"


def configure_style(root):
    root.configure(bg=BG)
    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure(".", font=("Segoe UI", 10), background=BG, foreground="#e4e4e4")
    style.configure("Overlay.TFrame", background=BG)
    style.configure("Overlay.TLabel", background=BG, foreground="#d4d4d4")
    style.configure(
        "Title.TLabel",
        background=BG,
        foreground="#ffffff",
        font=("Segoe UI", 11, "bold"),
    )
    style.configure(
        "Muted.TLabel", background=BG, foreground="#aaaaad", font=("Segoe UI", 8)
    )
    style.configure(
        "State.TLabel",
        background=BG,
        foreground="#eeeeee",
        font=("Segoe UI", 11),
        padding=(0, 0, 0, 0),
    )
    style.configure(
        "Primary.TButton",
        background="#55575b",
        foreground="white",
        borderwidth=0,
        font=("Segoe UI", 10, "bold"),
    )
    style.map("Primary.TButton", background=[("active", "#66686c")])
    style.configure(
        "Quiet.TButton",
        background="#303134",
        foreground="#c8c8cc",
        borderwidth=0,
        padding=(6, 4),
    )
    style.map("Quiet.TButton", background=[("active", "#45464a")])
    style.configure(
        "Overlay.TEntry",
        fieldbackground="#393a3e",
        foreground="#eeeeee",
        borderwidth=0,
        padding=(4, 2),
        font=("Segoe UI", 10),
    )
    style.configure(
        "Overlay.TCombobox",
        fieldbackground="#393a3e",
        background="#393a3e",
        foreground="#dddddd",
        borderwidth=0,
        padding=4,
    )
    style.map(
        "Overlay.TCombobox",
        fieldbackground=[("readonly", "#393a3e")],
        foreground=[("readonly", "#dddddd")],
    )
    # Give the indicator the same line box as the text, with a capital-sized square.
    option_font = tkfont.Font(root=root, font=("Segoe UI", 10))
    line_height = option_font.metrics("linespace")
    square = max(9, round(option_font.metrics("ascent") * 0.72)) + 2
    top = (line_height - square) // 2
    indicators = []
    for selected in (False, True):
        icon = PhotoImage(master=root, width=square + 8, height=line_height)
        icon.put("#a8a8ad", to=(0, top, square, top + square))
        icon.put(
            "#c9c9ce" if selected else BG, to=(1, top + 1, square - 1, top + square - 1)
        )
        if selected:
            points = ((2, square // 2), (square // 2 - 1, square - 3), (square - 3, 2))
            for (x0, y0), (x1, y1) in zip(points, points[1:]):
                steps = max(abs(x1 - x0), abs(y1 - y0))
                for step in range(steps + 1):
                    x = round(x0 + (x1 - x0) * step / steps)
                    y = top + round(y0 + (y1 - y0) * step / steps)
                    icon.put(BG, to=(x, y, x + 1, y + 2))
        indicators.append(icon)
    root._option_indicators = indicators
    style.element_create(
        "Overlay.indicator", "image", indicators[0], ("selected", indicators[1])
    )
    style.layout(
        "Overlay.TCheckbutton",
        [
            (
                "Checkbutton.padding",
                {
                    "sticky": "nswe",
                    "children": [
                        ("Overlay.indicator", {"side": "left", "sticky": "w"}),
                        ("Checkbutton.label", {"side": "left", "sticky": "nswe"}),
                    ],
                },
            )
        ],
    )
    style.configure(
        "Overlay.TCheckbutton",
        background=BG,
        foreground="#d4d4d4",
        font=("Segoe UI", 10),
        padding=(2, 0, 0, 0),
    )
    style.map("Overlay.TCheckbutton", background=[("active", BG)])
    root.option_add("*TCombobox*Listbox.background", "#393a3e")
    root.option_add("*TCombobox*Listbox.foreground", "#eeeeee")
