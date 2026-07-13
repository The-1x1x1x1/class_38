from tkinter import * 
from datetime import date

root=Tk()
root.title("getting staryed")
root.geometry("400x300")

lbl=Label(text='Hey there!', fg="white",bg="#072F5F",height=1,width=300)
nlbl=Label(text="Full Name", bg="#3895D3")
ne=Entry()

def Display():
    name=ne.get()
    global message
    message="Welcome, dearest User!\n Today's date is: "
    greet="hello "+name+"\n"
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

text_box=Text(height=3)

btn=Button(text="Begin", command=Display, height=1,bg="#1261A0",fg='white')

lbl.pack()
nlbl.pack()
ne.pack()
btn.pack()
text_box.pack()

root.mainloop()