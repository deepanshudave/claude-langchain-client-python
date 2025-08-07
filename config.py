import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    # API Configuration (only API key from env)
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")
    MODEL_NAME = "claude-3-5-sonnet-20241022"
    MAX_TOKENS = 1000
    
    # Input Validation Configuration
    MAX_MESSAGE_LENGTH = 100
    MIN_API_KEY_LENGTH = 50
    
    # Application Configuration
    APP_NAME = "Welcome to Claude API Chat Client"
    EXIT_COMMANDS = ["quit", "exit", "q"]
    
    # Warning Suppression
    SUPPRESS_SSL_WARNINGS = True