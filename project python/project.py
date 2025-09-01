# from tkinter import *
# root=Tk()
# root.title("Login")
# # root.geometry("300x300")
# root.maxsize(width=300,height=300)      
# root.minsize(width=300,height=200)       
# root.resizable(0,0)                   # 0,0, or false,false means the same size/ 1,1 or true,true means the same size
# Label(text='facebook').pack(side=LEFT)
# Entry()
# mainloop()


# from tkinter import *
# root=Tk()
# name=Label(root,text='Name').grid(row=0,column=0)
# e1=Entry(root).grid(row=0,column=1)
# password=Label(root,text='Password').grid(row=1,column=0)
# e2=Entry(root,).grid(row=1,column=1)
# submit=Button(root,text='Submit').grid(row=4,column=1)   
# root.mainloop()


# from tkinter import *
# top=Tk()
# top.geometry("450x250")

# name=Label(top,text='Name').place(x=30,y=50)
# address=Label(top,text='Address').place(x=30,y=90)
# contact=Label(top,text='Contact').place(x=30,y=130)
# e1=Entry(top).place(x=80,y=50)
# e2=Entry(top).place(x=80,y=90)
# e3=Entry(top).place(x=95,y=130)
 
# top.mainloop()

# from tkinter import *
# form=Tk()
# form.title("Registration")
# form.geometry("400x300")
# form.maxsize(width=400,height=300)
# form.minsize(width=400,height=300)
# Label(form,text='First Name').place(x=30,y=50)
# Label(form,text='Last Name').place(x=30,y=90)
# Label(form,text='Email').place(x=30,y=130)
# Label(form,text='Phone').place(x=30,y=170)
# e1=Entry(form).place(x=120,y=50)
# e2=Entry(form).place(x=120,y=90)    
# e3=Entry(form).place(x=120,y=130)
# e4=Entry(form).place(x=120,y=170)
# Button(form,text='Register',width=10).place(x=150,y=220)

# form.mainloop()


# from tkinter import *
# root = Tk()
# root.geometry("500x500")
# ent=Text()          
# ent.pack()
# lbl=Label(text='')
# lbl.pack()
# def sum():
#    lbl.config(text=ent.get(1.0, END))  
# btn=Button(text='Submit',command=sum)
# btn.pack()
# root.mainloop()



# from tkinter import *
# root = Tk()
# root.geometry("500x500")
# r1=Radiobutton(text='Male',value=0)  
# r1.pack()                 
# r2=Radiobutton(text='Female',value=1)  
# r2.pack()
# r3=Radiobutton(text='others',value=2) 
# r3.pack() 
# lbl=Label(text='')
# lbl.pack()
# def sum():
#    lbl.config(text=ent.get(1.0))  # Get text from the Text widget
#    ent.delete(0, END) 
# btn=Button(text='Submit',command=sum)
# btn.pack()
# root.mainloop()




# from tkinter import *
# root = Tk()
# root.geometry("500x500")
# r1=Radiobutton(text='Male',value=0)  
# r1.pack()                 
# r2=Radiobutton(text='Female',value=1)  
# r2.pack()
# r3=Radiobutton(text='others',value=2) 
# r3.pack() 
# lbl=Label(text='')
# lbl.pack()
# btn=Button(text='Submit',command=sum)
# btn.pack()
# root.mainloop()


# from tkinter import *
# root = Tk()
# root.geometry("500x500")
# def gender():
#     lbl.config(text=r.get())  
# r=IntVar()  
# r1=Radiobutton(text='Male',value=0,variable=r,command=gender)  
# r1.pack()                 
# r2=Radiobutton(text='Female',value=1,variable=r,command=gender)  
# r2.pack()
# r3=Radiobutton(text='others',value=2,variable=r,command=gender) 
# r3.pack() 
# lbl=Label(text='')
# lbl.pack()
# root.mainloop()


# from tkinter import *
# root = Tk()
# root.geometry("500x500")
# def gender():
#     lbl.config(text=r.get())  
#     if r.get() == 0:
#         lbl.config(text='You have selected Male')
#     elif r.get() == 1:
#         lbl.config(text='You have selected Female')
#     elif r.get() == 2:
#         lbl.config(text='You have selected Others')
# r=IntVar()  
# r1=Radiobutton(text='Male',value=0,variable=r,command=gender)  
# r1.pack()                 
# r2=Radiobutton(text='Female',value=1,variable=r,command=gender)  
# r2.pack()
# r3=Radiobutton(text='others',value=2,variable=r,command=gender) 
# r3.pack() 
# lbl=Label(text='')
# lbl.pack()
# root.mainloop()


# from tkinter import *

# root = Tk()
# root.geometry("500x500")


