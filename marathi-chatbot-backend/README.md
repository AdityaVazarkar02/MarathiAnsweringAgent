# Marathi AI Chatbot Backend

This is the backend for the Marathi AI Chatbot that translates English questions to Marathi answers using OpenAI and Google Translate.

## Prerequisites

- Python 3.8 or higher
- OpenAI API key

## Installation

1. Clone the repository
2. Navigate to the backend directory
3. Install the required dependencies:

```bash
pip install -r requirements.txt
```

4. Set up your environment variables:
   - Copy `.env.example` to `.env`
   - Add your OpenAI API key to the `.env` file

## Running the Application

```bash
# First, install dependencies
pip install -r requirements.txt

# Then run the application
python main.py
```

The backend will start on `http://localhost:5000`

## Setting up API Keys

1. Sign up for an OpenAI API key at [platform.openai.com](https://platform.openai.com/signup)
2. Copy the `.env` file and add your OpenAI API key:
   ```
   OPENAI_API_KEY=your_actual_openai_api_key_here
   ```

## API Endpoints

- `GET /` - Health check endpoint
- `POST /ask` - Send a question and receive a Marathi answer

Example request body for `/ask`:
```json
{
  "question": "What is cricket?"
}
```

Example response:
```json
{
  "answer": "अंडाकृती मैदानावर ११ खेळाडूंच्या दोन संघांमध्ये खेळला जाणारा एक लोकप्रिय बॅट-अँड-बॉल खेळ, ज्यामध्ये प्रत्येक टोकाला विकेट्स असलेली मध्यवर्ती २२-यार्ड खेळपट्टी असते."
}
```