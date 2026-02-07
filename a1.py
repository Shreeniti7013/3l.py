from datetime import date

def calculate_age(birthdate):
    """
    Calculates the current age in years based on a given birth date.
    """
    today = date.today()
    # Subtract birth year from current year
    age = today.year - birthdate.year
    # Adjust age if the birthday hasn't occurred this year yet
    if (today.month, today.day) < (birthdate.month, birthdate.day):
        age -= 1
    return age

# --- Example Usage with User Input ---

print("--- Welcome to the Age Calculator ---")

try:
    # Prompt user for birth date details
    user_year = int(input("Enter your birth year (e.g., 1990): "))
    user_month = int(input("Enter your birth month (e.g., 5 for May): "))
    user_day = int(input("Enter your birth day (e.g., 15): "))
    
    # Create a date object from user input
    user_birthdate = date(user_year, user_month, user_day)
    
    # Calculate and display the age
    age_in_years = calculate_age(user_birthdate)
    print(f"\nYou are {age_in_years} years old.")

except ValueError as e:
    print(f"\nInvalid input. Please ensure you enter valid integer numbers for the date components. Error: {e}")
except Exception as e:
    print(f"\nAn unexpected error occurred: {e}")