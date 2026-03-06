import json
import os

def track():
    abs_filepath = os.path.join(os.path.dirname(__file__), 'booked_seats.json')
    with open(abs_filepath, 'r') as f:
        data = json.load(f)
        
    total_seats = 200
    available_seats = 200
    
    for night, users in data.items():
        for user, seats in users.items():
            available_seats -= len(seats)
            
    seat_price = 10
            
    if available_seats <= (0.25 * total_seats):
        seat_price *= 2 
    
    elif available_seats <= (0.5 * total_seats):
        seat_price *= 1.5
    
    elif available_seats <= (0.75 * total_seats):
        seat_price *= 1.25
    
    return seat_price
        
        