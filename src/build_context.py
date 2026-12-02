
system_message="""You are a helpful assistant.
Answer user queries briefly and politely in no more than 50 words"""

def build_context(state):
    messages = [
        {"role":"system", "content": system_message}
    ]


    if state['summary']:
        messages.append(
            {
                "role":"system",
                "content": f"Context / Summary from the previous conversation:\n{state['summary']}"
            }
        )

    # Include recent history
    messages.extend(state['history'])

    return messages
