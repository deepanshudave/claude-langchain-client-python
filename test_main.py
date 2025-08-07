import pytest
from unittest.mock import patch, MagicMock
import os
from main import validate_api_key, validate_user_input
from config import Config


class TestValidateApiKey:
    """Test cases for API key validation"""
    
    def test_valid_api_key(self):
        """Test valid API key format"""
        valid_key = "sk-ant-" + "x" * 100
        assert validate_api_key(valid_key) == True
    
    def test_empty_api_key(self):
        """Test empty API key"""
        assert validate_api_key("") == False
        assert validate_api_key(None) == False
    
    def test_invalid_prefix(self):
        """Test API key with invalid prefix"""
        with patch('builtins.print') as mock_print:
            result = validate_api_key("invalid-key")
            assert result == False
            mock_print.assert_called_with("Error: Invalid API key format. Anthropic API keys should start with 'sk-ant-'")
    
    def test_too_short_api_key(self):
        """Test API key that's too short"""
        with patch('builtins.print') as mock_print:
            short_key = "sk-ant-short"
            result = validate_api_key(short_key)
            assert result == False
            mock_print.assert_called_with(f"Error: API key appears too short. Expected at least {Config.MIN_API_KEY_LENGTH} characters.")


class TestValidateUserInput:
    """Test cases for user input validation"""
    
    def test_valid_input(self):
        """Test valid user input"""
        assert validate_user_input("Hello Claude!") == True
        assert validate_user_input("What is Python?") == True
    
    def test_empty_input(self):
        """Test empty input"""
        with patch('builtins.print') as mock_print:
            assert validate_user_input("") == False
            assert validate_user_input("   ") == False
            assert validate_user_input(None) == False
            mock_print.assert_called_with("Error: Empty message. Please enter a valid message.")
    
    def test_too_long_input(self):
        """Test input that exceeds maximum length"""
        with patch('builtins.print') as mock_print:
            long_message = "x" * (Config.MAX_MESSAGE_LENGTH + 1)
            result = validate_user_input(long_message)
            assert result == False
            mock_print.assert_called_with(f"Error: Message too long. Please keep messages under {Config.MAX_MESSAGE_LENGTH} characters.")
    
    def test_max_length_input(self):
        """Test input at exactly maximum length"""
        max_message = "x" * Config.MAX_MESSAGE_LENGTH
        assert validate_user_input(max_message) == True


class TestConfig:
    """Test cases for configuration"""
    
    def test_config_values(self):
        """Test that config has expected default values"""
        assert Config.MODEL_NAME == "claude-3-5-sonnet-20241022"
        assert Config.MAX_TOKENS == 1000
        assert Config.MIN_API_KEY_LENGTH == 50
        assert Config.EXIT_COMMANDS == ["quit", "exit", "q"]
        assert Config.SUPPRESS_SSL_WARNINGS == True
    
    @patch.dict(os.environ, {'ANTHROPIC_API_KEY': 'sk-ant-test-key'})
    def test_api_key_from_env(self):
        """Test that API key is loaded from environment"""
        # Reload config to pick up the mocked environment
        from importlib import reload
        import config
        reload(config)
        assert config.Config.ANTHROPIC_API_KEY == 'sk-ant-test-key'


class TestMainFunction:
    """Test cases for main function behavior"""
    
    @patch('main.input', side_effect=['quit'])
    @patch('main.validate_api_key', return_value=True)
    @patch('builtins.print')
    def test_main_quit_command(self, mock_print, mock_validate_key, mock_input):
        """Test that main function handles quit command"""
        from main import main
        main()
        
        # Check if goodbye message was printed
        mock_print.assert_any_call("Goodbye!")
    
    @patch('main.validate_api_key', return_value=False)
    @patch('builtins.print')
    def test_main_invalid_api_key(self, mock_print, mock_validate_key):
        """Test main function with invalid API key"""
        from main import main
        main()
        
        mock_print.assert_any_call("Please set a valid ANTHROPIC_API_KEY in your .env file.")
    
    @patch('main.input', side_effect=['hello', 'quit'])
    @patch('main.validate_api_key', return_value=True)
    @patch('main.validate_user_input', return_value=True)
    @patch('main.ChatAnthropic')
    @patch('builtins.print')
    def test_main_successful_message(self, mock_print, mock_chat_class, mock_validate_input, mock_validate_key, mock_input):
        """Test main function with successful message"""
        # Mock the chat response
        mock_chat_instance = MagicMock()
        mock_response = MagicMock()
        mock_response.content = "Hello! How can I help you?"
        mock_chat_instance.invoke.return_value = mock_response
        mock_chat_class.return_value = mock_chat_instance
        
        from main import main
        main()
        
        # Verify ChatAnthropic was called with correct parameters
        mock_chat_class.assert_called_with(
            model=Config.MODEL_NAME,
            anthropic_api_key=Config.ANTHROPIC_API_KEY,
            max_tokens=Config.MAX_TOKENS
        )
        
        # Verify response was printed
        mock_print.assert_any_call("Hello! How can I help you?")
    
    @patch('main.input', side_effect=['hello', 'quit'])
    @patch('main.validate_api_key', return_value=True)
    @patch('main.validate_user_input', return_value=True)
    @patch('main.ChatAnthropic', side_effect=Exception("API Error"))
    @patch('builtins.print')
    def test_main_api_error(self, mock_print, mock_chat_class, mock_validate_input, mock_validate_key, mock_input):
        """Test main function handles API errors"""
        from main import main
        main()
        
        # Check that error was printed
        mock_print.assert_any_call("\nError: API Error")
        mock_print.assert_any_call(f"Please try again or type one of: {'/'.join(Config.EXIT_COMMANDS)}")


if __name__ == "__main__":
    pytest.main([__file__])