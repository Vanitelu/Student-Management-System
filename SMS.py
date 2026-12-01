from tkinter import *
import time
import ttkthemes
from tkinter import ttk, messagebox
import pymysql

def search_Student():
    
def add_Student():
    def add_data():
        if idEntry.get()=='' or nameEntry.get()=='' or phoneEntry.get()=='' or emailEntry.get()=='' or addressEntry.get()=='' or genderEntry.get()=='' or DOBEntry.get()=='':
            messagebox.showerror('Error', 'All Fields are Required',parent=add_window)
        else:
            currentdate=time.strftime('%d/%m/%Y')
            currenttime=time.strftime('%H:%M:%S')
            try:    
                query='INSERT INTO studentdata(id,name,mobile,email,address,gender,dob,added_date,added_time) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s)'
                mycursor.execute(query,(idEntry.get(),nameEntry.get(),phoneEntry.get(),emailEntry.get(),addressEntry.get(),genderEntry.get(),DOBEntry.get(),time.strftime('%d/%m/%Y'),time.strftime('%H:%M:%S')))
                con.commit()
                result=messagebox.askyesno('Success', 'Data Added Successfully. Do you want to clean the form?',parent=add_window)
                if result:
                    idEntry.delete(0,END)
                    nameEntry.delete(0,END)
                    phoneEntry.delete(0,END)
                    emailEntry.delete(0,END)
                    addressEntry.delete(0,END)
                    genderEntry.delete(0,END)
                    DOBEntry.delete(0,END)
                else:
                    pass
            except:
                messagebox.showerror('Error', 'Id cannot be repeated',parent=add_window)
                return      
                  
            query='select * from studentdata'
            mycursor.execute(query)
            fetched_data=mycursor.fetchall()
            studentTable.delete(*studentTable.get_children())
            for data in fetched_data:
                datalist=list(data)
                studentTable.insert('',END,values=datalist)


    add_window=Toplevel()
    add_window.resizable(0,0)
    add_window.grab_set()
    idLabel=Label(add_window,text='Id:',font=('times new roman',15,'bold'))
    idLabel.grid(row=0,column=0,padx=20,pady=15, sticky='w')
    idEntry=Entry(add_window,font=('times new roman',15,'bold'),bd=2, width=22)
    idEntry.grid(row=0,column=1,pady=15,padx=20)

    nameLabel=Label(add_window,text='Name:',font=('times new roman',15,'bold'))
    nameLabel.grid(row=1,column=0,padx=20,pady=15, sticky='w')
    nameEntry=Entry(add_window,font=('times new roman',15,'bold'),bd=2, width=22)
    nameEntry.grid(row=1,column=1,pady=15,padx=20)

    phoneLabel=Label(add_window,text='Mobile No:',font=('times new roman',15,'bold'))
    phoneLabel.grid(row=2,column=0,padx=20,pady=15, sticky='w')
    phoneEntry=Entry(add_window,font=('times new roman',15,'bold'),bd=2, width=22)
    phoneEntry.grid(row=2,column=1,pady=15,padx=20)

    emailLabel=Label(add_window,text='Email:',font=('times new roman',15,'bold'))
    emailLabel.grid(row=3,column=0,padx=20,pady=15, sticky='w')
    emailEntry=Entry(add_window,font=('times new roman',15,'bold'),bd=2, width=22)
    emailEntry.grid(row=3,column=1,pady=15,padx=20)

    addressLabel=Label(add_window,text='Address:',font=('times new roman',15,'bold'))
    addressLabel.grid(row=4,column=0,padx=20,pady=15, sticky='w')
    addressEntry=Entry(add_window,font=('times new roman',15,'bold'),bd=2, width=22)
    addressEntry.grid(row=4,column=1,pady=15,padx=20)   

    genderLabel=Label(add_window,text='Gender:',font=('times new roman',15,'bold'))
    genderLabel.grid(row=5,column=0,padx=20,pady=15, sticky='w')
    genderEntry=Entry(add_window,font=('times new roman',15,'bold'),bd=2, width=22)
    genderEntry.grid(row=5,column=1,pady=15,padx=20)    

    DOBLabel=Label(add_window,text='DOB:',font=('times new roman',15,'bold'))
    DOBLabel.grid(row=6,column=0,padx=20,pady=15, sticky='w')
    DOBEntry=Entry(add_window,font=('times new roman',15,'bold'),bd=2, width=22)
    DOBEntry.grid(row=6,column=1,pady=15,padx=20)

    add_student_button=ttk.Button(add_window,text='Add Student',command=lambda: add_data)
    add_student_button.grid(row=7,columnspan=2,pady=15)

