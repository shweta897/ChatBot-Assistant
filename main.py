import os
from openai import OpenAI
from src.config_loader import load_config
from src.chat_processor import chat
from dotenv import load_dotenv

def main():
    try:
        # Load configuration file
        config = load_config(config_path="config/config.yaml")

        load_dotenv() # Load environment variables from .env file
        # Load environment variables and generate client
        api_key = os.getenv(config['llm']['api_key'])
        client = OpenAI(api_key=api_key)

    except Exception as e:
        print(f"Pipeline setup failed: {e}")
        return

    user_id = input("Enter your user_id : ")

    while True:
        query = input("Enter your query (type 'exit' to quit): ")
        if query.strip().casefold() in {"exit", "quit"}:
            print("Exiting chat.")
            break
        if not query.strip():
            continue

        # Setting up the input user_id , its query and the client to the config dictionary for passing to chat function    
        config['client'] = client
        config['user_id'] = user_id
        config['query'] = query

        try:
            chat(config=config)
        except Exception as e:
            print(f"Pipeline Failed: {e}")


if __name__ == '__main__':
    main()
    