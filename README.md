# Basic Agent Demo

A demo presented at **Tech Talk Augusta** showcasing a simple AI agent with tool use, built with the `agent-framework` library, Azure OpenAI, and Streamlit.

The agent features a chat interface with customizable system prompts (pirate, poet, Dr. Seuss, and more) and a live tool that fetches the current 2026 Masters Tournament leaderboard from Augusta National.

## Setup

1. Install dependencies:

   ```sh
   pip install -r requirements.txt
   ```

2. Create a `.env` file with your Azure OpenAI credentials:

   ```
   AZURE_OPENAI_ENDPOINT=<your-endpoint>
   AZURE_OPENAI_API_KEY=<your-api-key>
   AZURE_OPENAI_MODEL=<your-model>
   ```

3. Run the app:

   ```sh
   streamlit run app.py
   ```

   Or via the wrapper:

   ```sh
   python main.py
   ```