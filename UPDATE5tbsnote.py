import tkinter as tk
from tkinter import messagebox, Toplevel, StringVar
from tkinter.ttk import Label, Button, Entry
from tkcalendar import Calendar
import hashlib
import os

# Constants for user data and image paths
USER_DATA_FILE = "USER_DATA.txt"  # File to store user data
TAXI_IMAGE_PATH = r"C:\Users\stoto\Downloads\pngwing.com.png"  # Relative path to the taxi image

# Path for different backgrounds
BACKGROUND_PATH_MAIN = r"C:\Users\stoto\Downloads\pngwing.com.png"  # Background for the "Continue" page
BACKGROUND_PATH_SELECT_ROLE = r"C:\Users\stoto\Downloads\pngwing.com (6).png"  # Background for the "Select Your Role" page
BACKGROUND_PATH_ACCOUNT = r"C:\Users\stoto\Downloads\new bagc.png"  # Background for "User", "Driver", "Admin" pages

# Constants for password and username length
USERNAME_MIN_LENGTH = 4
USERNAME_MAX_LENGTH = 20
PASSWORD_MIN_LENGTH = 8
PASSWORD_MAX_LENGTH = 16

# Initialize the main window
window = tk.Tk()

# Mock data to simulate available trips for drivers
available_trips = []  # Placeholder for trips available to drivers

def main_homepage():
    window.geometry("600x500")
    window.title("Taxi Booking System")

    # Set background for this page (Continue Page)
    try:
        bg_image = tk.PhotoImage(file=BACKGROUND_PATH_MAIN)
        bg_label = Label(window, image=bg_image)
        bg_label.image = bg_image  # Keep a reference to avoid garbage collection
        bg_label.place(relwidth=1, relheight=1)  # Stretch the background
    except Exception as e:
        print(f"Error loading taxi image: {e}")

    Label(window, text="Welcome to the Taxi Booking System", font=("Algerian", 16), background="yellow", width=40).pack(pady=20)

    # Load and display the taxi image
    try:
        taxi_image = tk.PhotoImage(file=TAXI_IMAGE_PATH)
        taxi_label = Label(window, image=taxi_image)
        taxi_label.image = taxi_image  # Keep a reference to avoid garbage collection
        taxi_label.pack(pady=20)
    except Exception as e:
        print(f"Error loading taxi image: {e}")

    Button(window, text="Continue", width=20, command=lambda: choose_user_type()).place(relx=0.5, rely=0.6, anchor="center")

def choose_user_type():
    for widget in window.winfo_children():
        widget.destroy()

    window.geometry("600x500")
    window.title("Choose User Type")

    # Set background for the "Select Role" page
    try:
        bg_image = tk.PhotoImage(file=BACKGROUND_PATH_SELECT_ROLE)
        bg_label = Label(window, image=bg_image)
        bg_label.image = bg_image  # Keep a reference to avoid garbage collection
        bg_label.place(relwidth=1, relheight=1)
    except Exception as e:
        print(f"Error loading background: {e}")

    Label(window, text="Select Your Role", font=("Arial", 18), background="yellow", width=40).pack(pady=20)

    # User type selection buttons
    Button(window, text="User", width=60, command=lambda: main_account_screen("User")).pack(pady=30)
    Button(window, text="Driver", width=60, command=lambda: main_account_screen("Driver")).pack(pady=30)
    Button(window, text="Admin", width=60, command=lambda: main_account_screen("Admin")).pack(pady=30)

    Button(window, text="Go Back", width=30, command=main_homepage).pack(pady=30)

def main_account_screen(user_type):
    for widget in window.winfo_children():
        widget.destroy()

    window.geometry("600x500")
    window.title("Account Login")

    # Set background for the account screen (same background for User, Driver, Admin)
    try:
        bg_image = tk.PhotoImage(file=BACKGROUND_PATH_ACCOUNT)
        bg_label = Label(window, image=bg_image)
        bg_label.image = bg_image  # Keep a reference to avoid garbage collection
        bg_label.place(relwidth=1, relheight=1)
    except Exception as e:
        print(f"Error loading background: {e}")

    label_frame = tk.Frame(window, background="sky blue")
    label_frame.pack(pady=20)

    Label(label_frame, text=f"Select your action ({user_type})", background="red", width=30, font=("Algerian", 14)).grid(row=6, column=6)

    Button(window, text="Register", width=60, command=lambda: register(user_type)).pack(pady=10)
    Button(window, text="Login", width=60, command=lambda: login(user_type)).pack(pady=10)
    Button(window, text="Exit", width=60, command=window.destroy).pack(pady=10)

    # Add a back button to navigate to the previous page
    Button(window, text="Go Back", width=30, command=lambda: choose_user_type()).pack(pady=20)

