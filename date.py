from datetime import datetime,timedelta
import demo
from datetime import datetime, timedelta

class BusReservation:
    def __init__(self):
        er=demo.info()
        self.timings=er.time
        self.max_seats = 60
        self.bookings = {}  # Format: {'YYYY-MM-DD': {'time': booked_seats}}

    def check_seat_availability(self, day='today', time='08:00'):
        # Set date for today or tomorrow
        date = (datetime.now() if day == 'today' else datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')
        
        # Ensure the requested time is in available slots
        if time not in self.timings:
            return f"Time {time} is not available."

        # Check and retrieve the booked seats for the specific date and time
        booked_seats = self.bookings.get(date, {}).get(time, 0)
        
        if booked_seats < self.max_seats:
            available_seats = self.max_seats - booked_seats
            return f"Seat available "
        else:
            return "No seats available."

    def book_seat(self, day='today', time='08:00', seats=1):
        # Set date for today or tomorrow
        date = (datetime.now() if day == 'today' else datetime.now() + timedelta(days=1)).strftime('%Y-%m-%d')

        # Ensure the requested time is in available slots
        if time not in self.timings:
            return f"Time {time} is not available."

        # Check current booked seats and update if within limits
        current_booked_seats = self.bookings.setdefault(date, {}).get(time, 0)
        if current_booked_seats + seats <= self.max_seats:
            self.bookings[date][time] = current_booked_seats + seats
            return f"Successfully booked {seats} seat"
        else:
            return f"Cannot book {seats}  only {self.max_seats - current_booked_seats} available."

# Example usage:

def show_today_date():
    # Get the current date
    today = datetime.today()
    # Format the date as Year-Month-Day
    #formatted_date = today.strftime("%Y-%m-%d")
    current_year = today.year
    current_month = today.month
    return current_year, current_month
    
 

if __name__ == "__main__":
    print("Today's date:", show_today_date())
    year=show_today_date()[0]
    month=show_today_date()[1]
    print(month)
    print(year)
    bus_reservation = BusReservation()
    print(bus_reservation.check_seat_availability(day='today', time='08:00'))
    print(bus_reservation.book_seat(day='today', time='08:00', seats=5))
    print(bus_reservation.check_seat_availability(day='today', time='08:00'))
