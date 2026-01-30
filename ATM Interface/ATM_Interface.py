import mysql.connector
from tkinter import *
from tkinter import messagebox
from datetime import datetime



try:
    print("Trying to connect...")

    conn = mysql.connector.connect(
        host="127.0.0.1",
        user="root",
        password="itsmeVEDANT@098",
        database="atm_system1",
        port=3306,
        auth_plugin="mysql_native_password",
        use_pure=True,
        connection_timeout=5
    )

    if conn.is_connected():
        print("Connected Successfully")
        cur = conn.cursor()

except Exception as e:
    print("Database Error:", e)
    messagebox.showerror("Database Error", str(e))
    exit()



balance = 10000.0



def save_transaction(t_type, dc_type, amount, balance):
    sql = """
        INSERT INTO transactions1
        (transaction_type, debit_credit, amount, balance_after, transaction_time)
        VALUES (%s, %s, %s, %s, %s)
    """
    values = (t_type, dc_type, amount, balance, datetime.now())
    cur.execute(sql, values)
    conn.commit()


def update_balance_label():
    balance_label.config(text=f"Available Balance: ₹{balance:.2f}")


def deposit():
    global balance
    try:
        amt = float(amount_entry.get())

        if amt <= 0:
            raise ValueError

        balance += amt
        save_transaction("Deposit", "Credit", amt, balance)
        update_balance_label()
        amount_entry.delete(0, END)

        messagebox.showinfo("Success", f"₹{amt:.2f} Deposited Successfully")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid amount")

    except Exception as e:
        messagebox.showerror("Error", str(e))


def withdraw():
    global balance
    try:
        amt = float(amount_entry.get())

        if amt <= 0:
            raise ValueError

        if amt > balance:
            messagebox.showwarning("Insufficient Funds", "Not enough balance")
            return

        balance -= amt
        save_transaction("Withdraw", "Debit", amt, balance)
        update_balance_label()
        amount_entry.delete(0, END)

        messagebox.showinfo("Success", f"₹{amt:.2f} Withdrawn Successfully")

    except ValueError:
        messagebox.showerror("Error", "Enter a valid amount")

    except Exception as e:
        messagebox.showerror("Error", str(e))




root = Tk()
root.title("ATM System")
root.geometry("400x350")
root.config(bg="#f0f0f0")

Label(root, text="ATM MACHINE", font=("Arial", 18, "bold"),
      bg="#f0f0f0").pack(pady=10)

balance_label = Label(root, text="", font=("Arial", 14),
                      bg="#f0f0f0", fg="green")
balance_label.pack(pady=5)

update_balance_label()

Label(root, text="Enter Amount", font=("Arial", 12),
      bg="#f0f0f0").pack(pady=5)

amount_entry = Entry(root, font=("Arial", 12), justify="center")
amount_entry.pack(pady=5)

Button(root, text="Deposit", font=("Arial", 12), width=15,
       bg="lightgreen", command=deposit).pack(pady=10)

Button(root, text="Withdraw", font=("Arial", 12), width=15,
       bg="salmon", command=withdraw).pack(pady=5)

Button(root, text="Exit", font=("Arial", 12), width=15,
       bg="lightgray", command=root.destroy).pack(pady=15)

root.mainloop()



cur.close()
conn.close()
