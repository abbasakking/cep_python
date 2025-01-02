from tkinter import *
from tkinter import messagebox
import tkinter as tk
from PIL import Image, ImageTk
import mysql.connector

# Database connection configuration
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'abbaskhi2024',
    'database': 'usersignup'
}

class SignupWindow:
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Signup")
        self.window.geometry("925x500")
        self.window.configure(bg="#FFFFFF")
        self.window.resizable(False, False)
        
        # Load background image and assign it to a class-level variable
        self.background_image = ImageTk.PhotoImage(Image.open("login.png"))
        background_label = tk.Label(self.window, image=self.background_image,bg="#FFFFFF")
        background_label.place(x=50, y=90)
        
        # Create frame for input fields
        frame = Frame(self.window, width=350, height=500, bg="white")
        frame.place(x=480, y=50)

        heading = Label(frame, text="Sign up", fg="#57a1f8", bg="white", font=("Microsoft Yahei UI Light", 23, "bold"))
        heading.place(x=100, y=5)

        # Entry fields
        self.name = Entry(frame, width=25, fg="black", border=0, bg="white", font=("Microsoft Yahei UI Light", 11))
        self.name.place(x=30, y=80)
        self.name.insert(0, "Name")
        self.name.bind("<FocusIn>", self.on_name_focus_in)
        self.name.bind("<FocusOut>", self.on_name_focus_out)
        Frame(frame, width=295, height=2, bg="black").place(x=25, y=107)

        self.user = Entry(frame, width=25, fg="black", border=0, bg="white", font=("Microsoft Yahei UI Light", 11))
        self.user.place(x=30, y=140)
        self.user.insert(0, "Username")
        self.user.bind("<FocusIn>", self.on_username_focus_in)
        self.user.bind("<FocusOut>", self.on_username_focus_out)
        Frame(frame, width=295, height=2, bg="black").place(x=25, y=167)

        self.password = Entry(frame, width=25, fg="black", border=0, bg="white", font=("Microsoft Yahei UI Light", 11))
        self.password.place(x=30, y=200)
        self.password.insert(0, "Password")
        self.password.bind("<FocusIn>", self.on_password_focus_in)
        self.password.bind("<FocusOut>", self.on_password_focus_out)
        Frame(frame, width=295, height=2, bg="black").place(x=25, y=227)

        self.gmail = Entry(frame, width=25, fg="black", border=0, bg="white", font=("Microsoft Yahei UI Light", 11))
        self.gmail.place(x=30, y=260)
        self.gmail.insert(0, "Gmail")
        self.gmail.bind("<FocusIn>", self.on_gmail_focus_in)
        self.gmail.bind("<FocusOut>", self.on_gmail_focus_out)
        Frame(frame, width=295, height=2, bg="black").place(x=25, y=287)

        # Create sign-up button
        Button(frame, width=39, pady=7, text="Sign up", bg="#57a1f8", fg="white", border=0,
               command=self.entry).place(x=35, y=337)

        label = Label(frame, text="I have an account", fg="black", bg="white", font=("Microsoft Yahei UI Light", 9))
        label.place(x=90, y=390)
        
            
        signin = Button(frame, width=6, text="Sign in", border=0, bg="white", cursor="hand2", fg="#57a1f8",command=lambda:self.nextbutton())
        signin.place(x=200, y=390)
        self.window.mainloop()  
    # Function for "Name" field
    def on_name_focus_in(self, event):
        if self.name.get() == "Name":  # Clear placeholder
            self.name.delete(0, END)

# Function for "Username" field
    def on_username_focus_in(self, event):
        if self.user.get() == "Username":  # Clear placeholder
           self.user.delete(0, END)

# Function for "Password" field
    def on_password_focus_in(self, event):
        if self.password.get() == "Password":  # Clear placeholder and enable masking
           self.password.delete(0, END)
           self.password.config(show="*")  # Enable password masking

# Function for "Gmail" field
    def on_gmail_focus_in(self, event):
        if self.gmail.get() == "Gmail":  # Clear placeholder
           self.gmail.delete(0, END)
 
    # Function for "Name" field
    def on_name_focus_out(self, event):
        if not self.name.get():  # Restore placeholder if empty
           self.name.insert(0, "Name")

# Function for "Username" field
    def on_username_focus_out(self, event):
        if not self.user.get():  # Restore placeholder if empty
           self.user.insert(0, "Username")

# Function for "Password" field
    def on_password_focus_out(self, event):
        if not self.password.get():  # Restore placeholder if empty
            self.password.insert(0, "Password")
            self.password.config(show="")  # Disable masking for the placeholder

# Function for "Gmail" field
    def on_gmail_focus_out(self, event):
        if not self.gmail.get():  # Restore placeholder if empty
           self.gmail.insert(0, "Gmail")
         
                         
    def entry(self):
        name = self.name.get()
        username = self.user.get()
        gmail = self.gmail.get()
        password = self.password.get()

        if not name or not username or not gmail or not password:
            messagebox.showwarning("Input Error", "All fields are required!")
            return
        try:
            connection = mysql.connector.connect(**db_config)
            cursor = connection.cursor()
            if connection.is_connected():
                insert_query = "INSERT INTO members (name, username, gmail, password) VALUES (%s, %s, %s, %s)"
                cursor.execute(insert_query, (name, username, gmail, password))
                connection.commit()

                # Show success message
                messagebox.showinfo("Success", "Data inserted successfully!")
                
            
            cursor.close()
            connection.close()
            import sub 
            sub.subscription(name)

        except mysql.connector.Error as err:
            messagebox.showerror("Connection Error", f"Error: {err}")
    def nextbutton(self):
            self.window.destroy()
            Login()

    
