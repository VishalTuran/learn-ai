# OpenAI API Key Setup

To use the OpenAI API in your project, follow these steps to set up your API key:

## Steps

1. **Obtain an API Key**:
   - Go to the [OpenAI API Keys page](https://platform.openai.com/account/api-keys).
   - Log in with your OpenAI account.
   - Create a new API key and copy it.

2. **Set the API Key in Your Environment**:
   - Add the API key to your environment variables for secure access.
   - On Linux/Mac:
     ```bash
     export OPENAI_API_KEY="your-api-key-here"
     ```
   - On Windows (Command Prompt):
     ```cmd
     set OPENAI_API_KEY="your-api-key-here"
     ```

3. **Keep Your API Key Secure**:
   - Do not hardcode the API key in your code.
   - Avoid sharing your API key publicly.

## Additional Resources

- [OpenAI Documentation](https://platform.openai.com/docs/)
- [API Key Best Practices](https://platform.openai.com/docs/guides/security-best-practices)