from kivy.app import App
from kivy.lang import Builder
from kivy.uix.screenmanager import ScreenManager, Screen
from kivy.properties import ObjectProperty
from kivy.uix.popup import Popup
from kivy.uix.label import Label
from database import DataBase

# Define the screen for creating a new account
class CreateAccountWindow(Screen):
    namee = ObjectProperty(None)
    email = ObjectProperty(None)
    password = ObjectProperty(None)

    # Function to handle the submission of the account creation form
    def submit(self):
        # Check if all fields are filled and email is valid
        if self.namee.text != "" and self.email.text != "" and self.email.text.count("@") == 1 and self.email.text.count(".") > 0:
            if self.password != "":
                # Add the user to the database
                db.add_user(self.email.text, self.password.text, self.namee.text)
                # Reset the form
                self.reset()
                # Switch to the login screen
                sm.current = "login"
            else:
                # Display invalid form error
                invalidForm()
        else:
            # Display invalid form error
            invalidForm()

    # Function to switch to the login screen
    def login(self):
        self.reset()
        sm.current = "login"

    # Function to reset the form fields
    def reset(self):
        self.email.text = ""
        self.password.text = ""
        self.namee.text = ""

# Define the login screen
class LoginWindow(Screen):
    email = ObjectProperty(None)
    password = ObjectProperty(None)

    # Function to handle the login button click
    def loginBtn(self):
        # Validate the login credentials
        if db.validate(self.email.text, self.password.text):
            MainWindow.current = self.email.text
            self.reset()
            # Switch to the main screen
            sm.current = "main"
        else:
            # Display invalid login error
            invalidLogin()

    # Function to switch to the create account screen
    def createBtn(self):
        self.reset()
        sm.current = "create"

    # Function to reset the form fields
    def reset(self):
        self.email.text = ""
        self.password.text = ""

# Define the main screen
class MainWindow(Screen):
    n = ObjectProperty(None)
    created = ObjectProperty(None)
    email = ObjectProperty(None)
    current = ""

    # Function to handle actions when entering the main screen
    def on_enter(self, *args):
        password, name, created = db.get_user(self.current)
        self.n.text = "Account Name: " + name
        self.email.text = "Email: " + self.current
        self.created.text = "Created On: " + created

# Define the screen manager
class WindowManager(ScreenManager):
    pass

# Function to display invalid login popup
def invalidLogin():
    pop = Popup(title='Invalid Login',
                  content=Label(text='Invalid username or password.'),
                  size_hint=(None, None), size=(400, 400))
    pop.open()

# Function to display invalid form popup
def invalidForm():
    pop = Popup(title='Invalid Form',
                  content=Label(text='Please fill in all inputs with valid information.'),
                  size_hint=(None, None), size=(400, 400))
    pop.open()

# Load the KV file
kv = Builder.load_file("my.kv")

# Initialize the screen manager and database
sm = WindowManager()
db = DataBase("users.txt")

# Add screens to the screen manager
screens = [LoginWindow(name="login"), CreateAccountWindow(name="create"),MainWindow(name="main")]
for screen in screens:
    sm.add_widget(screen)

# Set the current screen to login
sm.current = "login"

# Define the main application
class MyMainApp(App):
    def build(self):
        return sm

# Entry point of the application
if __name__ == "__main__":
    MyMainApp().run()
