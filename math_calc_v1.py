import tkinter as tk
from tkinter import ttk, messagebox

# --- Helper function for input validation ---
def validate_numeric_input(value):
    """Checks if the input is a valid number."""
    if not value:
        return False
    try:
        float(value)
        return True
    except ValueError:
        return False

def validate_inputs(*args):
    """Validates a list of input values."""
    for value in args:
        if not validate_numeric_input(value):
            return False
    return True

# --- Calculation Functions ---

# 1. Distance, Speed, Time
def calculate_dst():
    try:
        if dst_choice.get() == "Distance":
            speed = speed_dst_entry.get()
            time = time_dst_entry.get()
            if not validate_inputs(speed, time):
                messagebox.showerror("Input Error", "Please enter valid numbers for speed and time.")
                return
            distance = float(speed) * float(time)
            dst_result_label.config(text=f"Distance: {distance:.2f}")
        elif dst_choice.get() == "Speed":
            distance = distance_dst_entry.get()
            time = time_dst_entry.get()
            if not validate_inputs(distance, time):
                messagebox.showerror("Input Error", "Please enter valid numbers for distance and time.")
                return
            if float(time) == 0:
                messagebox.showerror("Math Error", "Time cannot be zero.")
                return
            speed = float(distance) / float(time)
            dst_result_label.config(text=f"Speed: {speed:.2f}")
        elif dst_choice.get() == "Time":
            distance = distance_dst_entry.get()
            speed = speed_dst_entry.get()
            if not validate_inputs(distance, speed):
                messagebox.showerror("Input Error", "Please enter valid numbers for distance and speed.")
                return
            if float(speed) == 0:
                messagebox.showerror("Math Error", "Speed cannot be zero for time calculation.")
                return
            time = float(distance) / float(speed)
            dst_result_label.config(text=f"Time: {time:.2f}")
        else:
            messagebox.showerror("Selection Error", "Please choose what to calculate (Distance, Speed, or Time).")
    except ValueError:
        messagebox.showerror("Input Error", "Invalid input. Please enter numbers only.")
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred: {e}")

def update_dst_inputs(*args):
    """Enable/disable DST input fields based on selection."""
    choice = dst_choice.get()
    distance_dst_entry.config(state=tk.DISABLED if choice == "Distance" else tk.NORMAL)
    speed_dst_entry.config(state=tk.DISABLED if choice == "Speed" else tk.NORMAL)
    time_dst_entry.config(state=tk.DISABLED if choice == "Time" else tk.NORMAL)

    if choice == "Distance":
        distance_dst_entry.delete(0, tk.END)
    elif choice == "Speed":
        speed_dst_entry.delete(0, tk.END)
    elif choice == "Time":
        time_dst_entry.delete(0, tk.END)


# 2. Profit and Loss
def calculate_profit_loss():
    cost_price_str = cp_entry.get()
    selling_price_str = sp_entry.get()

    if not validate_inputs(cost_price_str, selling_price_str):
        messagebox.showerror("Input Error", "Please enter valid numbers for Cost Price and Selling Price.")
        return

    try:
        cp = float(cost_price_str)
        sp = float(selling_price_str)

        if sp > cp:
            profit = sp - cp
            profit_percentage = (profit / cp) * 100 if cp != 0 else float('inf')
            pl_result_label.config(text=f"Profit: {profit:.2f}\nProfit %: {profit_percentage:.2f}%")
        elif cp > sp:
            loss = cp - sp
            loss_percentage = (loss / cp) * 100 if cp != 0 else float('inf')
            pl_result_label.config(text=f"Loss: {loss:.2f}\nLoss %: {loss_percentage:.2f}%")
        else:
            pl_result_label.config(text="No Profit, No Loss.")
    except ValueError:
        messagebox.showerror("Input Error", "Invalid input. Please enter numbers only for prices.")
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred: {e}")

