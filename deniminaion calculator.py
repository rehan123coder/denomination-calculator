from tkinter import *
from tkinter import messagebox
from PIL import Image,ImageTk
root =Tk
root.title("denmination calculator")
root.configure(bg='lightblue')
root.geometry('650x400')
upload=Image.open("app_image.jpg")
upload=upload.resize((300,300))
image=ImageTk.photoimage(upload)
label=Label(root, image=image, bg='lightblue')
label.place(x=180, y=20)
label1=label(root,
             text="hi user welcome to denomination calculator application.", 
             bg='light blue')
label1.place(relx=0.5,y=340,anchor=CENTER)
def msg():
    MsgBox = messagebox.showinfo(
        "Alert","DO you want to calculate thr denomination count")
    if MsgBox == 'ok':
        topwin()
button1 = Button(root,
                 text="Lets get started",
                 command=msg,
                 bg='brown',
                 fg='whitte')
button1.place(x=260, y=360)
def topwin ():
    top=Toplevel()
    top.title("Denomnation calculator")
    top.configure(bg="light")
    top.geometry("600x350+50+50")
    label1= label(top, text="enter total amount",bg='ligt grey')
    entry=Entry(top)
    lbl=label(top, )
