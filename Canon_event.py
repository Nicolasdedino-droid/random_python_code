import tkinter as tk
from tkinter import messagebox
from tkinter import *

class login(tk.Tk):
    def __init__(self):
        super().__init__()
        self.geometry('500x500')
        self.title('Login screen! :P')
        #Future variable
        self.count = 0
        
        #Labels
        self.label = Label(text='Login screen.')
        self.name_txt = Label(text='Username:')
        self.password_txt = Label(text='Password:')
           
        #Entrys
        self.username_entry = Entry()
        self.password_entry = Entry(show='*')
        
        #Buttons
        self.button = Button(text='Login!', command=self.check_login)
        

                
        #Packs and places:
            #Labels
        self.label.pack()
        self.name_txt.pack()
        self.password_txt.pack()
        self.name_txt.place(x=0, y=75)
        self.password_txt.place(x=0, y=125)
            #Entrys
        self.username_entry.pack()
        self.password_entry.pack()
        self.username_entry.place(x=235, y=75)
        self.password_entry.place(x=235, y=125)
            #Buttons
        self.button.pack()
        self.button.place(x=250, y=325)
        
    def check_login(self):
        #Get the value of entry
        get_username = self.username_entry.get()
        get_password = self.password_entry.get()
        
        #Conditionals
        if get_username == 'admin' and get_password == '123':
            self.destroy()
           
        elif get_username == 'admin':
            self.name_txt.config(text='Correct username!')
        elif get_password == '123':
            self.password_txt.config(text='Correct password!')    
        else:
            self.count += 1
            self.label.config(text=f'Wrong name or password. (tries: {self.count})')
        
                        
if __name__ == '__main__':
    app = login()
    app.mainloop()