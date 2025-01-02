
from tkinter import *
from tkinter import messagebox
import tkinter as tk
from PIL import Image, ImageTk

import date

class subscription:
    def __init__(self,name=""):
       
       self.window = tk.Tk()
       self.window.title("Details")
       self.window.geometry("925x500")
       self.window.configure(bg="light blue")
       self.window.resizable(False, False)
       self.frame = tk.Frame(self.window, bg="#FFFFFF")  
       self.frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER) 
       self.lab=Label(self.frame,text="Subscription page",font=("Helvetica", 20),bg="#FFFFFF",width=20).grid(row=2, column=0, padx=10, pady=10)
       self.lab2=Label(self.frame,text="Mr/Ms."+name,font=("Helvetica", 20),bg="#FFFFFF",width=20).grid(row=4, column=0, padx=10, pady=10)
       import date
       year=date.show_today_date()[0]
       month=date.show_today_date()[1]
      
       self.lab2=Label(self.frame,text="Subscription starts at "+str(month)+"/"+str(year),font=("Helvetica", 15),bg="#FFFFFF",width=25).grid(row=6, column=0, padx=5, pady=5)
       self.lab2=Label(self.frame,text="Subscription ends at "+str(month)+"/"+str(year+1),font=("Helvetica", 15),bg="#FFFFFF",width=25).grid(row=8, column=0, padx=5, pady=5)
       self.lab2=Label(self.frame,text="Enjoy unlimited free rides on our bus service",font=("Helvetica", 13,'bold'),bg="#FFFFFF",width=38).grid(row=10, column=0, padx=5, pady=5)
       self.lab2=Label(self.frame,text="for just a monthly fee of Rs. 999!",font=("Helvetica", 13,'bold'),bg="#FFFFFF",width=30).grid(row=12, column=0, padx=5, pady=5)
       self.button_frame = tk.Frame(self.frame, bg="#FFFFFF")
       self.button_frame.grid(row=14, column=0, padx=10, pady=10, sticky="we")

       self.frame.grid_columnconfigure(0, weight=1)


       self.print_button = tk.Button(self.button_frame, text="Print Card", bg="#FFFFFF", font=("Helvetica", 15), width=10,command=lambda:self.printcardbutton(name))
       self.print_button.pack(side="left", padx=10)

# Right-aligned "Pay Now" button
      # self.pay_button = tk.Button(self.button_frame, text="Pay Now", bg="#FFFFFF", font=("Helvetica", 15), width=10)
      # self.pay_button.pack(side="right", padx=10)
       self.window.mainloop()
    def printcardbutton(self,name):
        self.window.destroy()
        import printcard
        printcard.printcard(name)   
if __name__=="__main__":
    re=subscription()