def connect_database():
    def connect():
        global con,mycursor
        try:
            con=pymysql.connect(host='localhost',
            user='root',password='0505')
            mycursor=con.cursor()
        except Exception as e:
            messagebox.showerror('Error', 'Failed to connect to Database',parent=connectWindow)
            return
        try:
            query='CREATE DATABASE IF NOT EXISTS studentmanagementsystem'
            mycursor.execute(query)
            query='USE studentmanagementsystem'
            mycursor.execute(query)
            query='CREATE TABLE IF NOT EXISTS studentdata(id INT PRIMARY KEY AUTO_INCREMENT,name VARCHAR(50),mobile VARCHAR(20),email VARCHAR(50),address VARCHAR(100),gender VARCHAR(10),dob VARCHAR(20),added_date VARCHAR(20),added_time VARCHAR(20))'
            mycursor.execute(query)
        except Exception as e:
            query='USE studentmanagementsystem'
            mycursor.execute(query)
        messagebox.showinfo('Success', 'Database Created and Connected',parent=connectWindow)
        connectWindow.destroy()
        addStudentButton.config(state=NORMAL)
        searchStudentButton.config(state=NORMAL)
        deleteStudentButton.config(state=NORMAL)
        uploadStudentButton.config(state=NORMAL)
        showStudentButton.config(state=NORMAL)
        exportDataButton.config(state=NORMAL)  

    connectWindow=Toplevel()
    connectWindow.grab_set()
    connectWindow.geometry('470x250+730+230')
    connectWindow.title('Connect Database')
    connectWindow.resizable(0,0)

    hostnameLabel=Label(connectWindow,text='Hostname:',font=('times new roman',15,'bold'))
    hostnameLabel.grid(row=0,column=0,padx=20,pady=15, sticky='w')

    hostEntry=Entry(connectWindow,font=('times new roman',15,'bold'),bd=2, width=22)
    hostEntry.grid(row=0,column=1,pady=15,padx=20)

    usernameLabel=Label(connectWindow,text='Username:',font=('times new roman',15,'bold'))
    usernameLabel.grid(row=1,column=0,padx=20,pady=15, sticky='w')

    userEntry=Entry(connectWindow,font=('times new roman',15,'bold'),bd=2)
    userEntry.grid(row=1,column=1,pady=15,padx=20)

    passwordLabel=Label(connectWindow,text='Password:',font=('times new roman',15,'bold'))
    passwordLabel.grid(row=2,column=0,padx=20,pady=15)

    passwordEntry=Entry(connectWindow,font=('times new roman',15,'bold'),bd=2)
    passwordEntry.grid(row=2,column=1,pady=15,padx=20)

    connectButton=ttk.Button(connectWindow,text='Connect',command=connect)
    connectButton.grid(row=3,columnspan=2,pady=15)


count=0
text=''
def slider():
    global text,count
    if count==len(s):
        count=0
        text=''
    text=text+s[count]
    sliderLabel.config(text=text)
    count+=1
    sliderLabel.after(300,slider)


def clock():
    date=time.strftime('%d/%m/%Y')
    currenttime=time.strftime('%H:%M:%S')
    datetimeLabel.config(text=f'  Date:{date}\nTime:{currenttime}')
    datetimeLabel.after(1000,clock)


root=ttkthemes.ThemedTk()

root.get_themes()

root.set_theme('breeze')

root.geometry('1174x800+0+0')
root.resizable(0,0)
root.title('Student Management System')

datetimeLabel=Label(root,font=('times new roman',18,'bold'))
datetimeLabel.place(x=5,y=5)
clock()
s='Student Management System'
sliderLabel=Label(root,font=('arial',28,'italic bold'),width=30)
sliderLabel.place(x=200,y=0)
slider()

connectButton=ttk.Button(root,text='Connect to Database',command=connect_database)
connectButton.place(x=980,y=10)

leftFrame=Frame(root,bg='lightblue')
leftFrame.place(x=30,y=80,width=300,height=700)

logo_image=PhotoImage(file='studentlogo.png',master=root)
logo_Label=Label(leftFrame,image=logo_image)
logo_Label.grid(row=0,column=1,padx=90,pady=40)

addStudentButton=ttk.Button(leftFrame,text='Add Student',width=20,state=DISABLED,command=lambda: add_Student())
addStudentButton.grid(row=1,column=1,pady=20)

searchStudentButton=ttk.Button(leftFrame,text='Search Student',width=20,state=DISABLED,command=lambda: search_Student())
searchStudentButton.grid(row=2,column=1,pady=20)

deleteStudentButton=ttk.Button(leftFrame,text='Delete Student',width=20,state=DISABLED)
deleteStudentButton.grid(row=3,column=1,pady=20)

uploadStudentButton=ttk.Button(leftFrame,text='Upload Student Data',width=20,state=DISABLED)
uploadStudentButton.grid(row=4,column=1,pady=20)

showStudentButton=ttk.Button(leftFrame,text='Show Student Data',width=20,state=DISABLED)
showStudentButton.grid(row=5,column=1,pady=20)

exportDataButton=ttk.Button(leftFrame,text='Export Data',width=20,state=DISABLED)
exportDataButton.grid(row=6,column=1,pady=20)

exitButton=ttk.Button(leftFrame,text='Exit',width=20)
exitButton.grid(row=7,column=1,pady=20)

rightFrame=Frame(root,bg='lightblue')
rightFrame.place(x=350,y=80,width=820,height=700)

scrollbarX=Scrollbar(rightFrame,orient=HORIZONTAL)
scrollbarY=Scrollbar(rightFrame,orient=VERTICAL)

studentTable=ttk.Treeview(rightFrame,columns=('Id','Name','Mobile No','Email','Address','Gender','DOB','Added Date','Added Time'),xscrollcommand=scrollbarX.set,yscrollcommand=scrollbarY.set)

scrollbarX.config(command=studentTable.xview)
scrollbarY.config(command=studentTable.yview)

scrollbarX.pack(side=BOTTOM,fill=X)
scrollbarY.pack(side=RIGHT,fill=Y)

studentTable.pack(fill=BOTH,expand=1)

studentTable.heading('Id',text='Id')
studentTable.heading('Name',text='Name')    
studentTable.heading('Mobile No',text='Mobile No')
studentTable.heading('Email',text='Email')
studentTable.heading('Address',text='Address')
studentTable.heading('Gender',text='Gender')
studentTable.heading('DOB',text='DOB')
studentTable.heading('Added Date',text='Added Date')
studentTable.heading('Added Time',text='Added Time')

studentTable.config(show='headings')
root.mainloop()
