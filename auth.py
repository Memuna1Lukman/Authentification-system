import string
import json
import os
class Menu:
    def menu(self):
        print(f"===The Authentification Menu===")
        print(f" 1. Register\n 2. Login\n 3. Exit ")
    

class Registration:
    def __init__(self):
        self.name = None
        self.password = None
        self.confirm = None
        self.store = {}
    def secure(self):
        while True:
            letters = string.ascii_letters
            digits = string.digits
            punctuations = string.punctuation
            all_characters = letters + digits + punctuations
            character_length = 16
            passes = input("What is your password? ")
            if len(passes) >= character_length:
                self.password = passes
                print ("This is a very good password")
            else:
                print("This is not a good website")

    def user_inputs(self):
        while True:
            try:
                name = input("What is your name: ")
                if not name:
                    print("PLease enter an input")
                    continue
                
                password = input("Input your password: ")
                if not password:
                    print("Enter your password")
                    continue
                
                confirm_password = input("Confirm password: ")
                
                if password != confirm_password:
                    print("Password not comfirmed")
                    continue
                self.name = name    
                self.password = password
                return
       
            except TypeError:
                print("Enter a text value")
             
    def save_save(self):
        filename = f"{self.name}.json"
        if os.path.exists(filename):
            with open(filename,'r') as file:
                user_data = json.load(file)
                print ("Flie successfully created")
        else:
            user_data = {
            "name" : self.name,
            "password" : self.password
            }
            with open(filename, 'w') as file:
                json.dump(user_data,file,indent=4)
                print(f"file opened for writing")

class Login:
    def __init__(self):
        self.name = None
        self.password = None

    # def getDetails(self, username):
    #     filename = f"{username}.json"
    #     if os.path.exists(filename):
    #         with open(filename,'r') as file:
    #             user_data = json.load(file)
    #             print ("File read successfully")
    #     else:
    #         print("Register first")
    #         return
    
    #     return user_data["name"], user_data["password"]

    def log(self):
        self.name = None
        self.password = None
        user_data = {}
        try:
            name = input("What is your username? ")
            filename = f"{name}.json"
            if os.path.exists(filename):
                with open(filename,'r') as file:
                   user_data = json.load(file)
              
            # self.name,self.password = self.getDetails(name)

                password = input("What is your password: ")
                if password == user_data['password']:
                    self.name = user_data['name']
                    self.password = ['password']
                    print("Login successful")
                    return True
                else:
                    print("Password incorrect")
                    return False
            else:
                print(f"Username '{name}' not found")
                return False
        except TypeError:
            print("Write only text inputs")                
    def dash(self):
        print (f"Hello, {self.name} ! This is your dashboard")
        print("===Dashboard===")
        print("1. View My Profile\n 2. Accounts\n 3. Logout")

    def profile(self):

        password = input("Do you want to change your password? ").strip().lower()
        if password == "yes":
            new_password = input("Write your new password? ")
            
            if len(new_password) >= 8:
                self.password = new_password
                print (f"Hello! {self.name}. Your new password is {self.password}") 
                

            
        elif password == "no":
            print (f"Hello! {self.name}, What's up")
        else:
            print("Enter a valid input")
        
class Exit:
    def __init__(self):
        pass
    def existing(self):
        return f"Thank you  for using our system"
    


#show menu
menu = Menu()


while True:
    menu.menu()
    choice = input("Choose an option: ")

    if choice == "1":
        reg = Registration()
        reg.user_inputs()
        reg.save_save()

    elif choice == "2":

        login = Login()
        if login.log():
            while True:
               login.dash()
               ask =  input("Enter option: ")
               if ask == "1":
                    login.profile()
               elif ask == "2":
                    print("Account created successful")
                    break       
               elif ask == "3":
                    break
               else:
                    print("invalid input")


        
       
            
    elif choice == "3":
        exit_app = Exit()
        print(exit_app.existing())
        break

    else:
        print("Invalid option")

# Registration user


   


# i used google for searches and also debugged a little with chatgpt and also co pilot after i finished and was still having errors



# login



#Exit