# def sports():
#     selected = []
#     if r1_var.get():
#         selected.append("Basketball")
#     if r2_var.get():
#         selected.append("Football")
#     lbl.config(text="You have selected: " + ", ".join(selected) if selected else "You have selected nothing")

# r1_var = IntVar()
# r2_var = IntVar()

# r1 = Checkbutton(text="Basketball", variable=r1_var, command=sports)
# r1.pack()

# r2 = Checkbutton(text="Football", variable=r2_var, command=sports)
# r2.pack()

# lbl = Label(text='')
# lbl.pack()

# root.mainloop()


# from tkinter import *

# root = Tk()
# root.geometry("500x500")

# def submit():
#     lbl.config(text=password_entry.get())

# def toggle_password():
#     if show_var.get() == 1:
#         password_entry.config(show='') 
#     else:
#         password_entry.config(show='*') 

# Label(text="Enter Password:").pack(pady=10)
# password_entry = Entry(show='*')
# password_entry.pack()

# show_var = IntVar()
# show_cb = Checkbutton(text="Show Password", variable=show_var, command=toggle_password)
# show_cb.pack()

# submit_btn = Button(text="Submit", command=submit)
# submit_btn.pack(pady=10)

# lbl = Label(text="")
# lbl.pack()

# root.mainloop()


# from tkinter import *
# root = Tk()
# root.geometry("300x300")
# root.resizable(0, 0)  
# length=Entry()
# length.pack()
# breath=Entry()
# breath.pack()
# lbl=Label(text='')
# lbl.pack()
# def area_of_rectangle():
#     area= int(length.get()) * int(breath.get())
#     lbl.config(text=area)
#     length.delete(0, END)
#     breath.delete(0, END)
# btn=Button(text='Calculate Area',command=area_of_rectangle)
# btn.pack()
# root.mainloop()


# from tkinter import *

# root = Tk()
# root.title("Login Page")
# root.configure(bg='lightblue')
# root.geometry("300x300")
# root.resizable(0, 0)

# def show_login():
#     register_email_label.pack_forget()
#     register_email.pack_forget()
#     register_password_label.pack_forget()
#     register_password.pack_forget()
#     submit_register_btn.pack_forget()
#     back_to_login_btn.pack_forget()

#     login_username_label.pack(pady=5)
#     login_username.pack()
#     login_password_label.pack(pady=5)
#     login_password.pack()
#     login_btn.pack(pady=10)
#     switch_to_register_btn.pack()

# def show_register():

#     login_username_label.pack_forget()
#     login_username.pack_forget()
#     login_password_label.pack_forget()
#     login_password.pack_forget()
#     login_btn.pack_forget()
#     switch_to_register_btn.pack_forget()

#     register_email_label.pack(pady=5)
#     register_email.pack()
#     register_password_label.pack(pady=5)
#     register_password.pack()
#     submit_register_btn.pack(pady=10)
#     back_to_login_btn.pack()

# login_username_label = Label(root, text="Username", bg='lightblue')
# login_username = Entry(root)

# login_password_label = Label(root, text="Password", bg='lightblue')
# login_password = Entry(root, show="*")

# login_btn = Button(root, text='Login', bg='white')

# switch_to_register_btn = Button(root, text='Create account', command=show_register, bg='white')

# register_email_label = Label(root, text="Email", bg='lightblue')
# register_email = Entry(root)

# register_password_label = Label(root, text="Password", bg='lightblue')
# register_password = Entry(root, show="*")

# submit_register_btn = Button(root, text='Register', bg='white')

# back_to_login_btn = Button(root, text='Back to Login', command=show_login, bg='white')

# show_login()

# root.mainloop()



# fruits = ['apple','banana', 'orange']
# filename = 'a.txt'
# try:
#     f=open(filename,'x')
# except:
#     print(f"File {filename} already exists. Appending to the file instead.")
#     f=''
# else:
#     f.writelines(fruits)
# finally:
#     if f:
#         f.close()


# fruits = ['programming\n', 'function\n', 'class\n']
# with open('fruits.txt', 'w') as f:
#     for fruit in fruits:
#         f.write(fruit + '\n')  

# filename = 'a.txt'
# f=open(filename,'w')
# f.writelines(fruits)
# f.close()

# filename = 'a.txt'
# new_file = []
# f=open(filename,'r')
# for line in f:
#     c=line.strip()  # remove leading and trailing whitespace
#     new_file.append(c)
# print(new_file)
# f.close()

# filename = 'a.txt'
# new_file = []
# f=open(filename,'w+')
# f.seek(0)  
# print(f.read())
# f.write('program')
# f.close()



filename ='softwarica.txt'
new_file = []
f=open(filename,'r')
