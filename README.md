# Simple Chatbot

A simple chatbot application built using Streamlit and LangChain, powered by the Groq API. This project allows users to interact with various language models through an intuitive web interface.

## Features

- **Model Selection**: Choose from multiple language models including Qwen, Groq Compound, Llama 3.1, and OpenAI GPT.
- **Customizable Parameters**: Adjust temperature and maximum output tokens to fine-tune responses.
- **Real-time Streaming**: Responses are streamed in real-time for a smooth user experience.
- **Secure API Key Input**: Enter your Groq API key securely in the sidebar.
- **User-friendly Interface**: Clean and simple UI built with Streamlit.

## Installation

1. Clone the repository:
   ```bash
   git clone https://github.com/your-username/simplechatbot.git
   cd simplechatbot
   ```

2. Install the required dependencies:
   ```bash
   pip install -r requirements.txt
   ```

   Or using the pyproject.toml:
   ```bash
   pip install .
   ```

## Usage

1. Obtain a Groq API key from [Groq Console](https://console.groq.com/).

2. Run the Streamlit app:
   ```bash
   streamlit run main.py
   ```

3. Open your browser and navigate to the provided URL (usually `http://localhost:8501`).

4. In the sidebar:
   - Enter your Groq API key.
   - Select your preferred model.
   - Adjust temperature and max tokens as needed.

5. Enter your query in the chat input and receive responses from the selected model.

## Requirements

- Python >= 3.14
- Groq API Key
- Dependencies listed in `requirements.txt`:
  - langchain
  - langchain-core
  - langchain-community
  - langchain-google-genai
  - langchain-groq
  - streamlit

## Project Structure

- `main.py`: Main application file containing the Streamlit app and chatbot logic.
- `pyproject.toml`: Project configuration and dependencies.
- `requirements.txt`: List of Python dependencies.
- `README.md`: This file.

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## License

This project is open source. Please check the license file for more details.