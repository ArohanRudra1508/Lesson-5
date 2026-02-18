from tkinter import *
from tkinter import messagebox

win = Tk()
win.geometry("500x500")
win.title("Creativework")


def toggle_list():
    if lis.wininfo_ismapped():
        lis.place_forget()
    else:
        lis.place(x = 40, y = 20)


btn = Button(win, text = "Username", height = 6, width = 10, bg = "pink", fg = "black", bd = 5, command = toggle_list)
btn.pack

lis = Listbox(win, height = 6, width = 10, bg = "blue", fg = "black", font = "Helvetica")
lab = Label(win, text = "Usernames")

lis.insert(1, "Pradipta Rudra")
lis.insert(2, "Sanchita Majumdar")
lis.insert(3, "Guest")
lis.insert(4, "Sony")
lis.insert(5, "Arohan Rudra")

lab.place(x = 40, y = 120)

password =Label(win, height = 6, width = 10, text = "Password", bg = "pink", fg = "black", bd = 5).place(x = 40, y = 150)


password_entry = Entry(win, bg = "pink").place(x = 200, y = 200)

submit = Button(win,
                text = "Sumbit", bg = "pink").place(x = 100, y = 300)


                #command = messagebox.showwarning("WARNING", "Showing WARNING")
                #command = messagebox.showerror("Error", "Showing Error")


win.mainloop()

