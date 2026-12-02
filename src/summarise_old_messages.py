from src.get_llm_response import get_llm_response

def summarise_old_messages(existing_summary, old_messages, client, model):
    old_text = "\n".join([f"{d['role']}: {d['content']}" for d in old_messages])

    prompt = f"""Existing Summary:
    {existing_summary or ('No Existing summary available')}

Update the summary. Preserve relevant information, facts, preferences, issues resolved or pending, important names, IDs, locations, constraints, etc.
Remove repetition of small talks. Do not invent any facts or suggest anything.
Return only the updated summary"""

    summary_response = get_llm_response(client, model, messages=[{"role":"system", "content":prompt},
                                          {"role":"user", "content": old_text}])

    return summary_response