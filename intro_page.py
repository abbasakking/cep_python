from tkinter import *
from tkinter import messagebox
import tkinter as tk
from PIL import Image, ImageTk


class IntroductionPage:
    def __init__(self):
        window = tk.Tk()
        window.title("People Movers Transit")
        window.geometry("925x500")
        window.configure(bg="#ADD8E6")
        window.resizable(False, False)
        heading = Label(window, text="    Welcome to", font=("Arial", 24, "bold"), bg="#ADD8E6")
        heading.place(x=360, y=30)
        # Create a heading
        heading2 = Label(window, text="People Movers Transit!", font=("Arial", 24, "bold"), bg="#ADD8E6")
        heading2.place(x=310, y=80)

        # Create a frame to hold the images
        frame = Frame(window, width=800, height=300, bg="#ADD8E6")
        frame.place(x=50, y=120)

        # Add 3 images to the frame
        self.image = Image.open("cep image 3.webp")
        self.resized_image = self.image.resize((250, 250))  # Adjust size as needed (width, height)
        self.background_image = ImageTk.PhotoImage(self.resized_image)
        label1=Label(frame,image=self.background_image,bg="#ADD8E6")
        label1.place(x=50, y=50)

        self.image2 = Image.open("cep image 4.webp")
        self.resized_image2 = self.image2.resize((250,250))  # Adjust size as needed (width, height)
        self.background_image2 = ImageTk.PhotoImage(self.resized_image2)
        label2=Label(frame,image=self.background_image2,bg="#ADD8E6")
        label2.place(x=300, y=50)
       

        self.image3 = Image.open("cep image 5.webp")
        self.resized_image3 = self.image3.resize((250,250))  # Adjust size as needed (width, height)
        self.background_image3 = ImageTk.PhotoImage(self.resized_image3)
        label1=Label(frame,image=self.background_image3,bg="#ADD8E6")
        label1.place(x=550, y=50)

        # Create a "Let's Start" button
        def start_button_clicked():
            window.destroy()
            import databases2
            e=databases2.Login()
            
        start_button = Button(window, text="Let's Start", font=("Arial", 18), bg="#C6F4D6", fg="black", command=start_button_clicked)
        start_button.place(x=400, y=430)

        window.mainloop()

if __name__ == "__main__":
    introduction_page = IntroductionPage()