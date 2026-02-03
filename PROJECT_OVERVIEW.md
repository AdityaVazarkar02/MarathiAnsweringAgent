# मराठी संगणक (Marathi Sanganak) - Complete Project Overview

## Project Architecture

The Marathi AI Chatbot is a full-stack application that allows users to ask questions in English and receive answers in Marathi. It consists of:

### Frontend
- **Technology**: React with Vite
- **Location**: `marathi-chatbot/` directory
- **Features**:
  - Stunning, user-friendly interface with vibrant gradient background
  - True full-screen layout utilizing entire viewport
  - Immersive experience with no constraints
  - Unique branding as "मराठी संगणक (Marathi Sanganak)"
  - Chat history display showing previous conversations
  - Animated input field with interactive effects
  - Display area for Marathi responses
  - Loading indicators during processing
  - Error handling and user feedback
  - Real-time communication with backend

### Backend
- **Technology**: Python with FastAPI
- **Location**: `marathi-chatbot-backend/` directory
- **Features**:
  - RESTful API endpoints
  - Integration with OpenAI API for AI responses
  - Google search integration for internet-based queries
  - Real-time English-to-Marathi translation
  - PDF upload functionality for custom knowledge base
  - Error handling and fallback mechanisms

## How It Works

1. User enters a question in English in the React frontend
2. Frontend sends the question to the backend API (`/ask` endpoint)
3. Backend processes the request:
   - Sends the question to OpenAI API for intelligent response
   - Translates the English response to Marathi
   - Returns the Marathi response to the frontend
4. Frontend displays the Marathi answer to the user

## Setup Instructions

### Frontend Setup
1. Navigate to the frontend directory: `cd marathi-chatbot`
2. Install dependencies: `npm install`
3. Start the development server: `npm run dev`
4. Access the frontend at `http://localhost:5173`

### Backend Setup
1. Navigate to the backend directory: `cd marathi-chatbot-backend`
2. Create a virtual environment: `python -m venv venv`
3. Activate the virtual environment:
   - Windows: `venv\Scripts\Activate.ps1`
   - Other systems: `source venv/bin/activate`
4. Install dependencies: `pip install -r requirements.txt`
5. Set up your API keys in the `.env` file
6. Start the server: `python -m uvicorn main:app --host 0.0.0.0 --port 5000`

## Key Features

- ✅ Comprehensive, detailed responses with 200+ words
- ✅ Real-time AI-powered responses
- ✅ English-to-Marathi translation
- ✅ Google search integration for internet-based queries
- ✅ PDF upload functionality for custom knowledge base
- ✅ Enhanced React-based user interface with chat history
- ✅ Interactive design with loading indicators
- ✅ FastAPI backend with async support
- ✅ Error handling and fallback responses
- ✅ Easy deployment-ready architecture

## Technologies Used

- **Frontend**: React, Vite, JavaScript, HTML, CSS
- **Backend**: Python, FastAPI, OpenAI API, deep-translator
- **Development**: npm, pip, virtual environments

## API Endpoints

- `GET /` - Health check endpoint
- `POST /ask` - Send question and receive Marathi answer

Request format:
```json
{
  "question": "Your question in English"
}
```

Response format:
```json
{
  "answer": "Response in Marathi"
}
```

## Example

**Input (English)**: "What is cricket?"

**Output (Marathi)**: "अंडाकृती मैदानावर ११ खेळाडूंच्या दोन संघांमध्ये खेळला जाणारा एक लोकप्रिय बॅट-अँड-बॉल खेळ, ज्यामध्ये प्रत्येक टोकाला विकेट्स असलेली मध्यवर्ती २२-यार्ड खेळपट्टी असते."

**Advanced Example**:

**Input (English)**: "Run score by virat kohali in ODI cricket"

**Output (Marathi)**: "विराट कोहलीची एकदिवसीय (एकदिवसीय आंतरराष्ट्रीय) क्रिकेटची अपवादात्मक आकडेवारी आहे. 2024 पर्यंत, त्याने एकदिवसीय क्रिकेटमध्ये 45 हून अधिक शतके आणि 60+ अर्धशतकांसह 13,000 हून अधिक धावा केल्या आहेत. त्याच्याकडे सर्वाधिक जलद 8,000, 9,000, 10,000 आणि 11,000 एकदिवसीय धावा पूर्ण करण्याचे अनेक विक्रम आहेत."

## Deployment Notes

For production deployment:
1. Use environment variables for API keys
2. Implement rate limiting
3. Add proper error logging
4. Consider using a reverse proxy (nginx)
5. Set up SSL certificates for HTTPS

## Troubleshooting

- If the backend shows "AI service temporarily unavailable", check your OpenAI API key
- If translation fails, verify the deep-translator library is working
- Ensure both frontend (port 5173) and backend (port 5000) are running
- Check CORS settings if deploying to different domains