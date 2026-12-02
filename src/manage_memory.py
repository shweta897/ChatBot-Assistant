from src.summarise_old_messages import summarise_old_messages

def manage_memory(state, MAX_RECENT_MESSAGE, SUMMARY_TRIGGER, client, model):
    history = state['history']

    if len(history) <= SUMMARY_TRIGGER:
        return state

    print("\n==SUMMARY TRIGGER INVOKED==")
    print(f"\nTOTAL MESSAGES: {len(state['history'])}")

    old_messages = history[: - MAX_RECENT_MESSAGE]

    if not old_messages:
        return

    updated_summary = summarise_old_messages(
        existing_summary = state['summary'],
        old_messages = old_messages,
        client = client,
        model = model
    )

    if updated_summary:
        state['summary'] = updated_summary
        state['history'] = history[-MAX_RECENT_MESSAGE:]

        print(f"**MEMORY UPDATED**")
    
    return state