import tkinter as tk
from tkinter import messagebox
import random
import time

# ---------------- MAIN WINDOW ---------------- #
root = tk.Tk()
root.title("Restaurant Management System")
root.geometry("1000x700")
root.config(bg="white")

# ---------------- FUNCTIONS ---------------- #

def update_clock():
    current_time = time.strftime("%H:%M:%S")
    clock_label.config(text=current_time)
    root.after(1000, update_clock)


def show_prices():
    price_window = tk.Toplevel(root)
    price_window.title("Price List")
    price_window.geometry("350x350")

    items = [
        ("Drink", 10),
        ("Burger", 30),
        ("Cherry", 15),
        ("Nacho Fries", 20),
        ("Pizza", 30),
        ("Biscuits", 10),
        ("Roll", 10),
        ("Tea", 5)
    ]

    tk.Label(price_window, text="ITEM", font=("Arial", 14, "bold")).grid(row=0, column=0, padx=20, pady=10)
    tk.Label(price_window, text="PRICE", font=("Arial", 14, "bold")).grid(row=0, column=1)

    for i, (item, price) in enumerate(items, start=1):
        tk.Label(price_window, text=item, font=("Arial", 12)).grid(row=i, column=0)
        tk.Label(price_window, text=str(price), font=("Arial", 12)).grid(row=i, column=1)


def calculate_total():
    try:
        qty_drink = int(drink_entry.get() or 0)
        qty_burger = int(burger_entry.get() or 0)
        qty_cherry = int(cherry_entry.get() or 0)
        qty_fries = int(fries_entry.get() or 0)
        qty_pizza = int(pizza_entry.get() or 0)
        qty_biscuits = int(biscuits_entry.get() or 0)
        qty_roll = int(roll_entry.get() or 0)
        qty_tea = int(tea_entry.get() or 0)

        drink_cost = qty_drink * 10
        burger_cost = qty_burger * 30
        cherry_cost = qty_cherry * 15
        fries_cost = qty_fries * 20
        pizza_cost = qty_pizza * 30
        biscuits_cost = qty_biscuits * 10
        roll_cost = qty_roll * 10
        tea_cost = qty_tea * 5

        cost = (
            drink_cost + burger_cost + cherry_cost +
            fries_cost + pizza_cost + biscuits_cost +
            roll_cost + tea_cost
        )

        service_charge = cost * 0.05
        tax = cost * 0.10
        total_amount = cost + service_charge + tax

        order_number_label.config(text=str(random.randint(1000, 9999)))
        cost_label_value.config(text=f"₹ {cost:.2f}")
        service_label_value.config(text=f"₹ {service_charge:.2f}")
        tax_label_value.config(text=f"₹ {tax:.2f}")
        total_label_value.config(text=f"₹ {total_amount:.2f}")

    except ValueError:
        messagebox.showerror("Error", "Please enter valid numbers.")


def reset_fields():
    entries = [
        drink_entry, burger_entry, cherry_entry, fries_entry,
        pizza_entry, biscuits_entry, roll_entry, tea_entry
    ]

    for entry in entries:
        entry.delete(0, tk.END)

    order_number_label.config(text="")
    cost_label_value.config(text="")
    service_label_value.config(text="")
    tax_label_value.config(text="")
    total_label_value.config(text="")


def quit_app():
    root.destroy()


# ---------------- TITLE ---------------- #

title = tk.Label(
    root,
    text="Restaurant Management System",
    font=("Arial", 28, "bold"),
    fg="orange",
    bg="white"
)
title.pack(pady=10)

# ---------------- CLOCK ---------------- #

clock_label = tk.Label(
    root,
    font=("Arial", 20, "bold"),
    bg="black",
    fg="orange",
    width=10
)
clock_label.pack()
update_clock()

# ---------------- LEFT FRAME ---------------- #

left_frame = tk.Frame(root, bd=5, relief=tk.RIDGE, bg="#ED420B")
left_frame.place(x=30, y=120, width=350, height=450)

# Food Labels
foods = [
    "Drink",
    "Burger",
    "Cherry",
    "Nacho Fries",
    "Pizza",
    "Biscuits",
    "Roll",
    "Tea"
]

entries = []

