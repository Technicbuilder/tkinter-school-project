import customtkinter as ctk
import json
import os
from check_details import load_file, dump_file


class Interface(ctk.CTk):
    def __init__(self, customer_username, staff_username=None, seat_price=10):
        super().__init__()
        self.username = customer_username
        self.staff_username = staff_username
        self.seat_price = seat_price
        self.title('Cinema Booking System')
        self.geometry('1200x700')
        self.font = ctk.CTkFont(size=20, weight='bold')
        self.selected_movie = None
        self.movies = ['Night 1', 'Night 2', 'Night 3']
        
        self.night_selection()
        
    def night_selection(self):
        self.text_box = ctk.CTkLabel(
            self, 
            text='Select Night', 
            font=self.font, 
            pady=20
        )
        self.text_box.pack(padx=10, pady=10, anchor='n')

        self.movie_frame = ctk.CTkFrame(self)
        self.movie_frame.pack(padx=10, pady=10)

        for movie in self.movies:
            button = ctk.CTkButton(
                master=self.movie_frame,
                text=movie,
                width=150,
                height=40,
                command=lambda m=movie: self.select_night(m),
                font=self.font
            )
            button.pack(side='left', padx=10)
    
    def select_night(self, movie):
        """
        Function below allows user to choose between which movie they want to see
        """
        self.selected_movie = movie
        
        try:
            all_bookings = load_file('booked_seats.json', 'r')
            self.data = all_bookings.get(movie, {})
        except:
            self.data = {}
            
        self.account_filepath = os.path.join(os.path.dirname(__file__), 'account_deets.json')   
            
        try:
            self.accounts = load_file(self.account_filepath, 'r')
        except:
            self.accounts = []
        
        
        self.text_box.destroy()
        self.movie_frame.destroy()
        
        self.draw_seats_and_screen()
        self.text_box = ctk.CTkLabel(
            self, 
            text=f'{movie}\nChoose your seats (Green is available)', 
            pady=10,
            font=self.font
        )
        self.text_box.pack(padx=10, pady=10, anchor='n')
        self.chosen_seats = []
        self.enter()

        
    def draw_seats_and_screen(self):
        """
        Function below uses a nested loop to draw the outer seats then the inner seats.
        Seats range from A0-J20 and are kept inside self.seat_frame which is centered
        
        NOTE to self: border_spacing removes the border between text and edge of box
        """
        
        self.seat_frame = ctk.CTkFrame(self)
        self.seat_frame.place(relx=0.5, rely=0.45, anchor='center')
        
        rows = reversed('ABCDEFGHIJ')
        seats_per_row = 20
        
        self.buttons = {}
        
        for row_number, row in enumerate(rows):
            for chair_number in range(seats_per_row):
                seat_id = f'{row}{chair_number + 1}'
                cost = 10
                button = ctk.CTkButton(
                    master = self.seat_frame,
                    text = f'{row}{chair_number + 1}',
                    width = 35,
                    height = 35,
                    font = ctk.CTkFont(size = 12),
                    border_spacing=0,
                    fg_color = 'green',
                    command=self.seat_clicked,
                    hover_color='dark green'
                    )
                button.taken =  False
                button.cost = self.seat_price
                
                button.configure(command=lambda b=button: self.seat_clicked(b))
                button.grid(row=row_number, column=chair_number, padx=2, pady=2)
                
                self.buttons[seat_id] = button
        
        for user, seats in self.data.items():
            for seat in seats:
                if seat in self.buttons:
                    self.buttons[seat].configure(fg_color='red')
                    self.buttons[seat].taken = True
                    self.buttons[seat].configure(state='disabled')
                
        #   Screen code
        screen_frame = ctk.CTkFrame(self)
        screen_frame.place(relx=0.5, rely=0.9, anchor='center')

        screen = ctk.CTkButton(
            master=screen_frame,
            text='STAGE',
            font=self.font,
            text_color='black',
            height=20,
            width=650,
            fg_color='white',
            hover_color='white',
            state='disabled',
            corner_radius=0,
            border_spacing=0
        )

        screen.pack()

    def seat_clicked(self, button):
        """Changes seat colour depending on whether button has been interacted with"""
        if not button.taken:
            button.configure(fg_color='red', hover_color='dark red')
            button.taken = True
            self.chosen_seats.append(button.cget('text'))
        else:
            button.configure(fg_color='green', hover_color='dark green')  # also missing hover_color reset
            button.taken = False
            seat = button.cget('text')
            if seat in self.chosen_seats:  # guard added
                self.chosen_seats.remove(seat)
                
    def enter(self):
        self.book_button_frame = ctk.CTkFrame(self)
        self.book_button_frame.place(relx=0.90, rely=0.85, anchor='center')
        book = ctk.CTkButton(
            master=self.book_button_frame,
            text='Book Seats\nDate: 10/4/2026',
            font = self.font,
            command=self.book
        )
        book.pack()
        self.money_counter()
        
        price = ctk.CTkLabel(
            master=self.book_button_frame,
            text=f'Price per seat: £{self.seat_price:.2f}',
            font=self.font
        )
        price.pack()
        
    def money_counter(self):
        
        user_money = 0
        for account in self.accounts:
            if account['username'] == self.username:
                user_money = account.get('money', 0)
                break
                
        counter = ctk.CTkLabel(
            master=self.book_button_frame,
            text=f'£{user_money}',
            font=self.font
        )
        
        counter.pack()
    
    def book(self):
        """
        Check if user is staff or govener, if so they do not have to pay,
        if user is not, then we must check whether they have the money to
        go forward with the purchase
        """
        try:
            if '.staff' in self.username or '.gov' in self.username:
                cost = 0
            else:
                cost = len(self.chosen_seats) * self.seat_price
                
            user_money = 0
            for account in self.accounts:
                if account['username'] == self.username:
                    user_money = account.get('money', 0)
                    break
            if cost > user_money:
                stop = ctk.CTkLabel(
                    self,
                    text='You do not have the required funds to make this purchase',
                    text_color='red',
                    font=self.font
                )
                
                stop.place(relx=0.5, rely=0.95, anchor='center')
                return
            
        except Exception as e:
            print('ERROR: {e}')
            
        """
        Book seats users who have not been able to make the purchase have been filtered out/told
        """    
            
        try:
            filepath = os.path.join(os.path.dirname(__file__), 'booked_seats.json')
            try:
                all_bookings = load_file(filepath, 'r')
            except:
                all_bookings = {}
            
            # Get bookings for selected movie
            if self.selected_movie not in all_bookings:
                all_bookings[self.selected_movie] = {}
            
            movie_bookings = all_bookings[self.selected_movie]
            
            if self.username in movie_bookings:
                existing_seats = movie_bookings[self.username]
                movie_bookings[self.username] = list(set(existing_seats + self.chosen_seats))
            else:
                movie_bookings[self.username] = self.chosen_seats
            
            # Save back to file
            all_bookings[self.selected_movie] = movie_bookings
            dump_file(filepath, 'w', all_bookings)
            
            if '.staff' in self.username or '.gov' in self.username:
                cost = 0
            else:
                cost = len(self.chosen_seats) * self.seat_price

            for account in self.accounts:
                if account['username'] == self.username:
                    if 'money' in account:
                        if 18 < account['age'] < 65:
                            account['money'] -= cost
                        else:
                            account['money'] -= (cost * 0.5)
                    break
                
            dump_file(self.account_filepath, 'w', self.accounts)

        except FileNotFoundError:
            print('File: "booked_seats.json" not found')
        
        except json.decoder.JSONDecodeError:
            print('Error decoding json file')
        
        self.quit()
        self.destroy()
        



if __name__ == '__main__':
    lock = Interface("test_user")
    lock.mainloop()