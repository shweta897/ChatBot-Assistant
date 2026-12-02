from src.get_user import users

def show_memory(user_id):
    if user_id not in users:
        print("User does not exist")
        return

    state = users[user_id]

    print("\n=====USER MEMORY====")

    print(f"\nUSER ID: {user_id}")
    print(f"SUMMARY:")
    print(state['summary'] or "Summary not available")

    print("\nRECENT HISTORY:")
    for msg in state['history']:
        print(f"{msg['role']}: {msg['content']}")

    print('\n=================================================================\n')