WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 15

class PomodoroTimer:
    def __init__(self):
        self.reps = 0

    def next_session(self):
        self.reps += 1

        if self.reps % 8 == 0:
            return "Long Break", LONG_BREAK_MIN * 60

        elif self.reps % 2 == 0:
            return "Short Break", SHORT_BREAK_MIN * 60

        else:
            return "Work", WORK_MIN * 60