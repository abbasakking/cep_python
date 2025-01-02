import tkinter as tk
from PIL import Image, ImageTk
from tkinter import Tk, Label


class Option:
   def __init__(self):
        
        self.window = Tk()
        self.window.title("Transport GUI")
        self.window.configure(bg="#87CEEB")  # Set background color to blue
        self.window.geometry("925x500")  # Set frame size to 420x420
        self.image_path = "cep image 1.png"
        self.image = Image.open(self.image_path)
        # Create frame to hold widgets
        self.background_image2 = ImageTk.PhotoImage(self.image)
        self.background_label = Label(self.window, image=self.background_image2)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)
        self.frame = tk.Frame(self.window, bg="#FFFFFF")  # Set frame background to white
        self.frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        # Create labels and dropdown menus for start and end routes
        tk.Label(self.frame, text="Start Route", bg="#FFFFFF", font=("Helvetica", 15), anchor="w").grid(row=0, column=0, padx=10, pady=10)
        self.start_route = tk.StringVar()
        self.start_route.set("Select Start Route")  # default value
        self.start_route_menu = tk.OptionMenu(self.frame, self.start_route,'2 Talwar', '3 Talwar',
        'Abdullah Shah Ghazi Mazar', 'Abul Hassan Isphahani Road', 'Aga Khan Hospital',  'Arts Council',
        'Askari-IV', 'Ayesha Manzil', 'Bagh Ibn E Qasim', 'Bahria Town', 'Bahria University',  'Baldia',
        'Banaras', 'Baqai University', 'Bhains Colony More', 'Bolton Market', 'CBM University',
        'Cantt Station', 'Chowkundi More', 'City Court', 'Civil Hospital', 'Clifton', 'Colony Gate',
        'DHA Phase 2', 'DHA Phase 6', 'DHA Phase 7', 'Dalmia Road', 'Damba Goth', 'Darul Sehat Hospital',
        'Dawood Engineering University', 'Dockyard', 'Dolmen Mall', 'Drigh Road Station', 'FTC','Fast University', 
        'Fawara Chowk', 'Fawwara Chowk', 'Fisheries', 'Five Star Chowrangi', 'Frere Hall',
        'Garden', 'Gulistan-e-Johar', 'Gulshan Chowrangi', 'Gulshan-e-Maymar', 'Gurumandir',
        'Hyderi',  'I.I.Chundrigar', 'Indus Hospital', 'Islamia College', 'Jail Chowrangi',
        'Jehangir Road', 'Jinnah Ave',  'Johar Chowrangi', 'Johar Morr', 'KDA Chowrangi',
        'KPT Interchange', 'Kamran Chowrangi',  'Karimabad Bridge', 'Karsaz', 'Khayaban e Ittehad',
        'Korangi Crossing', 'Laal Kothi', 'Laloo Khait',  'Lasbela', 'Liaquat National Hospital','Liaquatabad',
        'Liaquatabad No. 10', 'Light House', 'Askari 5 Malir cantt', 'Main Gate Askari 6','OD Bus stop', 'Malir Halt',
        'Manzil Pump', 'Mausamiyat Chowrangi','Metropole', 'Millennium Mall', 'Mobile Marke', 'Model Mor', 
        'Nagan Chowrangi', 'Nata Khan Bridge',  'National Highway 5', 'National Stadium','Nazimabad No. 4',
        'Nazimabad No. 7', 'Nipa Chowrangi',  'North Karachi', 'Numaish', 'Nursery', 'Ocean Mall',
        'Orangi Town', 'PAF Base Faisal', 'PIB Colony',  'PIDC', 'PSO Head Office',
        'People Secretariat Chowrangi', 'Port Bin Qasim More', 'Quaidabad',  'Regent Plaza', 'SITE Area',
        'Saddar', 'Safoora Chowrangi', 'Seaview Clock Tower', 'Shaheen Complex',  'Sohrab Goth','Steel Mill More',
        'Surjani Town', 'Tank Chowk', 'Teen Hati', 'Toll Plaza','Tower','UP Morr','Urdu Bazar','Water Pump'
                                              )
        self.start_route_menu.grid(row=0, column=1, padx=10, pady=20)
        self.start_route_menu.config(width=20,font=("Helvetica", 15),bg="#FFFFFF") 
        tk.Label(self.frame, text="", bg="#FFFFFF").grid(row=9, column=0, columnspan=2)  # Add an empty row to create space between start and end routes
        # now for the end route 
        tk.Label(self.frame, text="End Route", bg="#FFFFFF", font=("Helvetica", 15), anchor="w").grid(row=2, column=0, padx=10, pady=10)
        self.end_route = tk.StringVar()
        self.end_route.set("Select End Route")  # default value
        self.end_route_menu = tk.OptionMenu(self.frame, self.end_route,'2 Talwar', '3 Talwar',
        'Abdullah Shah Ghazi Mazar', 'Abul Hassan Isphahani Road', 'Aga Khan Hospital',  'Arts Council',
        'Askari-IV', 'Ayesha Manzil', 'Bagh Ibn E Qasim', 'Bahria Town', 'Bahria University',  'Baldia',
        'Banaras', 'Baqai University', 'Bhains Colony More', 'Bolton Market', 'CBM University',
        'Cantt Station', 'Chowkundi More', 'City Court', 'Civil Hospital', 'Clifton', 'Colony Gate',
        'DHA Phase 2', 'DHA Phase 6', 'DHA Phase 7', 'Dalmia Road', 'Damba Goth', 'Darul Sehat Hospital',
        'Dawood Engineering University', 'Dockyard', 'Dolmen Mall', 'Drigh Road Station', 'FTC','Fast University', 
        'Fawara Chowk', 'Fawwara Chowk', 'Fisheries', 'Five Star Chowrangi', 'Frere Hall',
        'Garden', 'Gulistan-e-Johar', 'Gulshan Chowrangi', 'Gulshan-e-Maymar', 'Gurumandir',
        'Hyderi',  'I.I.Chundrigar', 'Indus Hospital', 'Islamia College', 'Jail Chowrangi',
        'Jehangir Road', 'Jinnah Ave',  'Johar Chowrangi', 'Johar Morr', 'KDA Chowrangi',
        'KPT Interchange', 'Kamran Chowrangi',  'Karimabad Bridge', 'Karsaz', 'Khayaban e Ittehad',
        'Korangi Crossing', 'Laal Kothi', 'Laloo Khait',  'Lasbela', 'Liaquat National Hospital','Liaquatabad',
        'Liaquatabad No. 10', 'Light House', 'Askari 5 Malir cantt', 'Main Gate Askari 6','OD Bus stop', 'Malir Halt',
        'Manzil Pump', 'Mausamiyat Chowrangi','Metropole', 'Millennium Mall', 'Mobile Marke', 'Model Mor', 
        'Nagan Chowrangi', 'Nata Khan Bridge',  'National Highway 5', 'National Stadium','Nazimabad No. 4',
        'Nazimabad No. 7', 'Nipa Chowrangi',  'North Karachi', 'Numaish', 'Nursery', 'Ocean Mall',
        'Orangi Town', 'PAF Base Faisal', 'PIB Colony',  'PIDC', 'PSO Head Office',
        'People Secretariat Chowrangi', 'Port Bin Qasim More', 'Quaidabad',  'Regent Plaza', 'SITE Area',
        'Saddar', 'Safoora Chowrangi', 'Seaview Clock Tower', 'Shaheen Complex',  'Sohrab Goth','Steel Mill More',
        'Surjani Town', 'Tank Chowk', 'Teen Hati', 'Toll Plaza','Tower','UP Morr','Urdu Bazar','Water Pump')
        self.end_route_menu.grid(row=2, column=1, padx=10, pady=20)
        self.end_route_menu.config(width=20,font=("Helvetica", 15),bg="#FFFFFF")
        
        tk.Label(self.frame, text="", bg="#FFFFFF", font=("Helvetica", 18))
        self.travel_time_label = tk.Label(self.frame, text="Travel Time: ", font=("Helvetica", 15),bg="#FFFFFF")
        self.travel_time_label.grid(row=3, column=0, padx=10, pady=10)

        # Create dropdown menu for travel time
        self.travel_time = tk.StringVar()
        self.travel_time.set("Select Travel Time")  # default value
        self.travel_time_menu = tk.OptionMenu(self.frame, self.travel_time, '06:30', '07:00', '07:30', 
        '08:00', '08:30', '09:00', '09:30', '10:00','10:30', '11:00', '11:30','12:00', '12:30', '13:00',
        '13:30', '14:00', '14:30', '15:00', '15:30', '16:00', '16:30', '17:00', '17:30', '18:00', 
        '18:30', '19:00', '19:30', '20:00', '20:30', '21:00', '21:30', '22:00' )
        self.travel_time_menu.grid(row=3, column=1, padx=10, pady=10)
        self.travel_time_menu.config(width=20,font=("Helvetica", 15),bg="#FFFFFF")

        # Create label to display travel time value
        tk.Label(self.frame, text="Day", bg="#FFFFFF", font=("Helvetica", 15), anchor="w").grid(row=4, column=0, padx=10, pady=10)
        self.Day_route = tk.StringVar()
        self.Day_route.set("Select Day")  # default value
        self.Day_route_menu = tk.OptionMenu(self.frame, self.Day_route,"Today","Tomorrow")
        self.Day_route_menu.grid(row=4, column=1, padx=10, pady=20)
        self.Day_route_menu.config(width=20,font=("Helvetica", 15),bg="#FFFFFF")

        # Create label to display travel time
        self.travel_time_label = tk.Button(self.frame, text="Next", bg="#FFFFFF", font=("Helvetica", 15),command=lambda:self.nextbutton())
        self.travel_time_label.grid(row=5, column=0, columnspan=2, padx=10, pady=10,sticky="e")
        self.travel_time_label.config(bg="#FFFFFF",width=10)
        self.travel_time_label = tk.Button(self.frame, text="back", bg="#FFFFFF", font=("Helvetica", 15),command=lambda: self.backbutton())
        self.travel_time_label.grid(row=5, column=0, columnspan=1, padx=10, pady=10,sticky="e")
        self.travel_time_label.config(bg="#FFFFFF",width=10)
        self.window.mainloop()

   def nextbutton(self):
        self.start=self.start_route.get()
        self.end=self.end_route.get()
        print(self.end,self.start)
        self.window.destroy()
        import demo2
        find=demo2.print_route(self.start,self.end) 
       
        amount=0
        import evulation
        
        self.time=self.travel_time.get()
        self.day=self.Day_route.get()
        import date
        self.sent=date.BusReservation()
        self.sent_message2=self.sent.book_seat(self.day,self.time)
        self.sent_message=self.sent.check_seat_availability(self.day,self.time)
        
        app=evulation.TransitApp(amount,find["Routes"],self.sent_message2,self.sent_message)
   def backbutton(self):
        self.window.destroy()
        import databases2
        databases2.Login()   
if __name__ == "__main__":
    Option()  # Create an instance of the Option class