# 3. Simple Interest
def calculate_simple_interest():
    principal_str = principal_entry.get()
    rate_str = rate_entry.get()
    time_interest_str = time_interest_entry.get()

    if not validate_inputs(principal_str, rate_str, time_interest_str):
        messagebox.showerror("Input Error", "Please enter valid numbers for Principal, Rate, and Time.")
        return

    try:
        p = float(principal_str)
        r = float(rate_str)
        t = float(time_interest_str)

        if p < 0 or r < 0 or t < 0:
             messagebox.showerror("Input Error", "Principal, Rate and Time cannot be negative.")
             return

        si = (p * r * t) / 100
        amount = p + si
        interest_result_label.config(text=f"Simple Interest: {si:.2f}\nTotal Amount: {amount:.2f}")
    except ValueError:
        messagebox.showerror("Input Error", "Invalid input. Please enter numbers only.")
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred: {e}")

# 4. Basic Linear Equation (ax + b = c)
def solve_linear_equation():
    a_str = a_lin_entry.get()
    b_str = b_lin_entry.get()
    c_str = c_lin_entry.get()

    if not validate_inputs(a_str, b_str, c_str):
        messagebox.showerror("Input Error", "Please enter valid numbers for a, b, and c.")
        return

    try:
        a = float(a_str)
        b = float(b_str)
        c = float(c_str)

        if a == 0:
            if c - b == 0:
                linear_eq_result_label.config(text="Infinite solutions (0 = 0)")
            else:
                linear_eq_result_label.config(text="No solution (e.g., 0 = 5)")
        else:
            x = (c - b) / a
            linear_eq_result_label.config(text=f"x = {x:.2f}")
    except ValueError:
        messagebox.showerror("Input Error", "Invalid input. Please enter numbers only.")
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred: {e}")

# 5. Basic Algebra (a + x = b, a - x = b, a * x = b, a / x = b)
def solve_basic_algebra():
    val_a_str = val_a_alg_entry.get()
    val_b_str = val_b_alg_entry.get()
    operation = algebra_operation_choice.get()

    if not validate_inputs(val_a_str, val_b_str):
        messagebox.showerror("Input Error", "Please enter valid numbers for 'a' and 'b'.")
        return

    try:
        a = float(val_a_str)
        b = float(val_b_str)
        result_text = "x = "

        if operation == "a + x = b":
            x = b - a
        elif operation == "a - x = b":
            x = a - b
        elif operation == "a * x = b":
            if a == 0:
                if b == 0:
                    result_text = "x can be any number (0*x = 0)"
                    x = ""
                else:
                    result_text = "No solution (0*x cannot be non-zero)"
                    x = ""
            else:
                x = b / a
        elif operation == "a / x = b":
            if b == 0:
                if a == 0:
                    result_text = "x can be any non-zero number (0/x = 0)"
                    x = ""
                else: # a != 0
                    result_text = "No solution (a/x cannot be 0 if a is not 0)"
                    x = ""
            elif a == 0 and b !=0 : # 0/x = b (where b!=0)
                 result_text = "No solution"
                 x = ""
            else: # b != 0
                x = a / b
        else:
            messagebox.showerror("Selection Error", "Please choose a valid algebraic operation.")
            return

        if x != "":
            algebra_result_label.config(text=f"{result_text}{x:.2f}")
        else:
            algebra_result_label.config(text=f"{result_text}")

    except ValueError:
        messagebox.showerror("Input Error", "Invalid input. Please enter numbers only.")
    except ZeroDivisionError:
        messagebox.showerror("Math Error", "Division by zero is not allowed.")
    except Exception as e:
        messagebox.showerror("Error", f"An unexpected error occurred: {e}")


# --- GUI Setup ---
root = tk.Tk()
root.title("Basic Math Formula Calculator")
root.geometry("550x700") # Adjusted for better layout

# Style
style = ttk.Style()
style.configure("TButton", padding=6, relief="flat", background="#ccc")
style.configure("TLabel", padding=2)
style.configure("TEntry", padding=4)
style.configure("TCombobox", padding=4)
style.configure("Header.TLabel", font=('Helvetica', 14, 'bold'))
style.configure("Result.TLabel", font=('Helvetica', 12, 'italic'), foreground="blue")

