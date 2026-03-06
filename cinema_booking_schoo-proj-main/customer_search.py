import customtkinter as ctk
import json
import os
from check_details import load_file, dump_file

class CustomerSearch(ctk.CTk):
    def __init__(self, staff_username):
        """
        This python file searches for customers instead of having to use to input names into the terminal
        """


        
        super().__init__()
        self.staff_username = staff_username
        self.customer_username = None
        self.title('Customer Search')
        self.geometry('600x350')
        self.font = ctk.CTkFont(size=20, weight='bold')
        
        #   title
        title = ctk.CTkLabel(
            master = self, 
            text = 'Enter Customer Username', 
            font = self.font, 
            pady = 60
            )
        
        title.pack(padx=10, pady=10, anchor='n')
        
        #   user input
        self.entry_customer = ctk.CTkEntry(
            master = self, 
            placeholder_text = 'Customer Username', 
            width = 200
            )
        
        self.entry_customer.place(relx=0.5, rely=0.5, anchor='center')
        
        #   error box in case of incorrect user input
        self.error_box = ctk.CTkLabel(
            master = self, 
            text = '', 
            text_color = 'red'
            )
        
        self.error_box.place(relx=0.5, rely=0.6, anchor='center')
        
        #   submit button
        submit = ctk.CTkButton(
            master = self, 
            text = 'Search', 
            command = self.search_customer
            )
        
        submit.place(relx=0.5, rely=0.7, anchor='center')

        #   quit
        quit_btn = ctk.CTkButton(
        master=self,
        text='Exit',
        command=self.quit_search
    )
        quit_btn.place(relx=0.5, rely=0.8, anchor='center')

    def quit_search(self):
        self.customer_username = None
        self.quit()
    
    def search_customer(self):
        """
        Searches for customers in the account_deets.json file
        """
        username = self.entry_customer.get().strip()
        
        if not username:
            self.error_box.configure(text='Enter username')
            return
        try:
            accounts = load_file('account_deets.json', 'r')
            
            found = False
            for account in accounts:
                if account['username'] == username:
                    found = True
                    break
            
            if found:
                self.customer_username = username
                self.quit()
            else:
                self.error_box.configure(text='Customer not found')
        
        except Exception as e:
            self.error_box.configure(text=f'ERROR: {e}')

if __name__ == '__main__':
    search = CustomerSearch("admin.staff")
    search.mainloop()