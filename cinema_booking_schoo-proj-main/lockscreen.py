import customtkinter as ctk
from PIL import Image
import os

class Lock(ctk.CTk):
    def __init__(self):
        super().__init__()
        self.title('Lockscreen')
        self.geometry('600x350')
        self.font = ctk.CTkFont(size=20, weight='bold')
        self.text_box = ctk.CTkLabel(self, text='Enter account details', font=self.font, pady=60)
        self.text_box.pack(padx=10, pady=10, anchor='n')
        self.entry()
        self.enter()
        self.create_account()
        self.create_account_submission = False
        
        # handles errors
        self.error_box = ctk.CTkLabel(self, text='', text_color='red')
        self.error_box.place(relx=0.7, rely=0.67, anchor='center')
        
    def entry(self):

        filepath = os.path.join(os.path.dirname(__file__), 'images', 'uknown.png')
        #   handles the image
        self.settings_image = ctk.CTkImage(light_image=Image.open(filepath), size=(100, 100))
        self.settings_image_label = ctk.CTkLabel(self, image=self.settings_image, text='')
        self.settings_image_label.place(relx=0.30, rely=0.5, anchor='center')
        
        #   handles user data
        self.entry_user = ctk.CTkEntry(self, placeholder_text='Enter Username', width=200)
        self.entry_user.place(relx=0.60, rely=0.43, anchor='center')
        
        self.entry_pass = ctk.CTkEntry(self, placeholder_text='Enter Password', width=200, show='#')
        self.entry_pass.place(relx=0.60, rely=0.57, anchor='center')
        
    def enter(self):
        #   handles enter
        self.button = ctk.CTkButton(self, text='Enter', width=10, height=10, command=self.enter_deets)
        self.button.place(relx=0.47, rely=0.67, anchor='center')
        
    def create_account(self):
        new_acc = ctk.CTkButton(
        self,
        text='Create Account',
        command=self.goto_account_creation_page,
        width=10,
        height=10
        )
        new_acc.place(relx=0.519, rely=0.75, anchor='center')
            
    def goto_account_creation_page(self):
        self.create_account_submission = True
        self.quit()
    
    
    def enter_deets(self):
        #   retrieves information
        username = self.entry_user.get()
        password = self.entry_pass.get()
        
        if not username and not password:
            self.error_box.configure(text='Please enter a Username and Password')
        elif not username:
            self.error_box.configure(text='Please enter a Username')
        elif not password:
            self.error_box.configure(text='Please enter a Password')
        else:
            #   stores info and quits
            self.username = username
            self.password = password
            self.quit()
        

if __name__ == '__main__':
    lock = Lock()
    lock.mainloop()