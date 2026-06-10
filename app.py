import tkinter as tk
from tkinter import font as tkfont


class Calculator(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.resizable(False, False)
        self.configure(bg="#1e1e2e")

        self._expression = ""
        self._display_var = tk.StringVar(value="0")

        self._build_ui()

    # ------------------------------------------------------------------ #
    #  UI Construction
    # ------------------------------------------------------------------ #
    def _build_ui(self):
        display_font = tkfont.Font(family="Helvetica", size=32, weight="bold")
        btn_font     = tkfont.Font(family="Helvetica", size=18)

        # ── Display ──────────────────────────────────────────────────── #
        display_frame = tk.Frame(self, bg="#1e1e2e", padx=10, pady=10)
        display_frame.grid(row=0, column=0, columnspan=4, sticky="ew")

        self._label = tk.Label(
            display_frame,
            textvariable=self._display_var,
            font=display_font,
            bg="#1e1e2e",
            fg="#cdd6f4",
            anchor="e",
            width=14,
            padx=8,
        )
        self._label.pack(fill="x")

        # ── Button layout ─────────────────────────────────────────────── #
        # (label, row, col, colspan, style)
        BUTTONS = [
            # Row 1
            ("C",   1, 0, 1, "fn"),
            ("±",   1, 1, 1, "fn"),
            ("%",   1, 2, 1, "fn"),
            ("÷",   1, 3, 1, "op"),
            # Row 2
            ("7",   2, 0, 1, "num"),
            ("8",   2, 1, 1, "num"),
            ("9",   2, 2, 1, "num"),
            ("×",   2, 3, 1, "op"),
            # Row 3
            ("4",   3, 0, 1, "num"),
            ("5",   3, 1, 1, "num"),
            ("6",   3, 2, 1, "num"),
            ("−",   3, 3, 1, "op"),
            # Row 4
            ("1",   4, 0, 1, "num"),
            ("2",   4, 1, 1, "num"),
            ("3",   4, 2, 1, "num"),
            ("+",   4, 3, 1, "op"),
            # Row 5
            ("0",   5, 0, 2, "num"),
            (".",   5, 2, 1, "num"),
            ("=",   5, 3, 1, "eq"),
        ]

        COLORS = {
            "num": {"bg": "#313244", "fg": "#cdd6f4", "active": "#45475a"},
            "op":  {"bg": "#fab387", "fg": "#1e1e2e", "active": "#f9e2af"},
            "fn":  {"bg": "#585b70", "fg": "#cdd6f4", "active": "#6c7086"},
            "eq":  {"bg": "#a6e3a1", "fg": "#1e1e2e", "active": "#94e2d5"},
        }

        for (label, row, col, span, style) in BUTTONS:
            c = COLORS[style]
            btn = tk.Button(
                self,
                text=label,
                font=btn_font,
                bg=c["bg"],
                fg=c["fg"],
                activebackground=c["active"],
                activeforeground=c["fg"],
                relief="flat",
                cursor="hand2",
                width=4 if span == 1 else 9,
                height=2,
                command=lambda lbl=label: self._on_press(lbl),
            )
            btn.grid(row=row, column=col, columnspan=span,
                     padx=4, pady=4, sticky="nsew")

        # Keyboard bindings
        self.bind("<Key>", self._on_key)

    # ------------------------------------------------------------------ #
    #  Logic
    # ------------------------------------------------------------------ #
    def _on_press(self, label: str):
        if label == "C":
            self._expression = ""
            self._display_var.set("0")

        elif label == "±":
            try:
                val = float(self._expression) * -1
                self._expression = str(int(val) if val == int(val) else val)
                self._display_var.set(self._expression)
            except Exception:
                pass

        elif label == "%":
            try:
                val = float(self._expression) / 100
                self._expression = str(int(val) if val == int(val) else val)
                self._display_var.set(self._expression)
            except Exception:
                pass

        elif label == "=":
            self._evaluate()

        else:
            # Map display symbols to Python operators
            sym_map = {"÷": "/", "×": "*", "−": "-"}
            char = sym_map.get(label, label)
            self._expression += char
            self._display_var.set(self._expression)

    def _evaluate(self):
        try:
            result = eval(self._expression)          # safe: only digits & ops
            result = int(result) if result == int(result) else round(result, 10)
            self._expression = str(result)
            self._display_var.set(self._expression)
        except ZeroDivisionError:
            self._display_var.set("Error: ÷0")
            self._expression = ""
        except Exception:
            self._display_var.set("Error")
            self._expression = ""

    def _on_key(self, event):
        key = event.char
        if key in "0123456789.+-*/":
            self._on_press(key)
        elif key in ("\r", "\n"):
            self._evaluate()
        elif event.keysym == "BackSpace":
            self._expression = self._expression[:-1]
            self._display_var.set(self._expression or "0")
        elif key.lower() == "c":
            self._on_press("C")


if __name__ == "__main__":
    app = Calculator()
    app.mainloop()