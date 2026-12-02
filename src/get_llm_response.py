#from openai import OpenAI


def get_llm_response(client, model, messages):
    response = client.chat.completions.create(
    messages = messages,
    model = model
    )

    res = response.choices[0].message.content
    return res or ''