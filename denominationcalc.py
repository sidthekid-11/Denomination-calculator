from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.configure(bg = 'light blue')
root.geometry("650x400")
root.title("Denomination Counter")

upload = Image.open("app_img.jpg")

upload = upload.resize((300,300))
image = ImageTk.PhotoImage(upload)

label = Label(root, image=image, bg = 'lightblue')
label.place(x=180,y=20)

l1 = Label(
    root,text = "Hey User! Welcm to the Denomination Counter Applictaion",
    bg='lightblue'
)
l1.place(relx=0.5, y=340, anchor=CENTER)

def msg():
    msgbox = messagebox.showinfo(
        "Alert", "DO you want to calculate the denomination count?"
    )
    if msgbox=='ok':
        topwin()

btn = Button(root,text="Lets get started!",command = msg,bg='brown',fg='white')

btn.place(x=260, y=360)

def topwin():
    top = Toplevel()
    top.geometry("600x350+50+50")
    top.configure(bg='lightgrey')
    top.title("Denomination Calculator")

    label = Label(top, text = "Enter total amount: ", bg='lightgrey')
    entry = Entry(top)
    lb1 = Label(top, text="Here are number of notes for each denomination",bg='lightgrey')

    l1 = Label(top, text="2000", bg='lightgrey')
    l2 = Label(top, text="500", bg='lightgrey')
    l3 = Label(top, text="100", bg='lightgrey')

    t1 = Entry(top)
    t3 = Entry(top)
    t2 = Entry(top)

    def calc():
        try:
            global amount
            amount = int(entry.get())
            note2000 = amount // 2000
            amount%= 2000
            note500 = amount // 500
            amount%= 500
            note100 = amount // 100
            

            t1.delete(0, END)
            t3.delete(0, END)
            t2.delete(0, END)

            t1.insert(END, str(note2000))
            t2.insert(END, str(note500))
            t3.insert(END, str(note100))

        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")

    btn = Button(top, text='Calculate', command=calc, bg ='brown',fg='white')
    
    label.place(x=230, y=50)
    entry.place(x=200, y=80)
    btn.place(x=240, y=120)
    lb1.place(x=140, y=170)

    l1.place(x=180,y=200)
    l2.place(x=180,y=230)
    l3.place(x=180,y=260)

    t1.place(x=270,y=200)
    t2.place(x=270,y=230)
    t3.place(x=270,y=260)

    top.mainloop()

root.mainloop()