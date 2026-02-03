# Marathi AI Chatbot - RAG System Instructions

## System Overview

This is a bilingual RAG (Retrieval-Augmented Generation) system that allows users to ask questions in English and receive answers in Marathi. The system supports custom document training via PDF uploads.

## Current Status

The system is currently running with sample responses. When you provide a valid OpenAI API key, you can:
1. Upload PDF documents with custom content
2. Ask questions about the content in English
3. Receive answers in Marathi based on your documents

## How to Use the System

### 1. Comprehensive Knowledge Base (Works Now)
The system provides detailed responses with 200+ words about:
- Maratha Empire history (including Chhatrapati Shivaji Maharaj)
- Cricket players and rules with detailed statistics
- Science and technology with modern innovations
- Animals and birds with detailed characteristics
- Vehicles with technical specifications
- Movies and films with industry insights
- Television and media with broadcasting details
- Indian personalities with comprehensive biographies

For questions outside these topics, the system will search Google for current information when internet access is enabled (requires valid SERPAPI_API_KEY). Otherwise, it provides helpful guidance on how to get better responses.

Try asking questions like:
- "Who is virat kohali" → Gets general Marathi response about Virat Kohli
- "Run score by virat kohali in ODI cricket" → Gets specific ODI statistics in Marathi
- "What are Virat Kohli records in cricket?" → Gets detailed records in Marathi
- "What is cricket?" → Gets Marathi explanation of cricket
- "Tell me about Maratha Empire" → Gets Marathi history of Maratha Empire
- "Who is Shivaji Maharaj" → Gets Marathi biography of Shivaji Maharaj
- "Shivaji Maharaj kon ahet?" → Gets Marathi biography of Shivaji Maharaj
- "What is movie" → Gets Marathi explanation of movies/films
- "What is film" → Gets Marathi explanation of movies/films
- "What is TV" → Gets Marathi explanation of television
- "What is television" → Gets Marathi explanation of television

### 2. Adding Your Own Content and Internet Search (Requires Valid API Keys)

#### Step 1: Update Your API Keys
1. Edit the `.env` file in this directory
2. Replace the placeholders with your actual API keys:
   ```
   OPENAI_API_KEY=your_valid_openai_api_key_here
   SERPAPI_API_KEY=your_valid_serpapi_key_here
   ```
   Note: You can get a free SERP API key from https://serpapi.com/
3. Restart the server

With valid API keys, the system will:
- Allow PDF uploads for custom knowledge base
- Enable internet search capabilities for current information
- Process questions outside the built-in knowledge base
- Provide real-time answers with internet connectivity

#### Step 2: Upload PDF Documents
Create a PDF with your content (e.g., Marathi history, cricket statistics, science facts, etc.) and upload it using:

```bash
curl -X POST http://localhost:5000/upload_pdf -F "file=@your_document.pdf"
```

Or use the upload_pdf.py script:
```bash
python upload_pdf.py
```

#### Step 3: Ask Questions About Your Content
Once uploaded, ask questions in English about your content:
- "What did you learn about the Maratha Empire?"
- "Tell me about cricket according to the document"
- "Explain the science concepts from the PDF"

The system will search your uploaded documents and provide answers in Marathi.

## Sample PDFs Included

Five sample PDFs have been created for testing:
1. `maratha_history_eng.pdf` - Information about the Maratha Empire
2. `cricket_players_eng.pdf` - Information about cricket players
3. `science_technology_eng.pdf` - Science and technology concepts
4. `animals_birds_eng.pdf` - Information about animals and birds
5. `vehicles_eng.pdf` - Information about different types of vehicles

## Creating Your Own Content

To create PDFs with your own Marathi content:

1. Write your content in English (as the current PDF creation tool doesn't support Marathi characters)
2. Create a PDF with your content
3. Upload it to the system
4. The system will use your content to answer questions in Marathi

## Architecture

- **Frontend**: React app at http://localhost:5173
- **Backend**: FastAPI server at http://localhost:5000
- **RAG Pipeline**: Uses FAISS vector stores and OpenAI embeddings
- **Translation**: English to Marathi using deep-translator
- **PDF Processing**: PyPDF2 for document loading

## Troubleshooting

- **API Quota Exceeded**: If you see "insufficient_quota" errors, your OpenAI API key has reached its usage limit. Either upgrade your plan or wait until the quota resets.
- **Upload Failures**: Make sure your PDF files are not password-protected and are in a standard PDF format.
- **Encoding Issues**: If you see strange characters, it's likely an encoding issue with the response display, but the underlying functionality still works.

## Next Steps

1. Obtain a valid OpenAI API key
2. Update the `.env` file with your API key
3. Upload your custom PDF documents
4. Start asking questions in English to get Marathi responses based on your documents

The system is ready for your custom content once you have a valid API key!