import random
from tkinter import *
from tkinter import messagebox
import tkinter as tk
from PIL import Image, ImageTk

class printcard:
    def __init__(self,name=""):
       self.window = tk.Tk()
       self.window.title("Details")
       self.window.geometry("925x500")
       self.window.configure(bg="light blue")
       self.window.resizable(False, False)
       self.frame = tk.Frame(self.window, bg="#FFFFFF")  
       self.frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER) 
       self.lab=Label(self.frame,text="People movers transit",font=("Helvetica", 20),bg="#FFFFFF",width=20).grid(row=2, column=0, padx=10, pady=10)
       self.name_frame = tk.Frame(self.frame, bg="#FFFFFF")
       self.name_frame.grid(row=4, column=0, padx=5, pady=5, sticky="w")
       Label(self.name_frame, text="Mr/Ms."+name, font=("Helvetica", 13), bg="#FFFFFF", width=25).pack(side="left")
       import date
       year=date.show_today_date()[0]
       month=date.show_today_date()[1]
       self.valid_frame = tk.Frame(self.frame, bg="#FFFFFF")
       self.valid_frame.grid(row=6, column=0, padx=5, pady=5, sticky="w")
       Label(self.valid_frame, text="Valid until: " + str(month) + "/" + str(year + 1), font=("Helvetica", 13), bg="#FFFFFF", width=25).pack(side="left")

       
        
       self.card_frame = tk.Frame(self.frame, bg="#FFFFFF")
       self.card_frame.grid(row=8, column=0, padx=5, pady=5, sticky="w")
       Label(self.card_frame, text="Card no. " + str(self.cardno()), font=("Helvetica", 13), bg="#FFFFFF", width=25).pack(side="left")
       
       self.button_frame = tk.Frame(self.frame, bg="#FFFFFF")
       self.button_frame.grid(row=10, column=0, padx=10, pady=10, sticky="we")

       self.frame.grid_columnconfigure(0, weight=1)


       self.print_button = tk.Button(self.button_frame, text="Print Card", bg="#FFFFFF", font=("Helvetica", 15), width=10)
       self.print_button.pack(side="left", padx=10)


       self.pay_button = tk.Button(self.button_frame, text="Back to sign in", bg="#FFFFFF", font=("Helvetica", 15), width=15,command=lambda:self.siginbutton())
       self.pay_button.pack(side="right", padx=10)
       self.window.mainloop()
    def cardno(self):
        four_digit_number = random.randint(1000, 9999)
        return four_digit_number 
    def siginbutton(self):
        self.window.destroy()
        import databases2
        databases2.Login()  
if __name__=="__main__":
    re=printcard()       
