
from tkinter import *
import math

root = Tk()
root.title("BMI Calculator")
root.geometry("900x600")
root.minsize(700, 500)
root.configure(bg="azure")

# Fonts and colors
f = ("Segoe UI", 22, "bold")
header_font = ("Segoe UI", 32, "bold")

bg_color = "azure"
green = "#36B477"
red = "#FF6347"


# Calculate BMI
def find():
    try:
        weight = float(ent_weight.get())
        height = float(ent_height.get())

        # Validate input
        if (not math.isfinite(weight) or
            not math.isfinite(height) or
            weight <= 0 or height <= 0):
            raise ValueError

        # BMI formula
        bmi = weight / (height ** 2)
        bmi = round(bmi, 2)

        # Find category
        if bmi < 18.5:
            category = "Underweight"
            color = "orange"

        elif bmi < 25:
            category = "Normal"
            color = "OliveDrab"

        elif bmi < 30:
            category = "Overweight"
            color = "OrangeRed"

        else:
            category = "Obese"
            color = "firebrick"

        # Display result
        lab_bmi.configure(
            text=f"Your BMI: {bmi}",
            fg="black"
        )

        lab_msg.configure(
            text=category,
            fg=color
        )

    except ValueError:
        lab_bmi.configure(text="")
        lab_msg.configure(
            text="Invalid Input!\nEnter valid weight and height.",
            fg="Maroon"
        )


# Clear all fields
def clear():
    ent_weight.delete(0, END)
    ent_height.delete(0, END)

    lab_bmi.configure(text="")
    lab_msg.configure(
        text="Enter your details to calculate BMI",
        fg="darkgreen"
    )

    ent_weight.focus_set()


# Header
lab_header = Label(
    root,
    text="BMI Calculator App",
    font=header_font,
    bg=bg_color
)
lab_header.pack(pady=30)


# Weight
lab_weight = Label(
    root,
    text="Weight (kg)",
    font=f,
    bg=bg_color
)
lab_weight.place(x=100, y=150)

ent_weight = Entry(root, font=f, width=20)
ent_weight.place(x=400, y=150)


# Height
lab_height = Label(
    root,
    text="Height (m)",
    font=f,
    bg=bg_color
)
lab_height.place(x=100, y=240)

ent_height = Entry(root, font=f, width=20)
ent_height.place(x=400, y=240)


# Calculate button
btn_find = Button(
    root,
    text="Calculate",
    font=f,
    width=15,
    bg=green,
    fg="white",
    command=find,
    cursor="hand2"
)
btn_find.place(x=100, y=340)


# Clear button
btn_clear = Button(
    root,
    text="Clear",
    font=f,
    width=15,
    bg=red,
    fg="white",
    command=clear,
    cursor="hand2"
)
btn_clear.place(x=500, y=340)


# BMI result
lab_bmi = Label(
    root,
    text="",
    font=("Segoe UI", 25, "bold"),
    bg=bg_color
)
lab_bmi.place(relx=0.5, y=440, anchor="center")


# Category message
lab_msg = Label(
    root,
    text="Enter your details to calculate BMI",
    font=("Segoe UI", 20, "bold"),
    bg=bg_color,
    fg="darkgreen"
)
lab_msg.place(relx=0.5, y=510, anchor="center")


# Press Enter to calculate
root.bind("<Return>", lambda event: find())

ent_weight.focus_set()

root.mainloop()