# Notebook for tabs
notebook = ttk.Notebook(root)

# --- Tab 1: Distance, Speed, Time ---
dst_tab = ttk.Frame(notebook)
notebook.add(dst_tab, text='Distance/Speed/Time')

ttk.Label(dst_tab, text="Distance, Speed, Time 🚀", style="Header.TLabel").pack(pady=10)

dst_options_frame = ttk.Frame(dst_tab)
dst_options_frame.pack(pady=5)
ttk.Label(dst_options_frame, text="Calculate:").pack(side=tk.LEFT, padx=5)
dst_choice = ttk.Combobox(dst_options_frame, values=["Distance", "Speed", "Time"], state="readonly", width=10)
dst_choice.pack(side=tk.LEFT, padx=5)
dst_choice.current(0) # Default to Distance
dst_choice.bind("<<ComboboxSelected>>", update_dst_inputs)


input_frame_dst = ttk.Frame(dst_tab)
input_frame_dst.pack(pady=5)

ttk.Label(input_frame_dst, text="Distance:").grid(row=0, column=0, padx=5, pady=2, sticky="w")
distance_dst_entry = ttk.Entry(input_frame_dst, width=15)
distance_dst_entry.grid(row=0, column=1, padx=5, pady=2)

ttk.Label(input_frame_dst, text="Speed:").grid(row=1, column=0, padx=5, pady=2, sticky="w")
speed_dst_entry = ttk.Entry(input_frame_dst, width=15)
speed_dst_entry.grid(row=1, column=1, padx=5, pady=2)

ttk.Label(input_frame_dst, text="Time:").grid(row=2, column=0, padx=5, pady=2, sticky="w")
time_dst_entry = ttk.Entry(input_frame_dst, width=15)
time_dst_entry.grid(row=2, column=1, padx=5, pady=2)

update_dst_inputs() # Initial setup of entry states

ttk.Button(dst_tab, text="Calculate DST", command=calculate_dst).pack(pady=10)
dst_result_label = ttk.Label(dst_tab, text="Result will be shown here.", style="Result.TLabel")
dst_result_label.pack(pady=10)

# --- Tab 2: Profit and Loss ---
pl_tab = ttk.Frame(notebook)
notebook.add(pl_tab, text='Profit/Loss')

ttk.Label(pl_tab, text="Profit and Loss 💰", style="Header.TLabel").pack(pady=10)

input_frame_pl = ttk.Frame(pl_tab)
input_frame_pl.pack(pady=5)

ttk.Label(input_frame_pl, text="Cost Price (CP):").grid(row=0, column=0, padx=5, pady=2, sticky="w")
cp_entry = ttk.Entry(input_frame_pl, width=15)
cp_entry.grid(row=0, column=1, padx=5, pady=2)

ttk.Label(input_frame_pl, text="Selling Price (SP):").grid(row=1, column=0, padx=5, pady=2, sticky="w")
sp_entry = ttk.Entry(input_frame_pl, width=15)
sp_entry.grid(row=1, column=1, padx=5, pady=2)

ttk.Button(pl_tab, text="Calculate Profit/Loss", command=calculate_profit_loss).pack(pady=10)
pl_result_label = ttk.Label(pl_tab, text="Result will be shown here.", style="Result.TLabel")
pl_result_label.pack(pady=10)

# --- Tab 3: Simple Interest ---
interest_tab = ttk.Frame(notebook)
notebook.add(interest_tab, text='Simple Interest')

ttk.Label(interest_tab, text="Simple Interest 🏦", style="Header.TLabel").pack(pady=10)

input_frame_interest = ttk.Frame(interest_tab)
input_frame_interest.pack(pady=5)

ttk.Label(input_frame_interest, text="Principal (P):").grid(row=0, column=0, padx=5, pady=2, sticky="w")
principal_entry = ttk.Entry(input_frame_interest, width=15)
principal_entry.grid(row=0, column=1, padx=5, pady=2)

