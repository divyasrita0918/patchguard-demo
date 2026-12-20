def divide(a, b):
    if b == 0:
        raise ValueError("Cannot divide by zero")
    return a / b


def get_user(user_id):
    query = "SELECT * FROM users WHERE id = " + str(user_id)
    return query