class Login:
    
    def __init__(self):
        self.window = tk.Tk()
        self.window.title("Login")
        self.window.geometry("925x500")
        self.window.configure(bg="#FFFFFF")
        self.window.resizable(False, False)
       
        self.background_image = ImageTk.PhotoImage(Image.open("cep image 2c.png"))
        self.background_label = tk.Label(self.window, image=self.background_image,bg="#FFFFFF")
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)
 
        self.outer2 = Frame(self.window, background="green", borderwidth=1)
        self.outer2.pack(padx=5, pady=5)
        self.frame=Frame(self.outer2,width=350,height=300,bg="white")
        self.outer2.place(x=480,y=70)
        self.frame.pack(padx=3, pady=3)

        self.heading=Label(self.frame,text="Sign in",fg="#57a1f8",bg="white",font=("Mircosoft Yahei UI Light",23,"bold"))
        self.heading.place(x=100,y=5)
        self.user =Entry(self.frame,width=25,fg="black",border=0,bg="white",font=("Mircosoft Yahei UI Light",11))
        self.user.place(x=30,y=80)
        self.user.insert(0,"Username")
        self.user.bind("<FocusIn>", self.on_username_focus_in)
        self.user.bind("<FocusOut>", self.on_username_focus_out)
        Frame(self.frame,width=295,height=2,bg="black").place(x=25,y=107)
        self.password =Entry(self.frame,width=25,fg="black",border=0,bg="white",font=("Mircosoft Yahei UI Light",11))
        self.password.place(x=30,y=140)
        self.password.insert(0,"Password")
        self.password.bind("<FocusIn>", self.on_focus_in)
        self.password.bind("<FocusOut>", self.on_focus_out)
        
        Frame(self.frame,width=295,height=2,bg="black").place(x=25,y=167)
        Button (self.frame,width=39,pady=7,text="Sign up",bg="#57a1f8",fg="white",border=0,
        command=lambda:self.verify_user()).place(x=35,y=204)
        self.label=Label(self.frame,text="I don't have an account?",fg="black",bg="White",font=("Mircosoft Yahei UI Light",9))
        self.label.place(x=80,y=270)
        Button(self.frame,width=6,text="Sign in",border=0,bg="white",cursor="hand2",fg="#57a1f8",command=lambda:self.siginbutton()).place(x=220,y=269)
      

        self.outer = Frame(self.window, background="red", borderwidth=1)
        self.outer.pack(padx=5, pady=5)
        self.frame2 = Frame(self.outer, width=350, height=300, bg="white")
        self.heading2=Label(self.frame2,text="Continue as a guest",fg="#57a1f8",bg="white",font=("Mircosoft Yahei UI Light",23,"bold"))
        self.heading2.place(x=33,y=125)
        self.frame2.pack(padx=3, pady=3)
        self.outer.place(x=70,y=70)
        
        Button (self.frame2,width=25,pady=7,text="Next",bg="#57a1f8",fg="white",border=0,command=lambda: self.nextbutton()).place(x=150,y=250)
        self.window.mainloop()
    def on_focus_in(self,event):
        if self.password.get() == "Password":
           self.password.delete(0, END)
           self.password.config(show="*")
    def on_focus_out(self,event):
        if self.password.get() == "":
           self.password.insert(0, "Password")
           self.password.config(show="")
    def on_username_focus_in(self,event):
        if self.user.get() == "Username":
            self.user.delete(0, END)
    def on_username_focus_out(self,event):
        if self.user.get() == "":
           self.user.insert(0, "Username")       
    def verify_user(self):

        username = self.user.get()
        password = self.password.get()
        if not username or not password:
           messagebox.showwarning("Input Error", "Both fields are required!")
           return
        try:
           connection = mysql.connector.connect(**db_config)
           cursor = connection.cursor()
           cursor.execute("SELECT name,password FROM members WHERE username = %s", (username,))
           result = cursor.fetchone()

           if result:
              name = result[0]
              stored_password=result[1]  # Directly fetch the stored password
            
            # Check if the password matches
              if password == stored_password:
                  messagebox.showinfo("Login Successful", f"Welcome {name} !")
                  self.window.destroy()
                  import demo7
                  demo7.Option()
                # Proceed to the next part of your application
              else:
                messagebox.showwarning("Login Failed", "Incorrect password.")
           else:
              messagebox.showwarning("Login Failed", "Username not found.")

           cursor.close()
           connection.close()
        except mysql.connector.Error as err:
            messagebox.showerror("Connection Error", f"Error: {err}")
    def nextbutton(self):
        self.window.destroy()
        import route_making
        route_making.TransportGUI()
    def siginbutton(self):
        self.window.destroy()
        SignupWindow()    
if __name__ == "__main__":
    Login()