ttk.Label(input_frame_interest, text="Rate (R in %):").grid(row=1, column=0, padx=5, pady=2, sticky="w")
rate_entry = ttk.Entry(input_frame_interest, width=15)
rate_entry.grid(row=1, column=1, padx=5, pady=2)

ttk.Label(input_frame_interest, text="Time (T in years):").grid(row=2, column=0, padx=5, pady=2, sticky="w")
time_interest_entry = ttk.Entry(input_frame_interest, width=15)
time_interest_entry.grid(row=2, column=1, padx=5, pady=2)

ttk.Button(interest_tab, text="Calculate Simple Interest", command=calculate_simple_interest).pack(pady=10)
interest_result_label = ttk.Label(interest_tab, text="Result will be shown here.", style="Result.TLabel")
interest_result_label.pack(pady=10)

# --- Tab 4: Linear Equation (ax + b = c) ---
linear_eq_tab = ttk.Frame(notebook)
notebook.add(linear_eq_tab, text='Linear Equation')

ttk.Label(linear_eq_tab, text="Solve: ax + b = c for x 📐", style="Header.TLabel").pack(pady=10)

input_frame_leq = ttk.Frame(linear_eq_tab)
input_frame_leq.pack(pady=5)

ttk.Label(input_frame_leq, text="Enter a:").grid(row=0, column=0, padx=5, pady=2, sticky="w")
a_lin_entry = ttk.Entry(input_frame_leq, width=10)
a_lin_entry.grid(row=0, column=1, padx=5, pady=2)

ttk.Label(input_frame_leq, text="Enter b:").grid(row=1, column=0, padx=5, pady=2, sticky="w")
b_lin_entry = ttk.Entry(input_frame_leq, width=10)
b_lin_entry.grid(row=1, column=1, padx=5, pady=2)

ttk.Label(input_frame_leq, text="Enter c:").grid(row=2, column=0, padx=5, pady=2, sticky="w")
c_lin_entry = ttk.Entry(input_frame_leq, width=10)
c_lin_entry.grid(row=2, column=1, padx=5, pady=2)

ttk.Button(linear_eq_tab, text="Solve for x", command=solve_linear_equation).pack(pady=10)
linear_eq_result_label = ttk.Label(linear_eq_tab, text="Result will be shown here.", style="Result.TLabel")
linear_eq_result_label.pack(pady=10)

# --- Tab 5: Basic Algebra ---
algebra_tab = ttk.Frame(notebook)
notebook.add(algebra_tab, text='Basic Algebra')

ttk.Label(algebra_tab, text="Solve for x 💡", style="Header.TLabel").pack(pady=10)

alg_options_frame = ttk.Frame(algebra_tab)
alg_options_frame.pack(pady=5)
ttk.Label(alg_options_frame, text="Equation:").pack(side=tk.LEFT, padx=5)
algebra_operation_choice = ttk.Combobox(alg_options_frame, values=["a + x = b", "a - x = b", "a * x = b", "a / x = b"], state="readonly", width=15)
algebra_operation_choice.pack(side=tk.LEFT, padx=5)
algebra_operation_choice.current(0) # Default

input_frame_alg = ttk.Frame(algebra_tab)
input_frame_alg.pack(pady=5)

ttk.Label(input_frame_alg, text="Enter a:").grid(row=0, column=0, padx=5, pady=2, sticky="w")
val_a_alg_entry = ttk.Entry(input_frame_alg, width=10)
val_a_alg_entry.grid(row=0, column=1, padx=5, pady=2)

ttk.Label(input_frame_alg, text="Enter b:").grid(row=1, column=0, padx=5, pady=2, sticky="w")
val_b_alg_entry = ttk.Entry(input_frame_alg, width=10)
val_b_alg_entry.grid(row=1, column=1, padx=5, pady=2)

ttk.Button(algebra_tab, text="Solve for x", command=solve_basic_algebra).pack(pady=10)
algebra_result_label = ttk.Label(algebra_tab, text="Result will be shown here.", style="Result.TLabel")
algebra_result_label.pack(pady=10)


notebook.pack(expand=True, fill='both', padx=10, pady=10)

root.mainloop()