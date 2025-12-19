import tkinter as tk

master = tk.Tk()
master.title("Program Login Dasar")
master.configure(bg="#4B9DA9")

tk.Label(master, text="Username").grid(row=0, column=0)
tk.Label(master, text="Password").grid(row=1, column=0)

faisal1 = tk.Entry(master)
faisal2 = tk.Entry(master)

faisal1.grid(row=0, column=1)
faisal2.grid(row=1, column=1)

hasil = tk.Label(master, text="", fg="black")
hasil.grid(row=4, columnspan=2)

def hitung():
    username = faisal1.get()
    password = faisal2.get()

    user_benar = "faisal"
    pass_benar = "12345"

    try:
        if not username.isalpha():
            raise ValueError("unsername harus berisi text")

        if not password.isdigit():
            raise ValueError("Password harus berisi angka")

        if username == user_benar and password == pass_benar:
            hasil.config(text="Login berhasil ", bg="yellow")
        else:
            hasil.config(text="Login gagal ", bg="red")

    except ValueError as e:
        hasil.config(text=str(e), fg="red")

tk.Button(master, text="Login", command=hitung).grid(row=3, columnspan=2, pady=5)

master.mainloop()