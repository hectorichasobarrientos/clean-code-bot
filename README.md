# The Clean Code Bot 🤖

A Python CLI tool that analyzes poorly written or undocumented source code and returns a clean, optimized version following SOLID principles. Powered by the Groq Cloud API for lightning-fast LLM inference.

## Features
- **Automated Refactoring:** Restructures spaghetti code into SOLID, maintainable classes/functions.
- **Documentation Generation:** Automatically generates Python Docstrings or JSDoc.
- **Secure Integration:** Built-in safeguards against file-system abuse and prompt injection.
- **Chain-of-Thought Explanation:** Explains *why* changes were made before writing code.

## Environment Setup & Groq API

This tool requires a Groq API key to function.

1. **Create an account:** Go to [console.groq.com](https://console.groq.com) and sign up for a free account.
2. **Generate an API Key:** Navigate to the "API Keys" section in the Groq console and click "Create API Key".
3. **Store it securely:**
   Copy `.env.example` to a new file named `.env`:
   ```bash
   cp .env.example .env