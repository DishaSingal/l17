from tkinter import *
window = Tk()
window.geometry('350x400')
window.title("Profile card")

title = Label(window, text="profile card",fg='white',bg='black', width=30)
title.grid(row=0, column=0, columnspan=10, padx=15,pady=15)


x = Label(window, text="name",fg='black',bg='white', width=45)
x.grid(row=1, column=0, padx=20,pady=20)


y = Entry(window, text='',fg='black',bg='white', width=45)
y.grid(row=1, column=1, padx=20,pady=20)

z = Label(window, text='Hobby',fg='black',bg='white', width=45)
z.grid(row=2, column=0, padx=20,pady=20)

a = Entry(window,fg='black',bg='white', width=45)
a.grid(row=2, column=1, padx=20,pady=20)

frame = Frame(window, relief= RAISED,)
frame.grid(row = 3,column = 0,columnspan = 5,padx=30,pady=30)

b=Label(frame, text='About Yourself',fg='black',bg='white', width=45)
b.pack()
c = Text(frame,fg='black',bg='white', width=45)
c.pack()

button = Button(window,text='submit',fg='black',bg='white', width=45)
button.grid(row=4, column=0, padx=20,pady=20)



window.mainloop()