def register(user_type):
    register_screen = Toplevel(window)
    register_screen.title("Register")
    register_screen.geometry("600x400")

    # Set background for the registration screen
    try:
        bg_image = tk.PhotoImage(file=BACKGROUND_PATH_ACCOUNT)
        bg_label = Label(register_screen, image=bg_image)
        bg_label.image = bg_image  # Keep a reference to avoid garbage collection
        bg_label.place(relwidth=1, relheight=1)
    except Exception as e:
        print(f"Error loading background: {e}")

    # Variables for user details
    username_var = StringVar()
    password_var = StringVar()
    email_var = StringVar()
    phone_var = StringVar()

    # Form to collect user registration details
    Label(register_screen, text="Please enter details below", background="red").pack(pady=10)
    Label(register_screen, text="Username * ").pack()
    Entry(register_screen, textvariable=username_var).pack()

    Label(register_screen, text="Password * ").pack()
    Entry(register_screen, textvariable=password_var, show="*").pack()

    Label(register_screen, text="Email * ").pack()
    Entry(register_screen, textvariable=email_var).pack()

    Label(register_screen, text="Phone Number * ").pack()
    Entry(register_screen, textvariable=phone_var).pack()

    Label(register_screen, text=f"Username must be between {USERNAME_MIN_LENGTH} and {USERNAME_MAX_LENGTH} characters.",
          font=("Arial", 10), foreground="blue").pack()
    Label(register_screen, text=f"Password must be between {PASSWORD_MIN_LENGTH} and {PASSWORD_MAX_LENGTH} characters.",
          font=("Arial", 10), foreground="blue").pack()

    Button(register_screen, text="Register", width=60,
           command=lambda: register_user(username_var, password_var, email_var, phone_var, register_screen, user_type)).pack(pady=20)

    # Add a back button to navigate to the account selection screen
    Button(register_screen, text="Go Back", width=30, command=lambda: register_screen.destroy()).pack(pady=10)

def register_user(username_var, password_var, email_var, phone_var, register_screen, user_type):
    """Register the user and save data to the file."""
    username_value = username_var.get()
    password_value = password_var.get()
    email_value = email_var.get()
    phone_value = phone_var.get()

    # Validate inputs
    if len(username_value) < USERNAME_MIN_LENGTH or len(username_value) > USERNAME_MAX_LENGTH:
        messagebox.showerror("Error", f"Username must be between {USERNAME_MIN_LENGTH} and {USERNAME_MAX_LENGTH} characters!")
        return

    if len(password_value) < PASSWORD_MIN_LENGTH or len(password_value) > PASSWORD_MAX_LENGTH:
        messagebox.showerror("Error", f"Password must be between {PASSWORD_MIN_LENGTH} and {PASSWORD_MAX_LENGTH} characters!")
        return

    if not username_value or not password_value or not email_value or not phone_value:
        messagebox.showerror("Error", "Please fill in all fields!")
        return

    # Hash the password securely
    hashed_password = hashlib.sha256(password_value.encode()).hexdigest()

    # Save user data to the file with 5 fields
    with open(USER_DATA_FILE, "a") as file:
        file.write(f"{user_type}:{username_value}:{hashed_password}:{email_value}:{phone_value}\n")

    # Clear fields and show success message
    username_var.set("")
    password_var.set("")
    email_var.set("")
    phone_var.set("")
    messagebox.showinfo("Success", f"Registration Successful! {user_type} account created.")
    register_screen.destroy()

def login(user_type):
    login_screen = Toplevel(window)
    login_screen.title("Login")
    login_screen.geometry("600x350")

    # Variables for login details
    username_var = StringVar()
    password_var = StringVar()

    # Login form
    Label(login_screen, text="Please enter your details to login", background="red").pack(pady=10)
    Label(login_screen, text="Username * ").pack()
    Entry(login_screen, textvariable=username_var).pack()

    Label(login_screen, text="Password * ").pack()
    Entry(login_screen, textvariable=password_var, show="*").pack()

    # Pass user_type ("User", "Driver", "Admin") for login validation
    Button(login_screen, text="Login", width=60,
           command=lambda: login_user(username_var, password_var, user_type, login_screen)).pack(pady=20)

    # Add a back button to navigate to the previous screen
    Button(login_screen, text="Go Back", width=30, command=lambda: login_screen.destroy()).pack(pady=10)


def admin_dashboard_page(user_type, username_value):
    admin_screen = Toplevel(window)
    admin_screen.title("Admin Dashboard")
    admin_screen.geometry("600x400")

    # Background setup
    try:
        bg_image = tk.PhotoImage(file=BACKGROUND_PATH_ACCOUNT)
        bg_label = Label(admin_screen, image=bg_image)
        bg_label.image = bg_image
        bg_label.place(relwidth=1, relheight=1)
    except Exception as e:
        print(f"Error loading background: {e}")

    Label(admin_screen, text=f"Admin Dashboard: Welcome {username_value}", font=("Arial", 14)).pack(pady=20)
    Button(admin_screen, text="View All Users", width=30).pack(pady=10)
    Button(admin_screen, text="Manage Bookings", width=30).pack(pady=10)
    Button(admin_screen, text="Logout", width=30, command=admin_screen.destroy).pack(pady=10)


