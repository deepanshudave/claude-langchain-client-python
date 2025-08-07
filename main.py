import os
os.environ['PYTHONWARNINGS'] = 'ignore::urllib3.exceptions.NotOpenSSLWarning'

import warnings
warnings.filterwarnings('ignore')

from langchain_anthropic import ChatAnthropic
from langchain.schema import HumanMessage
from config import Config

def validate_api_key(api_key):
    """Validate Anthropic API key format"""
    if not api_key:
        return False
    
    if not api_key.startswith('sk-ant-'):
        print("Error: Invalid API key format. Anthropic API keys should start with 'sk-ant-'")
        return False
    
    if len(api_key) < Config.MIN_API_KEY_LENGTH:
        print(f"Error: API key appears too short. Expected at least {Config.MIN_API_KEY_LENGTH} characters.")
        return False
    
    return True

def validate_user_input(user_input):
    """Validate and sanitize user input"""
    if not user_input or not user_input.strip():
        print("Error: Empty message. Please enter a valid message.")
        return False
    
    if len(user_input.strip()) > Config.MAX_MESSAGE_LENGTH:
        print(f"Error: Message too long. Please keep messages under {Config.MAX_MESSAGE_LENGTH} characters.")
        return False
    
    return True

def main():
    print(f"=== {Config.APP_NAME} ===")
    print(f"Type '{'/'.join(Config.EXIT_COMMANDS)}' to end the conversation\n")
    
    # Validate API key
    if not validate_api_key(Config.ANTHROPIC_API_KEY):
        print("Please set a valid ANTHROPIC_API_KEY in your .env file.")
        return
    
    # Chat loop
    while True:
        try:
            user_input = input("\nYou: ").strip()
            
            # Exit commands
            if user_input.lower() in Config.EXIT_COMMANDS:
                print("Goodbye!")
                break
            
            # Validate input
            if not validate_user_input(user_input):
                continue
            
            # Initialize chat client only when needed
            chat = ChatAnthropic(
                model=Config.MODEL_NAME,
                anthropic_api_key=Config.ANTHROPIC_API_KEY,
                max_tokens=Config.MAX_TOKENS
            )
            
            # Send message to Claude
            message = HumanMessage(content=user_input)
            
            print("\nClaude: ", end="", flush=True)
            response = chat.invoke([message])
            print(response.content)
            
        except KeyboardInterrupt:
            print("\n\nExiting...")
            break
        except Exception as e:
            print(f"\nError: {e}")
            print(f"Please try again or type one of: {'/'.join(Config.EXIT_COMMANDS)}")

if __name__ == "__main__":
    main()