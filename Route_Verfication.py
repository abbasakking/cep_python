import tkinter as tk
import demo
import mysql.connector
from tkinter import messagebox
from PIL import Image, ImageTk
from tkinter import Tk, Label
db_config = {
    'host': 'localhost',
    'user': 'root',
    'password': 'abbaskhi2024',
    'database': 'userdata'
}
class Verfication:
    def __init__(self):
        info=demo.info()
        self.window = Tk()
        self.window.title("Transport GUI")
        self.window.configure(bg="#87CEEB")  # Set background color to blue
        self.window.geometry("925x500")  # Set frame size to 420x420
        self.image_path = "cep image 6.webp"
        self.image = Image.open(self.image_path)
        # Create frame to hold widgets
        self.background_image2 = ImageTk.PhotoImage(self.image)
        self.background_label = Label(self.window, image=self.background_image2)
        self.background_label.place(x=0, y=0, relwidth=1, relheight=1)
        self.frame = tk.Frame(self.window, bg="#FFFFFF")  # Set frame background to white
        self.frame.place(relx=0.5, rely=0.5, anchor=tk.CENTER)
        # Create labels and dropdown menus for start and end routes
        tk.Label(self.frame, text="Bus No.", bg="#FFFFFF", font=("Helvetica", 15), anchor="w").grid(row=0, column=0, padx=10, pady=10)
        self.bus_route = tk.StringVar()
        self.bus_route.set("Select bus no.")  # default value
        self.start_route_menu = tk.OptionMenu(self.frame, self.bus_route, "R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8", "R9")
        self.start_route_menu.grid(row=0, column=1, padx=10, pady=20)
        self.start_route_menu.config(width=20, font=("Helvetica", 15), bg="#FFFFFF")

        # Time Dropdown
        tk.Label(self.frame, text="Time:", bg="#FFFFFF", font=("Helvetica", 15), anchor="w").grid(row=1, column=0, padx=10, pady=10)
        self.end_route = tk.StringVar()
        self.end_route.set("Select time of bus:")  # default value
        self.end_route_menu = tk.OptionMenu(self.frame, self.end_route, '06:30', '07:00', '07:30', '08:00', '08:30', '09:00', '09:30', '10:00',
        '10:30', '11:00', '11:30', '12:00', '12:30', '13:00', '13:30', '14:00', '14:30', '15:00', '15:30', 
        '16:00', '16:30', '17:00', '17:30', '18:00', '18:30', '19:00', '19:30', '20:00', '20:30', '21:00', 
        '21:30', '22:00')
        self.end_route_menu.grid(row=1, column=1, padx=10, pady=20)
        self.end_route_menu.config(width=20, font=("Helvetica", 15), bg="#FFFFFF")

        # Travel Status Dropdown
        tk.Label(self.frame, text="Bus Status:", bg="#FFFFFF", font=("Helvetica", 15), anchor="w").grid(row=2, column=0, padx=10, pady=10)
        self.travel_time = tk.StringVar()
        self.travel_time.set("Select Bus Status")  # default value
        self.travel_time_menu = tk.OptionMenu(self.frame, self.travel_time, "On Time", "Late", "Not Traveling")
        self.travel_time_menu.grid(row=2, column=1, padx=10, pady=10)
        self.travel_time_menu.config(width=20, font=("Helvetica", 15), bg="#FFFFFF")

        # Location Dropdown
        tk.Label(self.frame, text="Location:", bg="#FFFFFF", font=("Helvetica", 15), anchor="w").grid(row=3, column=0, padx=10, pady=10)
        self.location = tk.StringVar()
        self.location.set("Select Location")  # default value
        self.location_menu = tk.OptionMenu(self.frame, self.location, '2 Talwar', '3 Talwar',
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
        'Liaquatabad No. 10', 'Light House','Malir Cantt Gate 5', 'Malir Cantt Gate 6', 'Malir Halt',
        'Manzil Pump', 'Mausamiyat Chowrangi','Metropole', 'Millennium Mall', 'Mobile Marke', 'Model Mor', 
        'Nagan Chowrangi', 'Nata Khan Bridge',  'National Highway 5', 'National Stadium','Nazimabad No. 4',
        'Nazimabad No. 7', 'Nipa Chowrangi',  'North Karachi', 'Numaish', 'Nursery', 'Ocean Mall',
        'Orangi Town', 'PAF Base Faisal', 'PIB Colony',  'PIDC', 'PSO Head Office',
        'People Secretariat Chowrangi', 'Port Bin Qasim More', 'Quaidabad',  'Regent Plaza', 'SITE Area',
        'Saddar', 'Safoora Chowrangi', 'Seaview Clock Tower', 'Shaheen Complex',  'Sohrab Goth','Steel Mill More',
        'Surjani Town', 'Tank Chowk', 'Teen Hati', 'Toll Plaza','Tower','UP Morr','Urdu Bazar','Water Pump')
        self.location_menu.grid(row=3, column=1, padx=10, pady=20)
        self.location_menu.config(width=20, font=("Helvetica", 15), bg="#FFFFFF")

        # Create label to display travel time
        self.travel_time_label = tk.Button(self.frame, text="Update", bg="#90EE90", font=("Helvetica", 15),
        command=self.add_bus_status)
        self.travel_time_label.grid(row=4, column=0, columnspan=2, padx=10, pady=10,sticky="e")
        self.travel_time_label.config(bg="#90EE90",width=10)
        self.travel_time_label2 = tk.Button(self.frame, text="Back", bg="#FFB6C1", font=("Helvetica", 15),command=lambda:self.backbutton()).place(x=30,y=307)
       
        self.window.mainloop()
    
    def add_bus_status(self):
        a=self.bus_route.get()
        b=self.end_route.get()
        c=self.travel_time.get()
        d=self.location.get()
        # Check for empty fields
        if not a or not b or not c or not d:
            messagebox.showwarning("Input Error", "All fields are required!")
            return
        
        # Insert data into database
        try:
            connection = mysql.connector.connect(**db_config)
            cursor = connection.cursor()
            if connection.is_connected():
                insert_query = "INSERT INTO updatetable (a,b,c,d) VALUES (bus,status,time,loaction)"
                #cursor.execute(insert_query, (bus_no, travel_status, travel_time, location))
                connection.commit()
                messagebox.showinfo("Success", "Data inserted successfully!")

            cursor.close()
            connection.close()
        except mysql.connector.Error as err:
            messagebox.showerror("Connection Error", f"Error: {err}")
    def backbutton(self):
        self.window.destroy()
        import demo7
        demo7.Option()
if __name__ == "__main__":
    Verfication()  
