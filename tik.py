import tkinter
from tkinter import messagebox

def check_cred():
    user = enter.get().strip()
    password = password_entry.get()
    kod = kod_entry.get().strip()
    if not user or not password or not kod:
        messagebox.showwarning(title="Warning", message="stupid")
    elif user == "asiodri" and password == "150912" and kod == "354875463462560835467":
        messagebox.showinfo(title="Ok", message="not stupid")
        root.destroy()

        def sumn(q):
            m = tkinter.Label(qw, text= q, font=("consolas", 15), fg="#000000", pady=10)
            m.pack()

        qw = tkinter.Tk()

        qw.title("TikTok")

        qw.geometry("1080x720")

        qw.resizable(width=True, height=True)
        n = 0
        label = tkinter.Label(qw, text="0", font=("consolas", 15), fg="#000000", pady=10)
        label.pack()

        def update_label(delta):
            nonlocal n
            n += delta
            label.config(text=str(n))

        but = tkinter.Button(qw,
                             text="+ 1",
                             width=40,
                             font=("consolas", 15),
                             bg="#FE2C55",
                             fg="#000000",
                             relief=tkinter.FLAT,
                             cursor="hand2",
                             highlightthickness=0,
                             bd=0,
                             command=lambda: update_label(1)
                             )
        but.pack(pady=10)

        but1 = tkinter.Button(qw,
                              text="- 1",
                              width=40,
                              font=("consolas", 15),
                              bg="#FE2C55",
                              fg="#000000",
                              relief=tkinter.FLAT,
                              cursor="hand2",
                              highlightthickness=0,
                              bd=0,
                              command=lambda: update_label(-1)
                              )
        but1.pack(pady=10)

    else:
        messagebox.showerror(title="Warning", message="stupid")
        password_entry.delete(first=0, )
        kod_entry.delete(first=0, )

root = tkinter.Tk()

root.title("TikTok")

root.geometry("720x720")

root.resizable(width=True, height=True)

main = tkinter.Label(root, text="sing in", font=("consolas", 15), fg="#000000", pady=10)
main.pack()

login = tkinter.Label(root, text="login", font=("consolas", 15), fg="#000000")
login.pack()
enter = tkinter.Entry(root, width=40, bg="#FE2C55", fg="#25F4EE", font=("consolas", 15), highlightthickness=5)
enter.pack()

passsssss = tkinter.Label(root, text="password", font=("consolas", 15))
passsssss.pack()
password_entry = tkinter.Entry(root, width=40, bg="#25F4EE", fg="#FE2C55", font=("consolas", 15), highlightthickness=5)
password_entry.pack()

kodd = tkinter.Label(root, text="security kod", font=("consolas", 15))
kodd.pack()
kod_entry = tkinter.Entry(root, width=40, bg="#25F4EE", fg="#FE2C55", font=("consolas", 15), highlightthickness=5)
kod_entry.pack()

button = tkinter.Button(root,
    text="sing in",
    width=40,
    font=("consolas", 15),
    bg="#FE2C55",
    fg="#000000",
    relief=tkinter.FLAT,
    cursor="hand2",
    highlightthickness=0,
    bd=0,
    command=check_cred
)

button.pack(pady=10)

root.mainloo
