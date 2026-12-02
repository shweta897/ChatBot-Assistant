users={}

def get_user(user_id):
    if user_id not in users:
        print("\n***creating a new user")
        users[user_id] = {
                        'summary':'',
                        'history': []
                        }

        print(f"New user created with ID: {user_id}")

    return users[user_id]