for i, food in enumerate(foods):
    label = tk.Label(
        left_frame,
        text=food,
        font=("Arial", 12, "bold"),
        bg="#ED420B",
        fg="white"
    )
    label.grid(row=i, column=0, padx=10, pady=10, sticky="w")

    entry = tk.Entry(left_frame, font=("Arial", 12))
    entry.grid(row=i, column=1, padx=10)
    entries.append(entry)

(
    drink_entry,
    burger_entry,
    cherry_entry,
    fries_entry,
    pizza_entry,
    biscuits_entry,
    roll_entry,
    tea_entry
) = entries

# ---------------- RIGHT FRAME ---------------- #

right_frame = tk.Frame(root, bd=5, relief=tk.RIDGE, bg="#33A9CE")
right_frame.place(x=420, y=120, width=350, height=450)

labels = [
    "Order Number",
    "Cost",
    "Service Charge",
    "Tax",
    "Total"
]

value_labels = []

for i, text in enumerate(labels):
    lbl = tk.Label(
        right_frame,
        text=text,
        font=("Arial", 12, "bold"),
        bg="#33A9CE"
    )
    lbl.grid(row=i, column=0, padx=10, pady=20, sticky="w")

    val_lbl = tk.Label(
        right_frame,
        font=("Arial", 12, "bold"),
        bg="#33A9CE"
    )
    val_lbl.grid(row=i, column=1)

    value_labels.append(val_lbl)

(
    order_number_label,
    cost_label_value,
    service_label_value,
    tax_label_value,
    total_label_value
) = value_labels

# ---------------- BUTTON FRAME ---------------- #

button_frame = tk.Frame(root, bd=5, relief=tk.RIDGE, bg="orange")
button_frame.place(x=30, y=600, width=740, height=70)

price_btn = tk.Button(
    button_frame,
    text="Price List",
    font=("Arial", 12, "bold"),
    command=show_prices
)
price_btn.place(x=40, y=10, width=120)

total_btn = tk.Button(
    button_frame,
    text="Calculate Total",
    font=("Arial", 12, "bold"),
    command=calculate_total
)
total_btn.place(x=200, y=10, width=150)

reset_btn = tk.Button(
    button_frame,
    text="Reset",
    font=("Arial", 12, "bold"),
    command=reset_fields
)
reset_btn.place(x=400, y=10, width=100)

quit_btn = tk.Button(
    button_frame,
    text="Quit",
    font=("Arial", 12, "bold"),
    command=quit_app
)
quit_btn.place(x=550, y=10, width=100)

# ---------------- CALCULATOR ---------------- #

calculator_frame = tk.Frame(root, bd=5, relief=tk.RIDGE)
calculator_frame.place(x=800, y=120, width=170, height=300)

calc_expression = ""


def press(num):
    global calc_expression
    calc_expression += str(num)
    calc_var.set(calc_expression)


def equal():
    global calc_expression
    try:
        result = str(eval(calc_expression))
        calc_var.set(result)
        calc_expression = result
    except:
        calc_var.set("Error")
        calc_expression = ""


def clear_calc():
    global calc_expression
    calc_expression = ""
    calc_var.set("")


calc_var = tk.StringVar()

calc_entry = tk.Entry(
    calculator_frame,
    textvariable=calc_var,
    font=("Arial", 18),
    bd=5,
    justify="right"
)
calc_entry.grid(row=0, column=0, columnspan=4)

buttons = [
    ('7', 1, 0),
    ('8', 1, 1),
    ('9', 1, 2),
    ('/', 1, 3),
    ('4', 2, 0),
    ('5', 2, 1),
    ('6', 2, 2),
    ('*', 2, 3),
    ('1', 3, 0),
    ('2', 3, 1),
    ('3', 3, 2),
    ('-', 3, 3),
    ('0', 4, 0),
    ('C', 4, 1),
    ('=', 4, 2),
    ('+', 4, 3),
]

for (text, row, col) in buttons:
    if text == "=":
        btn = tk.Button(
            calculator_frame,
            text=text,
            font=("Arial", 14),
            command=equal
        )
    elif text == "C":
        btn = tk.Button(
            calculator_frame,
            text=text,
            font=("Arial", 14),
            command=clear_calc
        )
    else:
        btn = tk.Button(
            calculator_frame,
            text=text,
            font=("Arial", 14),
            command=lambda t=text: press(t)
        )

    btn.grid(row=row, column=col, sticky="nsew", ipadx=10, ipady=10)

# ---------------- MAIN LOOP ---------------- #

root.mainloop()
