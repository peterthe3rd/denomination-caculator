from tkinter import*
from tkinter import messagebox
from PIL import Image, ImageTk

root = Tk()
root.title("Denomination Calculator")
root.geometry("600x400")
root.configure(bg="lime green")

upload=Image.open("money.jpg")
upload=upload.resize((300,200))
img=ImageTk.PhotoImage(upload)
label=Label(root,image=img)
label.place(x=150,y=10)
label1=Label(root,text="WELCOME TO DENOMINATION CALCULATOR",bg="limegreen")
label1.place(x=165,y=220)

def calculator():

    click=messagebox.showinfo("Alert ALERT!!!!","DO YOU WANT TO CONTINUE OR NOT?")
    if click=="ok":
        topwindow()
button1=Button(root,text="CLICK HERE TO CONTINUE",bg="black",fg="red",command=calculator)
button1.place(x=200,y=260)
def topwindow():
    top=Toplevel()
    top.title("THIS IS THE NEXT WINDOW")
    top.geometry("600x400")
    top.configure(bg="light blue")
    label2=Label(top,text="ENTER THE AMOUNT",bg="light blue")
    label2.place(x=145,y=100)
    entry=Entry(top)
    entry.place(x=300,y=100)
    label3=Label(top,text="HERE ARE NUMBER OF NOTES FOR EACH DENOMINATION",bg="light blue")
    label3.place(x=145,y=150)

    N500=Label(top,text="NUMBER OF 500 NOTES:",bg="light blue")
    N500.place(x=145,y=180)
    N200=Label(top,text="NUMBER OF 200 NOTES:",bg="light blue")
    N200.place(x=145,y=210)
    N100=Label(top,text="NUMBER OF 100 NOTES:",bg="light blue")
    N100.place(x=145,y=240)
    T500=Entry(top)
    T500.place(x=300,y=180)
    T200=Entry(top)
    T200.place(x=300,y=210)
    T100=Entry(top)
    T100.place(x=300,y=240)
    def calc():
        try:
            global amount
            amount = int(entry.get())
            N500_count =amount // 500
            amount %=500
            N200_count =amount//200
            amount %=200
            N100_count =amount//100
            amount %=100
            T500.delete(0,END)
            T200.delete(0,END)
            T100.delete(0,END)
            T500.insert(END,N500_count)
            T200.insert(END,N200_count)
            T100.insert(END,N100_count)
        except ValueError:
            messagebox.showerror("ERROR","Please enter a valid amount.")
    btn=Button(top,text="CALCULATE",bg="red",fg="black",command=calc)
    btn.place(x=250,y=300)
    top.mainloop()
root.mainloop()