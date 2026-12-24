import random
import tkinter as tk

CELL = 25
COLS = 20
ROWS = 20
DELAY = 150

KEYS = {
    "up": (0, -1), "down": (0, 1), "left": (-1, 0), "right": (1, 0),
    "w": (0, -1), "s": (0, 1), "a": (-1, 0), "d": (1, 0),
    "ц": (0, -1), "ы": (0, 1), "ф": (-1, 0), "в": (1, 0),
}


class SnakeGame:
    def __init__(self, root):
        self.root = root
        root.title("Змейка")
        root.resizable(False, False)
        root.configure(bg="#1e1e1e")

        self.score_label = tk.Label(root, text="Счёт: 0", bg="#1e1e1e", fg="white",
                                    font=("Arial", 14, "bold"))
        self.score_label.pack(pady=6)

        self.canvas = tk.Canvas(root, width=COLS * CELL, height=ROWS * CELL,
                                bg="#1e1e1e", highlightthickness=0)
        self.canvas.pack()

        root.bind("<KeyPress>", self.on_key)
        self.job = None
        self.reset()

    def reset(self):
        if self.job is not None:
            self.root.after_cancel(self.job)

        mid_x, mid_y = COLS // 2, ROWS // 2
        self.snake = [(mid_x, mid_y), (mid_x - 1, mid_y), (mid_x - 2, mid_y)]
        self.direction = (1, 0)
        self.turn = None
        self.score = 0
        self.running = True
        self.food = None
        self.place_food()

        self.score_label.config(text="Счёт: 0")
        self.draw()
        self.job = self.root.after(DELAY, self.tick)

    def place_food(self):
        free = [(x, y) for x in range(COLS) for y in range(ROWS)
                if (x, y) not in self.snake]
        self.food = random.choice(free) if free else None

    def on_key(self, event):
        key = event.keysym.lower()
        char = event.char.lower()

        if key in ("r", "к") or char in ("r", "к"):
            self.reset()
            return
        if not self.running or self.turn is not None:
            return

        direction = KEYS.get(key) or KEYS.get(char)
        if direction is None or direction == self.direction:
            return
        if direction == (-self.direction[0], -self.direction[1]):
            return
        self.turn = direction

    def tick(self):
        self.job = None
        if self.turn is not None:
            self.direction = self.turn
            self.turn = None

        head = (self.snake[0][0] + self.direction[0],
                self.snake[0][1] + self.direction[1])
        if not (0 <= head[0] < COLS and 0 <= head[1] < ROWS):
            self.game_over("Игра окончена")
            return

        eating = head == self.food
        # хвост в этот ход уходит, поэтому в него можно въехать
        body = self.snake if eating else self.snake[:-1]
        if head in body:
            self.game_over("Игра окончена")
            return

        self.snake.insert(0, head)
        if eating:
            self.score += 1
            self.score_label.config(text=f"Счёт: {self.score}")
            self.place_food()
            if self.food is None:
                self.game_over("Ты победил!")
                return
        else:
            self.snake.pop()

        self.draw()
        self.job = self.root.after(DELAY, self.tick)

    def game_over(self, text):
        self.running = False
        self.draw()

        c = self.canvas
        w, h = COLS * CELL, ROWS * CELL
        c.create_rectangle(0, 0, w, h, fill="black", stipple="gray50", outline="")
        c.create_text(w // 2, h // 2 - 30, text=text, fill="white",
                      font=("Arial", 22, "bold"))
        c.create_text(w // 2, h // 2 + 8, text=f"Счёт: {self.score}",
                      fill="white", font=("Arial", 14))
        c.create_text(w // 2, h // 2 + 38, text="R — играть заново",
                      fill="#cccccc", font=("Arial", 12))

    def draw(self):
        c = self.canvas
        c.delete("all")

        if self.food is not None:
            fx, fy = self.food
            c.create_oval(fx * CELL + 5, fy * CELL + 5,
                          (fx + 1) * CELL - 5, (fy + 1) * CELL - 5,
                          fill="#ff5252", outline="")

        for i, (x, y) in enumerate(self.snake):
            color = "#ea4702" if i == 0 else "#ea4702"
            c.create_rectangle(x * CELL + 1, y * CELL + 1,
                               (x + 1) * CELL - 1, (y + 1) * CELL - 1,
                               fill=color, outline="")


if __name__ == "__main__":
    root = tk.Tk()
    SnakeGame(root)
    root.mainloop()
