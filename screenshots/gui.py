import tkinter as tk
from timer import PomodoroTimer

class PomodoroGUI:

    def __init__(self):

        self.window = tk.Tk()
        self.window.title("Pomodoro Timer")
        self.window.geometry("350x250")
        self.window.config(bg="#1e1e1e")

        self.timer = PomodoroTimer()

        self.time_left = 0
        self.running = False

        self.title_label = tk.Label(
            self.window,
            text="Pomodoro Timer",
            font=("Arial", 22, "bold"),
            bg="#1e1e1e",
            fg="white"
        )
        self.title_label.pack(pady=20)

        self.timer_label = tk.Label(
            self.window,
            text="25:00",
            font=("Arial", 40),
            bg="#1e1e1e",
            fg="#00ff99"
        )
        self.timer_label.pack(pady=10)

        self.start_button = tk.Button(
            self.window,
            text="Start",
            font=("Arial", 12),
            width=10,
            command=self.start_timer
        )
        self.start_button.pack(pady=10)

        self.reset_button = tk.Button(
            self.window,
            text="Reset",
            font=("Arial", 12),
            width=10,
            command=self.reset_timer
        )
        self.reset_button.pack()

    def countdown(self):

        if self.running and self.time_left > 0:

            minutes = self.time_left // 60
            seconds = self.time_left % 60

            self.timer_label.config(
                text=f"{minutes:02}:{seconds:02}"
            )

            self.time_left -= 1

            self.window.after(1000, self.countdown)

        elif self.time_left == 0:
            self.running = False
            self.start_timer()

    def start_timer(self):

        session, duration = self.timer.next_session()

        self.title_label.config(text=session)

        self.time_left = duration
        self.running = True

        self.countdown()

    def reset_timer(self):

        self.running = False
        self.time_left = 25 * 60

        self.timer_label.config(text="25:00")
        self.title_label.config(text="Pomodoro Timer")

    def run(self):
        self.window.mainloop()