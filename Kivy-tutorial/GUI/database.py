import datetime

class DataBase:
    def __init__(self, filename):
        """
        Initialize the database with the given filename.
        """
        self.filename = filename
        self.users = None
        self.file = None
        self.load()

    def load(self):
        """
        Load user data from the file into memory.
        """
        self.file = open(self.filename, "r")
        self.users = {}

        for line in self.file:
            email, password, name, created = line.strip().split(";")
            self.users[email] = (password, name, created)

        self.file.close()

    def get_user(self, email):
        """
        Retrieve user information based on the provided email.
        
        Args:
            email (str): The email of the user to retrieve.
        
        Returns:
            tuple: A tuple containing password, name, and creation date if user exists, otherwise -1.
        """
        if email in self.users:
            return self.users[email]
        else:
            return -1

    def add_user(self, email, password, name):
        """
        Add a new user to the database.
        
        Args:
            email (str): The email of the new user.
            password (str): The password of the new user.
            name (str): The name of the new user.
        
        Returns:
            int: 1 if user is added successfully, -1 if user already exists.
        """
        if email.strip() not in self.users:
            self.users[email.strip()] = (password.strip(), name.strip(), DataBase.get_date())
            self.save()
            return 1
        else:
            print("Email exists already")
            return -1

    def validate(self, email, password):
        """
        Validate user login credentials.
        
        Args:
            email (str): The email of the user trying to login.
            password (str): The password provided for login.
        
        Returns:
            bool: True if credentials are valid, False otherwise.
        """
        if self.get_user(email) != -1:
            return self.users[email][0] == password
        else:
            return False

    def save(self):
        """
        Save user data from memory back to the file.
        """
        with open(self.filename, "w") as f:
            for user in self.users:
                f.write(user + ";" + self.users[user][0] + ";" + self.users[user][1] + ";" + self.users[user][2] + "\n")

    @staticmethod
    def get_date():
        """
        Get the current date in YYYY-MM-DD format.
        
        Returns:
            str: The current date.
        """
        return str(datetime.datetime.now()).split(" ")[0]
