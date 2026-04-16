import tkinter as tk
from pathlib import Path

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"

FONT_NAME = "Courier"

WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20

reps = 0
timer_id = None

# ---------------------------- TIMER RESET ------------------------------- #
def reset_timer():
    global reps

    if timer_id:
        screen.after_cancel(timer_id)

    reps = 0

    canvas.itemconfigure(canvas_text, text="00:00")
    timer_label.config(text="Timer", fg=GREEN)
    


# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reps

    reps += 1

    work_sec = WORK_MIN * 60
    short_break = SHORT_BREAK_MIN * 60
    long_break = LONG_BREAK_MIN * 60

    if reps % 8 == 0:
        timer_label.config(text="Break", fg=RED)
        count_down(long_break)

    elif reps % 2 == 0:
        timer_label.config(text="Break", fg=PINK)
        count_down(short_break)

    else:
        timer_label.config(text="Work", fg=GREEN)
        count_down(work_sec)
    


# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def count_down(count):

    minutes = count // 60
    seconds = count % 60

    canvas.itemconfigure(
        canvas_text,
        text=f"{minutes:02d}:{seconds:02d}"
    )

    if count > 0:
        global timer_id
        timer_id = screen.after(1, count_down, count - 1)

    else:
        if reps % 8 == 0:
            timer_label.config(text="Session Complete", fg=GREEN)
            return
        start_timer()





# ---------------------------- UI SETUP ------------------------------- #

screen = tk.Tk()
screen.title("Pomodoro")
screen.config(padx=50, pady=50, bg=YELLOW)


timer_label = tk.Label(
    text="Timer",
    fg=GREEN,
    bg=YELLOW,
    font=(FONT_NAME, 35, "bold")
)
timer_label.grid(column=1, row=0)


canvas = tk.Canvas(width=200, height=224, bg=YELLOW, highlightthickness=0)
tomato_img = tk.PhotoImage(file=str(Path(__file__).parent / "tomato.png"))
canvas.create_image(100, 112, image=tomato_img)

canvas_text = canvas.create_text(
    100,
    130,
    text="00:00",
    fill="white",
    font=(FONT_NAME, 35, "bold")
)

canvas.grid(column=1, row=1)


start_button = tk.Button(text="Start", command=start_timer)
start_button.grid(column=0, row=2)


reset_button = tk.Button(text="Reset", command=reset_timer)
reset_button.grid(column=2, row=2)



screen.mainloop()