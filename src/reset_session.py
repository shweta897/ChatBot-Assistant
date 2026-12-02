from src.get_user import users

def reset_session(user_id):
    if user_id in users:
        users[user_id] ={
            "summary":'',
            'history':[]
        }

        print(f"The converstaion for USER: {user_id} has been reset successfuly")
    else:
        print(f"USER: {user_id} is not found!")