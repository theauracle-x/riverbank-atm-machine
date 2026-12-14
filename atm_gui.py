
import tkinter as tk
from tkinter import messagebox, simpledialog

# ==============================
# ATM ACCOUNT DETAILS
# ==============================

account_bal = 250000
default_pin = 1234


# ==============================
# MAIN APPLICATION
# ==============================

root = tk.Tk()
root.title("Riverbank ATM")
root.geometry("650x600")
root.resizable(False, False)
root.configure(bg="#071B3A")


# ==============================
# FUNCTIONS
# ==============================

def update_balance():
    balance_label.config(text=f"₦{account_bal:,.2f}")


def login():
    global current_pin

    entered_pin = pin_entry.get()

    if not entered_pin.isdigit():
        messagebox.showerror("Login Failed", "Please enter a valid PIN.")
        return

    if int(entered_pin) == default_pin:
        login_frame.pack_forget()
        dashboard_frame.pack(fill="both", expand=True)
        update_balance()
        messagebox.showinfo("Welcome", "Login successful!")
    else:
        messagebox.showerror("Login Failed", "Incorrect PIN.")

    pin_entry.delete(0, tk.END)


def withdraw():
    global account_bal

    amount = simpledialog.askinteger(
        "Withdraw",
        "Enter amount to withdraw:",
        parent=root,
        minvalue=1
    )

    if amount is None:
        return

    if amount > account_bal:
        messagebox.showerror("Transaction Failed", "Insufficient balance.")
        return

    entered_pin = simpledialog.askinteger(
        "Authentication",
        "Enter your transaction PIN:",
        parent=root
    )

    if entered_pin is None:
        return

    if entered_pin == default_pin:
        account_bal -= amount
        update_balance()
        messagebox.showinfo(
            "Successful",
            f"₦{amount:,.2f} withdrawn successfully!"
        )
    else:
        messagebox.showerror("Failed", "Incorrect PIN.")


def deposit():
    global account_bal

    amount = simpledialog.askinteger(
        "Deposit",
        "Enter amount to deposit:",
        parent=root,
        minvalue=1
    )

    if amount is None:
        return

    entered_pin = simpledialog.askinteger(
        "Authentication",
        "Enter your transaction PIN:",
        parent=root
    )

    if entered_pin is None:
        return

    if entered_pin == default_pin:
        account_bal += amount
        update_balance()
        messagebox.showinfo(
            "Successful",
            f"₦{amount:,.2f} deposited successfully!"
        )
    else:
        messagebox.showerror("Failed", "Incorrect PIN.")


def inquiry():
    entered_pin = simpledialog.askinteger(
        "Authentication",
        "Enter your transaction PIN:",
        parent=root
    )

    if entered_pin is None:
        return

    if entered_pin == default_pin:
        messagebox.showinfo(
            "Account Balance",
            f"Your current balance is ₦{account_bal:,.2f}"
        )
    else:
        messagebox.showerror("Failed", "Incorrect PIN.")


def change_pin():
    global default_pin

    old_pin = simpledialog.askinteger(
        "Change PIN",
        "Enter your old PIN:",
        parent=root
    )

    if old_pin is None:
        return

    if old_pin != default_pin:
        messagebox.showerror("Failed", "Incorrect old PIN.")
        return

    new_pin = simpledialog.askinteger(
        "Change PIN",
        "Enter your new 4-digit PIN:",
        parent=root,
        minvalue=1000,
        maxvalue=9999
    )

    if new_pin is None:
        return

    default_pin = new_pin

    messagebox.showinfo(
        "Successful",
        "Your transaction PIN has been changed!"
    )


def exit_atm():
    confirm = messagebox.askyesno(
        "Exit ATM",
        "Are you sure you want to exit?"
    )

    if confirm:
        messagebox.showinfo(
            "Thank You",
            "Thank you for banking with Riverbank!"
        )
        root.destroy()


# ==============================
# LOGIN SCREEN
# ==============================

login_frame = tk.Frame(root, bg="#071B3A")

login_frame.pack(fill="both", expand=True)

tk.Label(
    login_frame,
    text="RIVERBANK",
    font=("Arial", 25, "bold"),
    fg="white",
    bg="#071B3A"
).pack(pady=(90, 15))

tk.Label(
    login_frame,
    text="WELCOME TO RIVERBANK ATM",
    font=("Arial", 16, "bold"),
    fg="#55B8FF",
    bg="#071B3A"
).pack(pady=10)

tk.Label(
    login_frame,
    text="Enter your PIN to continue",
    font=("Arial", 12),
    fg="white",
    bg="#071B3A"
).pack(pady=15)

pin_entry = tk.Entry(
    login_frame,
    font=("Arial", 20),
    show="*",
    justify="center",
    width=15
)

pin_entry.pack(pady=10)

tk.Button(
    login_frame,
    text="LOGIN",
    font=("Arial", 13, "bold"),
    bg="#16865F",
    fg="white",
    width=18,
    command=login
).pack(pady=20)


# ==============================
# ATM DASHBOARD
# ==============================

dashboard_frame = tk.Frame(root, bg="#071B3A")

tk.Label(
    dashboard_frame,
    text="RIVERBANK ATM",
    font=("Arial", 24, "bold"),
    fg="white",
    bg="#071B3A"
).pack(pady=25)

tk.Label(
    dashboard_frame,
    text="YOUR ACCOUNT BALANCE",
    font=("Arial", 12),
    fg="#55B8FF",
    bg="#071B3A"
).pack()

balance_label = tk.Label(
    dashboard_frame,
    text="₦250,000.00",
    font=("Arial", 25, "bold"),
    fg="#55D6A0",
    bg="#071B3A"
)

balance_label.pack(pady=15)


# TRANSACTION BUTTONS

button_style = {
    "font": ("Arial", 13, "bold"),
    "width": 25,
    "pady": 8,
    "bg": "#1455A0",
    "fg": "white",
    "activebackground": "#2375CC",
    "activeforeground": "white"
}

tk.Button(
    dashboard_frame,
    text="1. Withdraw",
    command=withdraw,
    **button_style
).pack(pady=7)

tk.Button(
    dashboard_frame,
    text="2. Deposit",
    command=deposit,
    **button_style
).pack(pady=7)

tk.Button(
    dashboard_frame,
    text="3. Balance Inquiry",
    command=inquiry,
    **button_style
).pack(pady=7)

tk.Button(
    dashboard_frame,
    text="4. Change PIN",
    command=change_pin,
    **button_style
).pack(pady=7)

tk.Button(
    dashboard_frame,
    text="5. Exit",
    command=exit_atm,
    bg="#A82B35",
    fg="white",
    font=("Arial", 13, "bold"),
    width=25,
    pady=8
).pack(pady=15)


# ==============================
# START APPLICATION
# ==============================

root.mainloop()
