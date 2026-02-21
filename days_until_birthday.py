from datetime import datetime

# Get current date
current_date = datetime.now()

# Get user's birth month and day
birth_month = int(input("Enter your birth month (1-12): "))
birth_day = int(input("Enter your birth day (1-31): "))

# Create a birthday datetime object for this year
birthday = datetime(current_date.year, birth_month, birth_day)

if birthday < current_date:
    # If it has, calculate the next birthday in the following year
    birthday = datetime(current_date.year + 1, birth_month, birth_day)

# Calculate the difference in days between the current date and the next birthday
days_until_birthday = (birthday - current_date).days

print(f"There are {days_until_birthday} days until your next birthday!")
