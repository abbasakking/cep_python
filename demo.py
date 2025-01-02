import mysql.connector
class info:
    def __init__(self):  
      self.Route={
    "R1":['Model Mor', 'Malir Halt',' Colony Gate','Nata Khan Bridge',
          'Drigh Road Station',' PAF Base Faisal', 'Laal Kothi','Karsaz',
          'Nursery','FTC','Regent Plaza','Metropole', 'Fawwara Chowk','Arts Council',
          'Shaheen Complex','I.I.Chundrigar', 'Tower', 'Fisheries','Dockyard'],
    "R2":['Surjani Town', 'North Karachi', 'UP Morr', 'Nagan Chowrangi',
          'Five Star Chowrangi', 'Hyderi', 'KDA Chowrangi', 'Nazimabad No. 7',
         'Liaquatabad No. 10', 'Gurumandir', 'Numaish', 'Saddar'],
    "R3":['Orangi Town', 'Banaras', 'Baldia', 'SITE Area', 'Nazimabad No. 4', 
          'Lasbela', 'Garden','Gurumandir','Numaish', 'Saddar', 'Cantt Station', 'PIDC', 'Clifton',
          'Dolmen Mall'],
    "R4":['National Highway 5', 'Steel Mill More', 'Port Bin Qasim More','Chowkundi More', 
         'Fast University','Bhains Colony More','Manzil Pump','Quaidabad', 'Malir Halt',' Colony Gate',
         'Nata Khan Bridge','Drigh Road Station',' PAF Base Faisal', 'Laal Kothi','Karsaz','Nursery','FTC',
         'Regent Plaza','Metropole','Saddar', 'Fawwara Chowk','Arts Council'],
    "R5": ['Gulshan-e-Maymar', 'Sohrab Goth', 'Abul Hassan Isphahani Road', 'Nipa Chowrangi', 
        'Gulshan Chowrangi', 'Askari-IV', 'Gulistan-e-Johar', 'Johar Morr', 
        'Millennium Mall','National Stadium' ],
     "R6":['Sohrab Goth', 'Water Pump', 'Ayesha Manzil','Karimabad Bridge', 'Liaquatabad','Laloo Khait'
          ,'Teen Hati','Jehangir Road','Numaish','Saddar','Mobile Market','Urdu Bazar','Civil Hospital','City Court',
          'Light House','Bolton Market', 'Tower'],
     "R7":['Bahria Town', 'Damba Goth', 'Toll Plaza','Main Gate Askari 6','Baqai University',
           ' Askari 5 Malir cantt',"OD Bus Stop",' Model Mor',' Jinnah Ave','Malir Halt'],         
     "R8":['Mailr Halt',"OD Bus Stop",'Safoora Chowrangi',' Mausamiyat Chowrangi', 'Kamran Chowrangi',
           'Darul Sehat Hospital', 'Johar Chowrangi','Johar Mor','Millennium Mall','Dalmia Road','Bahria University'
           ,'National Stadium','Aga Khan Hospital','Liaquat National Hospital','PIB Colony','Jail Chowrangi',
           'Dawood Engineering University','Islamia College','People Secretariat Chowrangi'],  
     "R9":['Saddar', 'Metropole',' Frere Hall', 'PSO Head Office', '3 Talwar',' Ocean Mall',
            '2 Talwar', 'Abdullah Shah Ghazi Mazar', 'Bagh Ibn E Qasim',' Bagh Ibn E Qasim', 'Seaview Clock Tower', 
            'Khayaban e Ittehad', 'DHA Phase 7', 'DHA Phase 6', 'DHA Phase 2', 'KPT Interchange',
            'Korangi Crossing', 'Indus Hospital', 'CBM University' ],      
    }
      self.unique_places = [
    'Model Mor', 'Malir Halt', 'Colony Gate', 'Nata Khan Bridge', 'Drigh Road Station',
    'PAF Base Faisal', 'Laal Kothi', 'Karsaz', 'Nursery', 'FTC', 'Regent Plaza',
    'Metropole', 'Fawwara Chowk', 'Arts Council', 'Shaheen Complex', 'I.I.Chundrigar', 
    'Tower', 'Fisheries', 'Dockyard', 'Surjani Town', 'North Karachi', 'UP Morr', 
    'Nagan Chowrangi', 'Five Star Chowrangi', 'Hyderi', 'KDA Chowrangi', 'Nazimabad No. 7',
    'Liaquatabad No. 10', 'Gurumandir', 'Numaish', 'Saddar', 'Orangi Town', 'Banaras', 
    'Baldia', 'SITE Area', 'Nazimabad No. 4', 'Lasbela', 'Garden', 'Cantt Station', 
    'PIDC', 'Clifton', 'Dolmen Mall', 'National Highway 5', 'Steel Mill More', 
    'Port Bin Qasim More', 'Chowkundi More', 'Fast University', 'Bhains Colony More', 
    'Manzil Pump', 'Quaidabad', 'Gulshan-e-Maymar', 'Sohrab Goth', 'Abul Hassan Isphahani Road', 
    'Nipa Chowrangi', 'Gulshan Chowrangi', 'Askari-IV', 'Gulistan-e-Johar', 'Johar Morr', 
    'Millennium Mall', 'National Stadium', 'Water Pump', 'Ayesha Manzil', 'Karimabad Bridge', 
    'Liaquatabad', 'Laloo Khait', 'Teen Hati', 'Jehangir Road', 'Mobile Marke', 'Urdu Bazar',
    'Civil Hospital', 'City Court', 'Light House', 'Bolton Market', 'Bahria Town', 
    'Damba Goth', 'Toll Plaza', 'Baqai University', 'Askari 5 Malir cantt', 'Main Gate Askari 6', 
    'OD Bus stop', 'Jinnah Ave', 'Safoora Chowrangi', 'Mausamiyat Chowrangi', 'Kamran Chowrangi',
    'Darul Sehat Hospital', 'Johar Chowrangi', 'Dalmia Road', 'Bahria University', 
    'Aga Khan Hospital', 'Liaquat National Hospital', 'PIB Colony', 'Jail Chowrangi', 
    'Dawood Engineering University', 'Islamia College', 'People Secretariat Chowrangi', 
    'Fawara Chowk', 'Frere Hall', 'PSO Head Office', '3 Talwar', 'Ocean Mall', '2 Talwar', 
    'Abdullah Shah Ghazi Mazar', 'Bagh Ibn E Qasim', 'Seaview Clock Tower', 'Khayaban e Ittehad', 
    'DHA Phase 7', 'DHA Phase 6', 'DHA Phase 2', 'KPT Interchange', 'Korangi Crossing', 
    'Indus Hospital', 'CBM University'
      ]
      self.time=['06:30', '07:00', '07:30', '08:00', '08:30', '09:00', '09:30', '10:00', 
      '10:30', '11:00', '11:30', '12:00', '12:30', '13:00', '13:30', '14:00', 
      '14:30', '15:00', '15:30', '16:00', '16:30', '17:00', '17:30', '18:00', 
      '18:30', '19:00', '19:30', '20:00', '20:30', '21:00', '21:30', '22:00']
      self.bus = {
    "bus_number": "RB-101",
   
    "color": "Red",
    "capacity": 50,
    "current_passengers": 35,
    "status": "In Transit"    
    
      }
if __name__=="__main__":
    er=info()
    print(er.Route["R1"])
 # breath for serach daeph for serach 
#binary tree or gragh digrstra algorithm
#old project
#       self.image = Image.open("cep image 2.jpg")
        #self.resized_image = self.image.resize((300, 300))  # Adjust size as needed (width, height)
        #self.background_image = ImageTk.PhotoImage(self.resized_image)
        #Label(self.window,image=self.background_image,bg="white")