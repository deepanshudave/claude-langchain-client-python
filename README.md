# Claude API Integration with LangChain

This project demonstrates how to connect to Anthropic's Claude API using LangChain in Python.

## Project Structure

```
project_1_connect_to_claude_api/
├── main.py              # Main application script
├── config.py            # Configuration settings
├── test_main.py         # Unit tests
├── requirements.txt     # Python dependencies
├── .env.example        # Environment variables template
├── pytest.ini          # Test configuration
├── venv/               # Virtual environment (created after setup)
└── README.md           # This documentation
```

## Prerequisites

- Python 3.7 or higher
- Anthropic API key (get from https://console.anthropic.com)

## Setup Instructions

1. **Clone/Download the project**
   ```bash
   cd project_1_connect_to_claude_api
   ```

2. **Create and activate virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   - Copy `.env.example` to `.env`
   - Add your Anthropic API key:
     ```
     ANTHROPIC_API_KEY=sk-ant-your-actual-api-key-here
     ```

5. **Run the application**
   ```bash
   python main.py
   ```

## How It Works

### Dependencies (`requirements.txt`)
- **langchain**: Framework for building applications with LLMs
- **langchain-anthropic**: Anthropic/Claude integration for LangChain
- **python-dotenv**: Loads environment variables from .env file
- **pytest**: Testing framework for unit tests
- **pytest-mock**: Mocking utilities for pytest
- **pytest-cov**: Coverage reporting for tests

### Configuration (`config.py`)
Centralized configuration management:
```python
class Config:
    ANTHROPIC_API_KEY = os.getenv("ANTHROPIC_API_KEY")  # From environment
    MODEL_NAME = "claude-3-5-sonnet-20241022"          # Configurable model
    MAX_TOKENS = 1000                                   # Response limit
    MAX_MESSAGE_LENGTH = 100                            # Input validation
    EXIT_COMMANDS = ["quit", "exit", "q"]               # Exit options
```

### Main Script (`main.py`)

#### Key Components:

1. **Input Validation**
   ```python
   def validate_api_key(api_key):
       # Validates API key format and length
   
   def validate_user_input(user_input):
       # Validates message length and content
   ```

2. **Interactive Chat Loop**
   ```python
   while True:
       user_input = input("\nYou: ")
       if user_input.lower() in Config.EXIT_COMMANDS:
           break
       # Process message and get Claude response
   ```

3. **Deferred API Connection**
   - Client initialized only when sending messages (saves tokens)
   - No connection made during validation or setup

4. **Comprehensive Error Handling**
   - API key validation with specific error messages
   - Input validation with length limits
   - API connection error handling
   - Keyboard interrupt handling
   - SSL warning suppression

### Key Features

- ✅ **Interactive Chat Loop**: Continuous conversation with exit commands
- ✅ **Input Validation**: Message length and API key format validation
- ✅ **Configurable Settings**: All parameters managed via config.py
- ✅ **Deferred Connection**: API client created only when needed (token-efficient)
- ✅ **Error Handling**: Comprehensive error handling for all failure scenarios
- ✅ **Security**: API key stored securely in environment variables
- ✅ **SSL Warning Suppression**: Clean output without SSL compatibility warnings
- ✅ **Latest Model**: Uses Claude 3.5 Sonnet (October 2024 version)

## Troubleshooting

### Common Issues

1. **404 Model Error**
   - Solution: Update to latest model name (`claude-3-5-sonnet-20241022`)

2. **Missing API Key**
   - Solution: Create `.env` file with `ANTHROPIC_API_KEY=your-key`

3. **SSL Warnings**
   - Solution: Already handled with `warnings.filterwarnings()` in code

4. **Import Errors**
   - Solution: Ensure virtual environment is activated and dependencies installed

### Getting API Key

1. Visit https://console.anthropic.com
2. Sign up/log in
3. Go to "API Keys" section
4. Create new key
5. Copy key to `.env` file

## Testing

The project includes comprehensive unit tests with **94% code coverage**.

### Running Tests

```bash
# Run all tests
pytest

# Run with verbose output
pytest -v

# Run with coverage report
pytest --cov=main --cov=config

# Run specific test file
pytest test_main.py

# Generate HTML coverage report
pytest --cov=main --cov=config --cov-report=html
```

### Test Coverage

- **config.py**: 100% coverage
- **main.py**: 92% coverage  
- **Overall**: 94% coverage

### Test Suites

1. **TestValidateApiKey**: API key validation tests
2. **TestValidateUserInput**: User input validation tests
3. **TestConfig**: Configuration loading tests
4. **TestMainFunction**: Main application flow tests

## Usage Examples

**Interactive chat session:**
```
=== Welcome to Claude API Chat Client ===
Type 'quit/exit/q' to end the conversation

You: What is Python?

Claude: Python is a high-level programming language...

You: Write a function to calculate factorial

Claude: Here's a Python function to calculate factorial...

You: quit
Goodbye!
```

**Exit commands:**
- Type `quit`, `exit`, or `q` to end the conversation

## Architecture

### Project Design Principles

1. **Separation of Concerns**
   - `config.py`: Configuration management
   - `main.py`: Application logic
   - `test_main.py`: Test suite

2. **Token Efficiency**
   - Deferred API connection (no tokens used until message sent)
   - Input validation prevents unnecessary API calls

3. **Error Resilience**
   - Comprehensive validation at every step
   - Graceful error handling with user-friendly messages

4. **Testability**
   - Functions designed for easy mocking
   - 94% test coverage with comprehensive test suites

## Model Information

- **Model**: Claude 3.5 Sonnet (20241022)
- **Max Tokens**: 1000 (configurable in config.py)
- **Pricing**: Pay-per-use via Anthropic API
- **Capabilities**: Text generation, code assistance, analysis, creative writing

## Development Features

- ✅ **Unit Tests**: 94% code coverage
- ✅ **Input Validation**: API key format and message length validation
- ✅ **Configuration Management**: Centralized settings in config.py
- ✅ **Error Handling**: Comprehensive error catching and user feedback
- ✅ **Token Efficiency**: Deferred API connections to minimize costs
- ✅ **Interactive Design**: Chat loop with multiple exit commands
- ✅ **SSL Compatibility**: Automatic warning suppression for clean output

## Security Notes

- ✅ Never commit `.env` files to version control
- ✅ API key stored only in environment variables
- ✅ Input validation prevents malicious content
- ✅ No hardcoded secrets in source code
- ✅ Monitor API usage to avoid unexpected charges