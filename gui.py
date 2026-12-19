"""Tkinter interface for Dots and Boxes."""
import tkinter as tk

from ai import best_move
from game import BOXES, H_EDGES, TOTAL_EDGES, State
from main import NAMES, claim_boxes

GAP, PAD = 100, 40
COLORS = {"A": "#1f77b4", "B": "#d62728"}
FILLS = {"A": "#cfe3f5", "B": "#f7d0d1"}
EMPTY = "#d0d0d0"
# True means that player is the AI
MODES = {"Human vs AI": (False, True), "AI vs Human": (True, False),
         "Human vs Human": (False, False), "AI vs AI": (True, True)}


def line_coords(edge):
    if edge < H_EDGES:
        row, col = divmod(edge, BOXES)
        x, y = PAD + col * GAP, PAD + row * GAP
        return x + 10, y, x + GAP - 10, y
    row, col = divmod(edge - H_EDGES, BOXES + 1)
    x, y = PAD + col * GAP, PAD + row * GAP
    return x, y + 10, x, y + GAP - 10


class App:
    def __init__(self, root):
        self.root, self.job = root, None
        top = tk.Frame(root)
        top.pack(pady=8)
        self.mode = tk.StringVar(value="Human vs AI")
        tk.OptionMenu(top, self.mode, *MODES, command=lambda _: self.new_game()).pack(side="left", padx=5)
        tk.Button(top, text="New game", command=self.new_game).pack(side="left", padx=5)
        self.score = tk.Label(root, font=("Arial", 14, "bold"))
        self.score.pack()
        size = 2 * PAD + BOXES * GAP
        self.canvas = tk.Canvas(root, width=size, height=size, bg="white")
        self.canvas.pack(padx=10)
        self.message = tk.Label(root, font=("Arial", 12))
        self.message.pack(pady=8)
        self.new_game()

    def new_game(self):
        if self.job:
            self.root.after_cancel(self.job)
            self.job = None
        self.state, self.owners, self.colors = State(), {}, {}
        self.refresh()

    def ai_turn(self):
        return MODES[self.mode.get()][self.state.player]

    def draw(self):
        self.canvas.delete("all")
        for box, name in self.owners.items():
            row, col = divmod(box, BOXES)
            x, y = PAD + col * GAP, PAD + row * GAP
            self.canvas.create_rectangle(x, y, x + GAP, y + GAP, fill=FILLS[name], width=0)
            self.canvas.create_text(x + GAP / 2, y + GAP / 2, text=name, font=("Arial", 28, "bold"))
        for edge in range(TOTAL_EDGES):
            item = self.canvas.create_line(*line_coords(edge), width=10,
                                           fill=self.colors.get(edge, EMPTY))
            self.canvas.tag_bind(item, "<Button-1>", lambda _, e=edge: self.click(e))
        for row in range(BOXES + 1):
            for col in range(BOXES + 1):
                x, y = PAD + col * GAP, PAD + row * GAP
                self.canvas.create_oval(x - 7, y - 7, x + 7, y + 7, fill="black")

    def refresh(self):
        self.draw()
        a, b = self.state.scores
        self.score.config(text=f"A: {a}    B: {b}")
        if self.state.is_over():
            winner = self.state.winner()
            self.message.config(text="Draw!" if winner is None else f"Player {NAMES[winner]} wins!")
        elif self.ai_turn():
            self.message.config(text=f"Player {NAMES[self.state.player]} (AI) is thinking...")
            # delay so the board repaints before the search starts
            # shortcut: the window freezes during the search, use a thread if DEPTH is raised
            self.job = self.root.after(400, self.ai_move)
        else:
            self.message.config(text=f"Player {NAMES[self.state.player]}: click a line")

    def click(self, edge):
        if self.state.is_over() or self.ai_turn():
            return
        if self.state.is_drawn(edge):
            self.message.config(text="That line is already drawn.")
            return
        self.move(edge)

    def ai_move(self):
        self.job = None
        self.move(best_move(self.state))

    def move(self, edge):
        mover = self.state.player
        self.state = self.state.apply_move(edge)
        self.colors[edge] = COLORS[NAMES[mover]]
        claim_boxes(self.state, self.owners, mover)
        self.refresh()


if __name__ == "__main__":
    window = tk.Tk()
    window.title("Dots and Boxes")
    App(window)
    window.mainloop()
