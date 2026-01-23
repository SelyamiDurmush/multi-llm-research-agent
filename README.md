# AI Research Assistant

## Description

This is an AI-powered research assistant built using LangChain. The agent leverages multiple large language models (LLMs) such as OpenAI GPT, Google Gemini, and Anthropic Claude to perform research tasks. It uses tools like DuckDuckGo search and Wikipedia to gather information and provides structured responses based on user queries.

The project demonstrates how to create a tool-calling agent that can research topics, summarize information, and provide sources.

## Features

- **Multi-LLM Support**: Easily switch between different language models by enabling/disabling them in the code.
- **Tool Integration**: Includes search tools for web and Wikipedia lookups.
- **Structured Output**: Uses Pydantic models to ensure consistent, parseable responses.
- **Environment Configuration**: Securely manages API keys via environment variables.

## Installation

1. **Clone the repository**:

   ```bash
   git clone https://github.com/your-username/ai-agent.git
   cd ai-agent
   ```

2. **Create a virtual environment**:

   ```bash
   python -m venv venv
   ```

3. **Activate the virtual environment**:
   - On Windows:
     ```bash
     venv\Scripts\activate
     ```
   - On macOS/Linux:
     ```bash
     source venv/bin/activate
     ```

4. **Install dependencies**:

   ```bash
   pip install -r requirements.txt
   ```

5. **Set up environment variables**:
   Create a `.env` file in the root directory and add your API keys:
   ```
   GOOGLE_API_KEY=your_google_api_key_here
   OPENAI_API_KEY=your_openai_api_key_here
   ANTHROPIC_API_KEY=your_anthropic_api_key_here
   ```
   Note: Obtain API keys from the respective providers (Google AI Studio, OpenAI, Anthropic).

## Usage

1. Ensure the virtual environment is activated.

2. Run the agent:
   ```bash
   python main.py
   ```

The script currently has a hardcoded query. To change the research topic, edit the `query` variable in `main.py`.

Example output will include:

- Topic
- Summary
- Source URLs
- Tools used

## Project Structure

- `main.py`: Main script that sets up the agent and runs the query.
- `tools.py`: Defines the tools (DuckDuckGo search and Wikipedia).
- `requirements.txt`: Lists all Python dependencies.
- `.env`: Environment variables (not included in version control).

## Requirements

- Python 3.8+
- API keys for the LLMs you wish to use

See `requirements.txt` for a full list of dependencies.

## Contributing

Feel free to fork the repository and submit pull requests. For major changes, please open an issue first to discuss what you would like to change.

## License

This project is licensed under the MIT License.
