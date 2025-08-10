import sys
from langchain.prompts.chat import (
    AIMessagePromptTemplate,
    ChatPromptTemplate,
    HumanMessagePromptTemplate,
    SystemMessagePromptTemplate,
)

from gen_ai_hub.proxy.langchain.openai import ChatOpenAI
from gen_ai_hub.proxy.core.proxy_clients import get_proxy_client

import os
import json


def main():
    print("Hello from your Python CLI app!")
    load_aicore_env()
    proxy_client = get_proxy_client('gen-ai-hub')

    chat_llm = ChatOpenAI(proxy_model_name='gpt-4o', proxy_client=proxy_client)
    template = 'You are a helpful assistant that translates english to pirate.'

    system_message_prompt = SystemMessagePromptTemplate.from_template(template)

    example_human = HumanMessagePromptTemplate.from_template('Hi')
    example_ai = AIMessagePromptTemplate.from_template('Ahoy!')
    human_template = '{text}'

    human_message_prompt = HumanMessagePromptTemplate.from_template(human_template)
    chat_prompt = ChatPromptTemplate.from_messages(
        [system_message_prompt, example_human, example_ai, human_message_prompt])

    chain = chat_prompt | chat_llm

    response = chain.invoke({'text': 'I love planking.'})
    print(response.content)

def load_aicore_env():
    """
    Loads properties from .aicore/config.json and sets them as environment variables
    with the same names (AICORE_CLIENT_ID, etc).
    """
    config_path = os.path.join(os.path.dirname(__file__), '.aicore', 'config.json')
    if not os.path.exists(config_path):
        print(f"Config file not found: {config_path}")
        return
    with open(config_path, 'r') as f:
        config = json.load(f)
    for key, value in config.items():
        if value is not None and isinstance(value, str):
            os.environ[key] = value
            print(f"Set {key} = {value} as environment variable")

if __name__ == "__main__":
    main()