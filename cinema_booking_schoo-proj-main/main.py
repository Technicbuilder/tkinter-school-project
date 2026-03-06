from lockscreen import Lock
from seating import Interface
from create_account import sign
from check_details import check
from customer_search import CustomerSearch
from seat_price_tracker import track

def main():
    application = Lock()
    application.resizable(False, False)
    application.mainloop()

    if application.create_account_submission:
        application.destroy()
        sign_up = sign()
        sign_up.resizable(False, False)
        sign_up.mainloop()
        sign_up.destroy()
        main()
        return
        
        
    if hasattr(application, 'username') and hasattr(application, 'password'):
        if check(application.username, application.password):
            if '.staff' in application.username or '.gov' in application.username:
                
                while True:
                    customer_search = CustomerSearch(application.username)
                    customer_search.resizable(False, False)
                    customer_search.mainloop()
                    
                    if customer_search.customer_username and customer_search.customer_username.lower() == 'q':
                        customer_search.destroy()
                        break
                        
                    if customer_search.customer_username:
                        customer_search.destroy()
                        current_price = track()
                        
                        
                        seats = Interface(
                            customer_username=customer_search.customer_username,
                            staff_username=application.username,
                            seat_price=current_price
                            )
                        
                        seats.resizable(False, False)
                        seats.mainloop()
                        seats.destroy()
                    else:
                        customer_search.destroy()
                        break
                    
            else:
                print('Only staff members can book tickets')
        else:
            print('User authentication has failed')
    else:
        print('User Authentication has failed')
        
main()

    
        
"""
VENV creation instructions for school so packages are easy to download etc

Ctrl + SHIFT + P ENTER
Python Create Environment variable
click venv + selected interpreter
python3 -m venv .venv in terminal

terminal do:
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser

then do either:

.\.venv\Scripts\activate.bat
OR  (NOT SURE WHICH)
>>> .\.venv\Scripts\Activate.ps1
"""

