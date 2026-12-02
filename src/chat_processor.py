from src.get_user import get_user, users
from src.get_llm_response import get_llm_response
from src.build_context import build_context
from src.manage_memory import manage_memory
from src.show_memory import show_memory

def chat(config):

    MAX_RECENT_MESSAGE = config['threshold']['MAX_RECENT_MESSAGE']
    SUMMARY_TRIGGER = config['threshold']['SUMMARY_TRIGGER']
    client = config['client']
    model = config['llm']['model']
    user_id = config['user_id']
    query = config['query']

    # Get the user based upon user_id
    state = get_user(user_id)

    # Add the user message
    state['history'].append(
        {
            "role":"user",
            "content":query
        }
    )

    try:
        # Prepare complete context
        messages = build_context(state=state)

        print(f"\nCURRENT USER INPUT: {query}")

        # Get LLM response
        res = get_llm_response(client = client, model = model, messages = messages )

        print(f"CURRENT AI RESPONSE: {res}")

    except Exception as e:
        print(f"LLM RESPONSE ERROR: {e}")
        raise

    # Add assistant response
    state['history'].append(
        {
            "role":'assistant',
            "content":str(res)
        }
    )

    # Manage memory
    state = manage_memory(state = state, MAX_RECENT_MESSAGE = MAX_RECENT_MESSAGE, 
                  SUMMARY_TRIGGER = SUMMARY_TRIGGER, client = client, model = model)

    # Update user state
    users[user_id] = state

    # Show memory
    show_memory(user_id=user_id)