def login_user(username_var, password_var, user_type, login_screen):
    """Validate user login credentials."""
    username_value = username_var.get()
    password_value = password_var.get()

    if not username_value or not password_value:
        messagebox.showerror("Error", "Please enter both username and password!")
        return

    # Hash the entered password
    hashed_password = hashlib.sha256(password_value.encode()).hexdigest()

    # Check if user exists in the data file
    with open(USER_DATA_FILE, "r") as file:
        lines = file.readlines()

    for line in lines:
        # Check if there are exactly 5 elements (user_type, username, password, email, phone)
        parts = line.strip().split(":")
        if len(parts) != 5:
            continue  # Skip invalid lines

        stored_type, stored_username, stored_password, stored_email, stored_phone = parts

        if stored_type == user_type and stored_username == username_value and stored_password == hashed_password:
            messagebox.showinfo("Success", f"Login successful! Welcome {user_type}.")
            login_screen.destroy()

            # Navigate to booking page based on user type
            if user_type == "User":
                user_booking_page(user_type, username_value)
            elif user_type == "Driver":
                driver_booking_page(user_type, username_value)
            elif user_type == "Admin":
                admin_dashboard_page(user_type, username_value)
            return

    messagebox.showerror("Error", "Invalid username or password!")

def user_booking_page(user_type, username):
    """User can pick a destination and book a trip."""
    user_booking_screen = Toplevel(window)
    user_booking_screen.title("Book a Trip")
    user_booking_screen.geometry("600x400")

    # Set background for the user booking screen
    try:
        bg_image = tk.PhotoImage(file=BACKGROUND_PATH_ACCOUNT)
        bg_label = Label(user_booking_screen, image=bg_image)
        bg_label.image = bg_image
        bg_label.place(relwidth=1, relheight=1)
    except Exception as e:
        print(f"Error loading background: {e}")

    Label(user_booking_screen, text=f"Hello {username}, create a booking:", font=("Arial", 14)).pack(pady=10)

    # Input for location and destination
    location_var = StringVar()
    destination_var = StringVar()

    Label(user_booking_screen, text="Current Location").pack()
    Entry(user_booking_screen, textvariable=location_var).pack(pady=10)

    Label(user_booking_screen, text="Destination").pack()
    Entry(user_booking_screen, textvariable=destination_var).pack(pady=10)

    # Calendar for picking the date
    date_label = Label(user_booking_screen, text="Pick a Date")
    date_label.pack(pady=10)

    cal = Calendar(user_booking_screen, selectmode="day", date_pattern="y-mm-dd")
    cal.pack(pady=10)

    # Time picker for picking the time
    time_label = Label(user_booking_screen, text="Pick a Time")
    time_label.pack(pady=10)

    time_var = StringVar()
    time_picker = Entry(user_booking_screen, textvariable=time_var)
    time_picker.pack(pady=10)

    # Cancel booking and create trip buttons
    Button(user_booking_screen, text="Create Booking", width=30, command=lambda: create_user_booking(location_var.get(), destination_var.get(), cal.get_date(), time_var.get(), user_booking_screen)).pack(pady=10)
    Button(user_booking_screen, text="Cancel Trip", width=30, command=user_booking_screen.destroy).pack(pady=10)

def create_user_booking(location, destination, date, time, user_booking_screen):
    """Create a user booking."""
    if not location or not destination or not date or not time:
        messagebox.showerror("Error", "Please fill in all fields!")
        return

    available_trips.append(f"{location} -> {destination} on {date} at {time}")
    messagebox.showinfo("Booking Created", f"Booking created for {location} -> {destination} on {date} at {time}.")
    user_booking_screen.destroy()

def driver_booking_page(user_type, username):
    """Driver sees available trips and accepts them."""
    driver_booking_screen = Toplevel(window)
    driver_booking_screen.title("Available Trips for Drivers")
    driver_booking_screen.geometry("600x400")

    try:
        bg_image = tk.PhotoImage(file=BACKGROUND_PATH_ACCOUNT)
        bg_label = Label(driver_booking_screen, image=bg_image)
        bg_label.image = bg_image
        bg_label.place(relwidth=1, relheight=1)
    except Exception as e:
        print(f"Error loading background: {e}")

    Label(driver_booking_screen, text=f"Hello {username}, available trips:", font=("Arial", 14)).pack(pady=10)

    # List the available trips for the driver
    for trip in available_trips:
        Button(driver_booking_screen, text=trip, width=60).pack(pady=5)

    Button(driver_booking_screen, text="Logout", width=30, command=driver_booking_screen.destroy).pack(pady=20)

if __name__ == "__main__":
    main_homepage()
    window.mainloop()
