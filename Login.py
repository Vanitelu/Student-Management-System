from tkinter import *
from tkinter import messagebox
from PIL import ImageTk

def login():
    if usernameEntry.get()=='' or passwordEntry.get()=='':
        messagebox.showerror('Error','Fields cannot be empty')
    elif usernameEntry.get() == 'Vani' and passwordEntry.get() == '0505':
        messagebox.showinfo('Success','Welcome')
        window.destroy()
        import SMS
    else:
        messagebox.showerror('Error','Invalid Credentials')

window=Tk()

window.geometry('1280x700+0+0')
window.title('Login Student Management System')

window.resizable(width=False, height=False)

backgroundImage=ImageTk.PhotoImage(file='LoginBG.jpg')

bgLabel=Label(window,image=backgroundImage)
bgLabel.place(x=0,y=0)

LoginFrame=Frame(window,bg='#FFE4E1')
LoginFrame.place(x=400,y=150)

logoImage=PhotoImage(file='LOGO.png')

logoLabel=Label(LoginFrame,image=logoImage)
logoLabel.grid(row=0,column=0,columnspan=2,pady=10)
usernameImage=PhotoImage(file='Username.png')
usernameLabel=Label(LoginFrame,image=usernameImage,text='Username',compound=LEFT, font=('comic sans MS',20,'bold'),bg='#FFE4E1')
usernameLabel.grid(row=1,column=0,pady=10,padx=20)

usernameEntry=Entry(LoginFrame,font=('comic sans MS',20,'bold'), bd=5)
usernameEntry.grid(row=1,column=1,pady=10,padx=20)

passwordImage=PhotoImage(file='Password.png')
passwordLabel=Label(LoginFrame,image=passwordImage,text='Password',compound=LEFT, font=('comic sans MS',20,'bold'),bg='#FFE4E1')
passwordLabel.grid(row=2,column=0,pady=10,padx=20)

passwordEntry=Entry(LoginFrame,font=('comic sans MS',20,'bold'), bd=5)
passwordEntry.grid(row=2,column=1,pady=10,padx=20)

loginButton=Button(LoginFrame, text='Login',font=('comic sans MS',20,'bold'),width=15,cursor='hand2',command=login)
loginButton.grid(row=3,column=1,pady=10,padx=20)


window.mainloop()

