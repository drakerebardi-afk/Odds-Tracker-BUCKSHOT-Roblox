
import tkinter as tk
from tkinter import ttk

class OddsTracker:
    def __init__(self, root):
        self.root = root
        root.title("Probability Tracker")
        root.geometry("520x500")
        root.configure(bg="#202225")

        self.live = tk.IntVar(value=4)
        self.blank = tk.IntVar(value=4)

        style = ttk.Style()
        try:
            style.theme_use("clam")
        except:
            pass

        title = tk.Label(root, text="Probability Tracker", font=("Segoe UI", 18, "bold"),
                         bg="#202225", fg="white")
        title.pack(pady=10)

        top = tk.Frame(root, bg="#202225")
        top.pack()

        tk.Label(top, text="Live", bg="#202225", fg="white").grid(row=0, column=0, padx=5)
        tk.Entry(top, textvariable=self.live, width=8).grid(row=0, column=1)

        tk.Label(top, text="Blank", bg="#202225", fg="white").grid(row=0, column=2, padx=5)
        tk.Entry(top, textvariable=self.blank, width=8).grid(row=0, column=3)

        ttk.Button(top, text="Update", command=self.update).grid(row=0, column=4, padx=5)

        btns = tk.Frame(root, bg="#202225")
        btns.pack(pady=10)

        ttk.Button(btns, text="Live Fired", command=self.live_fired).grid(row=0, column=0, padx=5)
        ttk.Button(btns, text="Blank Fired", command=self.blank_fired).grid(row=0, column=1, padx=5)
        ttk.Button(btns, text="Reset", command=self.reset).grid(row=0, column=2, padx=5)

        self.remaining = tk.Label(root, bg="#202225", fg="white", font=("Segoe UI", 11))
        self.remaining.pack(pady=5)

        self.odds = tk.Label(root, bg="#202225", fg="white", font=("Segoe UI", 11))
        self.odds.pack(pady=5)

        self.likelihood = tk.Label(root, bg="#202225", fg="#7ee787",
                                   font=("Segoe UI", 14, "bold"))
        self.likelihood.pack(pady=10)

        tk.Label(root, text="History", bg="#202225", fg="white").pack()
        self.history = tk.Listbox(root, height=12, width=50)
        self.history.pack(pady=5)

        self.update()

    def update(self):
        l = max(0, self.live.get())
        b = max(0, self.blank.get())
        total = l + b

        self.remaining.config(text=f"Remaining: Live {l} | Blank {b} | Total {total}")

        if total == 0:
            self.odds.config(text="No items remaining")
            self.likelihood.config(text="Unknown")
            return

        lp = l / total * 100
        bp = b / total * 100

        self.odds.config(text=f"Live: {lp:.1f}%   |   Blank: {bp:.1f}%")

        if lp > bp:
            self.likelihood.config(text=f"More Likely: LIVE ({lp:.1f}%)")
        elif bp > lp:
            self.likelihood.config(text=f"More Likely: BLANK ({bp:.1f}%)")
        else:
            self.likelihood.config(text="Equal Probability (50/50)")

    def live_fired(self):
        if self.live.get() > 0:
            self.live.set(self.live.get() - 1)
        self.history.insert(tk.END, "Live Fired")
        self.update()

    def blank_fired(self):
        if self.blank.get() > 0:
            self.blank.set(self.blank.get() - 1)
        self.history.insert(tk.END, "Blank Fired")
        self.update()

    def reset(self):
        self.live.set(4)
        self.blank.set(4)
        self.history.delete(0, tk.END)
        self.update()

root = tk.Tk()
OddsTracker(root)
root.mainloop()
