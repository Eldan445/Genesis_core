def process_user_data(data):
    """
    Processes user data safely.
    Fixes KeyError by using .get() or checking for existing keys.
    """
    # Use 'username' if present, fallback to 'name', then 'Unknown User'
    username = data.get('username', data.get('name', 'Unknown User'))
    print(f"Processing: {username}")
    return True

def calculate_growth(users):
    """
    Calculates growth safely.
    Fixes ZeroDivisionError by checking if users is zero.
    """
    if not users or users == 0:
        print("Growth: 0% (No users recorded)")
        return 0
    
    average = 100 / users
    print(f"Growth: {average}%")
    return average

if __name__ == "__main__":
    # Test Case 1: Handling missing 'username' key
    user_info = {"id": 101, "name": "Genesis_User"}
    process_user_data(user_info)

    # Test Case 2: Handling ZeroDivisionError
    calculate_growth(0)