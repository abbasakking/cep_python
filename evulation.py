import tkinter as tk


class TransitApp:
    def __init__(self, cost=0,statements=[],message="",message2=""):
        # Set up the main window
        self.window = tk.Tk()
        self.window.title("People Movers Transit")
        self.window.geometry("925x500")
        self.window.configure(bg="#ADD8E6")  # Light blue background for the window
        j=1
        # Create a frame for labels within the main window
        label_frame = tk.Frame(self.window, bg="#FFFFFF")  # Light blue background for the frame
        label_frame.place(x=50, y=50)  # Adjust position of the frame as needed
        if cost != 0:
            self.cash = tk.Label(label_frame, text="Cost: Rs." + str(cost), font=("Arial", 15, "bold"), bg="#FFFFFF")
            self.cash.grid(row=0, column=0, sticky="w", pady=5)
        
        # Add labels to the frame
            
        for i in statements:
            self.cash = tk.Label(label_frame, text=i , font=("Arial", 15, "bold"), bg="#FFFFFF")
            self.cash.grid(row=j, column=0, sticky="w", pady=5)
            j+=1
        

        self.availability_label = tk.Label(label_frame, text=message, font=("Arial", 15, "bold"), bg="#FFFFFF")
        self.availability_label.grid(row=j+1, column=0, sticky="w", pady=5)
        if message2:
            self.availability_label2 = tk.Label(label_frame, text=message2, font=("Arial", 15, "bold"), bg="#FFFFFF")
            self.availability_label2.grid(row=j+2, column=0, sticky="w", pady=5)
        else:
            self.payment_label3 = tk.Label(label_frame, text="Pay your cash as per your respected route", font=("Arial", 15, "bold"), bg="#FFFFFF")
            self.payment_label3.grid(row=j+2, column=0, sticky="w", pady=5)
        self.map_button = tk.Button(label_frame, text="Show Routes", font=("Arial", 15), bg="#E6E6FA", fg="black",command=lambda:self.map())
        self.map_button.grid(row=j+3, column=0, sticky="w", pady=5)
        # Next button placed outside the frame for navigation
        self.next_button = tk.Button(self.window, text="  Next  ", font=("Arial", 18), bg="#C6F4D6", fg="black",command=lambda:self.next())
        self.next_button.place(x=800, y=420)
        self.back_button = tk.Button(self.window, text="  back  ", font=("Arial", 18), bg="#C6F4D6", fg="black",command=lambda:self.back())
        self.back_button.place(x=50, y=420)
        self.window.mainloop()
    def next(self):
        self.window.destroy()
        import end_page
        end_page.end_page()
    def back(self):
        self.window.destroy()
        import route_making
        route_making.TransportGUI()
    def map(self):
       
        import webbrowser
        webbrowser.open("https://www.google.com/maps/d/u/0/edit?mid=1TGQQqnIVo3lGXRgTDiDVpwkEgjY8Skc&ll=24.995256705320713%2C66.85486726139239&z=11")            
if __name__ == "__main__":
    app = TransitApp(cost=150)
