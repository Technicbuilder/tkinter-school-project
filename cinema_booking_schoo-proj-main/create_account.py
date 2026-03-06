import customtkinter as ctk
from PIL import Image
import json
import os
from check_details import check_existence, check_deets, load_file, dump_file

class sign(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title('Lockscreen')
        self.geometry('600x350')
        self.font = ctk.CTkFont(size=20, weight='bold')
        self.text_box = ctk.CTkLabel(self, text='Create Account', font=self.font, pady=60)
        self.text_box.pack(padx=10, pady=10, anchor='n')
        self.entry()
        self.enter()
        self.login_account_submission = False
        self.goback()
        self.enter_money()
        self.enter_age()
        self.enter_phone()
        
        # handles errors
        self.error_box = ctk.CTkLabel(self, text='', text_color='red')
        self.error_box.place(relx=0.7, rely=0.88, anchor='center')
        
    def entry(self):
        #   handles the image
        filepath = os.path.join(os.path.dirname(__file__), 'images', 'uknown.png')
        self.settings_image = ctk.CTkImage(light_image=Image.open(filepath), size=(100, 100))
        self.settings_image_label = ctk.CTkLabel(self, image=self.settings_image, text='')
        self.settings_image_label.place(relx=0.30, rely=0.5, anchor='center')
        
        #   handles user data
        self.entry_user = ctk.CTkEntry(self, placeholder_text='Enter Username', width=200)
        self.entry_user.place(relx=0.60, rely=0.37, anchor='center')
        
        self.entry_pass = ctk.CTkEntry(self, placeholder_text='Enter Password', width=200, show='#')
        self.entry_pass.place(relx=0.60, rely=0.47, anchor='center')
        
    def enter(self):
        #   handles enter
        self.button = ctk.CTkButton(self, text='Enter', width=10, height=10, command=self.enter_deets)
        self.button.place(relx=0.47, rely=0.87, anchor='center') 
        
    def goback(self):
        #   goes back to Login page if user misclicked
        new_acc = ctk.CTkButton(
        self,
        text='Return to Login Page',
        command=self.goto_account_login,
        width=10,
        height=10
        )
        new_acc.place(relx=0.3, rely=0.73, anchor='center')
        
    #   User enters their desired amount of money to spend
    def enter_money(self):
        self.entry_money = ctk.CTkEntry(
            master=self,
            placeholder_text='Enter money',
            width=200
        )
        self.entry_money.place(relx=0.60, rely=0.57, anchor='center')
        
    #   User enters their age
    def enter_age(self):
        self.entry_age = ctk.CTkEntry(
            master=self,
            placeholder_text='Enter age',
            width=200
        )
        self.entry_age.place(relx=0.60, rely=0.67, anchor='center')
        
    #   User enters their phone number
    def enter_phone(self):
        self.entry_phone = ctk.CTkEntry(
            master=self,
            placeholder_text='Enter phone number',
            width=200
        )
        self.entry_phone.place(relx=0.60, rely=0.77, anchor='center')
        
        #   goes back to Login page if user misclicked
    def goto_account_login(self):
        self.login_account_submission = True
        self.destroy()
    
    def enter_deets(self):
        #   retrieves information
        username = self.entry_user.get()
        password = self.entry_pass.get()
        money = self.entry_money.get()
        age = self.entry_age.get()
        phone = self.entry_phone.get()
        
        # Clear previous error
        self.error_box.configure(text='')
        
        #   stores info and quits
        
        checks = [check_existence, check_deets]
        
        for check in checks:
            valid_details, reason = check(username, password, money, age, phone)
            if not valid_details:
                if check == check_existence:
                    self.error_box.configure(text=f'Please enter {reason}')
                else:
                    self.error_box.configure(text=reason)
                return
        
            
        self.username = username
        self.password = password
        self.money = float(money)
        self.age = int(age)
        self.phone = phone
        
        data = {
            'username': username,
            'password': password,
            'money': float(money),
            'age': int(age),
            'phone': phone
        }
        
        try:
            filepath = os.path.join(os.path.dirname(__file__), 'account_deets.json')
            try:
                accounts = load_file(filepath, 'r')
            except:
                accounts = []
            accounts.append(data)
            
            dump_file(filepath, 'w', accounts)
            
        except FileNotFoundError:
            print('File not Found')

        except Exception as e:
            print(f'Unexpected error occured: {e}')              

        self.quit()
        

if __name__ == '__main__':
    lock = sign()
    lock.mainloop()