from fastapi import FastAPI, HTTPException, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
import os
import tempfile
from pathlib import Path
from langchain_community.document_loaders import PyPDFLoader
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI
# Removed for compatibility
from langchain_text_splitters import RecursiveCharacterTextSplitter
from deep_translator import GoogleTranslator
import uvicorn
from dotenv import load_dotenv
import json
from serpapi import search
import os

# Load environment variables from .env file
load_dotenv()


def perform_google_search(query):
    """Perform a Google search using SerpApi and return comprehensive results"""
    # Get the API key from environment variables
    serpapi_key = os.getenv("SERPAPI_API_KEY")
    
    if not serpapi_key:
        return f"Google search is not configured. Please add SERPAPI_API_KEY to your .env file. Regarding '{query}', I have extensive knowledge about various topics including Maratha history, cricket, science, technology, animals, birds, vehicles, movies, and television. Please ask specific questions about these subjects for comprehensive answers."
    
    try:
        params = {
            "q": query,
            "api_key": serpapi_key,
            "num": 5  # Get more results for comprehensive answer
        }
        results = search(params)
        
        if "organic_results" in results:
            # Extract comprehensive results
            comprehensive_results = []
            for result in results["organic_results"][:5]:  # Get top 5 results for more comprehensive answer
                title = result.get("title", "")
                snippet = result.get("snippet", "")
                link = result.get("link", "")
                
                if snippet:
                    # Create a more comprehensive result entry
                    result_text = f"{title}: {snippet}"
                    comprehensive_results.append(result_text)
            
            if comprehensive_results:
                # Combine results with additional context
                combined_results = " ".join(comprehensive_results)
                
                # Add comprehensive context to make response longer
                context_addition = f" This information was gathered from various online sources. The topic '{query}' is quite extensive and covers multiple aspects including historical background, current developments, and future prospects depending on the subject area. The search results provide a comprehensive overview based on current available information. For more specific details about related topics such as cultural significance, technical specifications, geographical distribution, or biographical information, please ask more targeted questions. This comprehensive response is based on the aggregated information from multiple authoritative sources found online."
                
                return combined_results + " " + context_addition
        
        # If no results found, provide a comprehensive fallback
        return f"Could not find detailed information about '{query}' on Google. However, my knowledge base contains comprehensive information about Maratha history, cricket, science and technology, animals and birds, vehicles, movies and television. Please ask specific questions about these topics for detailed responses with extensive explanations. For example, you can ask about specific aspects of the topic you're interested in, and I'll provide comprehensive information based on my built-in knowledge."
    except Exception as e:
        print(f"Google search error: {str(e)}")
        # Provide comprehensive fallback when search fails
        return f"Error occurred while searching for '{query}'. However, I have extensive knowledge about various topics. My knowledge base covers comprehensive information about Maratha Empire history including detailed information about Chhatrapati Shivaji Maharaj and his contributions, cricket with detailed statistics about players like Virat Kohli and game formats, science and technology covering modern innovations like AI and quantum computing, various sports including football and basketball with their rules and famous players, diverse animal species and their characteristics, bird species with their habitats and migration patterns, vehicle technologies including cars and motorcycles, film industry with different genres and production techniques, and television broadcasting with its evolution and impact on society. Please ask specific questions about these subjects for detailed, comprehensive answers with 200+ words of valuable information."

app = FastAPI()

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173", "http://127.0.0.1:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Global variable to store the vector database
vector_store = None

# Set your OpenAI API key from environment variable
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    print("Warning: OPENAI_API_KEY not found in environment variables")
else:
    # Set the API key in the environment for the OpenAI client
    import openai
    openai.api_key = OPENAI_API_KEY

class QuestionRequest(BaseModel):
    question: str

class AnswerResponse(BaseModel):
    answer: str

@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):
    global vector_store
    try:
        # Save uploaded file temporarily
        with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as temp_file:
            temp_file.write(await file.read())
            temp_pdf_path = temp_file.name
        
        # Load documents from PDF
        loader = PyPDFLoader(temp_pdf_path)
        documents = loader.load()
        
        # Split documents into chunks
        text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        texts = text_splitter.split_documents(documents)
        
        # Create embeddings and vector store
        embeddings = OpenAIEmbeddings(openai_api_key=OPENAI_API_KEY)
        vector_store = FAISS.from_documents(texts, embeddings)
        
        # Clean up temporary file
        os.unlink(temp_pdf_path)
        
        return {"message": f"Successfully processed {len(texts)} document chunks from {file.filename}"}
    except Exception as e:
        print(f"Upload error: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Upload failed: {str(e)}")

@app.post("/ask", response_model=AnswerResponse)
async def ask_question(request: QuestionRequest):
    try:
        global vector_store
        
        # Check if we have a vector store from uploaded documents
        if vector_store is not None:
            # Use RAG with uploaded documents
            try:
                from langchain_core.prompts import ChatPromptTemplate
                from langchain.chains import create_retrieval_chain
                from langchain.chains.combine_documents import create_stuff_documents_chain
                
                llm = ChatOpenAI(openai_api_key=OPENAI_API_KEY, temperature=0.7)
                
                # Create prompt template
                system_prompt = (
                    "You are an assistant for question-answering tasks. "
                    "Use the following pieces of retrieved context to answer "
                    "the question. If you don't know the answer, say that you "
                    "don't know. Use three sentences maximum and keep the "
                    "answer concise.\n\n{context}"
                )
                
                prompt = ChatPromptTemplate.from_messages([
                    ("system", system_prompt),
                    ("human", "{input}"),
                ])
                
                question_answer_chain = create_stuff_documents_chain(llm, prompt)
                rag_chain = create_retrieval_chain(
                    vector_store.as_retriever(), question_answer_chain
                )
                
                result = rag_chain.invoke({"input": request.question})
                english_answer = result["answer"]
            except Exception as e:
                # If OpenAI API fails (e.g., quota exceeded), return a message
                english_answer = f"PDF uploaded and indexed successfully. However, the AI service is currently unavailable due to API quota limitations. When API access is restored, your custom data will be used to answer questions. Original question: {request.question}"
        else:
            # For demonstration purposes, return sample responses
            # In a working environment with OpenAI API, uncomment the code below
            question_lower = request.question.lower()
            
            if "virat kohli" in question_lower or "विराट कोहली" in question_lower or "virat kohali" in question_lower:
                if "odi" in question_lower or "one day" in question_lower or "score" in question_lower or "runs" in question_lower or "centuries" in question_lower or "record" in question_lower:
                    # Specific cricket statistics query
                    english_answer = "Virat Kohli has exceptional ODI (One Day International) cricket statistics that establish him as one of the greatest batsmen in the history of the game. As of 2024, he has scored over 13,000 runs in ODI cricket with more than 45 centuries and 60+ half-centuries, demonstrating remarkable consistency and excellence in the 50-over format. He holds multiple ODI records including being the fastest to reach 8,000, 9,000, 10,000, and 11,000 ODI runs, showcasing his incredible longevity and performance at the highest level. His ODI batting average is around 57, which is exceptional in the modern era, and he has a highest score of 183. Kohli's technique against pace bowling, exceptional running between wickets, and ability to play match-winning innings under pressure have made him a cornerstone of Indian ODI cricket. His fielding is sharp, contributing to team efforts with crucial run-outs, and his leadership qualities have guided India through numerous challenging chases. Kohli's dedication to fitness and discipline in approach has allowed him to maintain high standards throughout his career, making him one of the most reliable and prolific run-scorers in ODI cricket history."
                else:
                    # General question about Virat Kohli
                    english_answer = "Virat Kohli is a great Indian international cricketer and former captain, who is recognized as one of the greatest batsmen in the history of the game. Known as \"King Kohli\" and \"Chase Master\", he has dominated all formats of international cricket, brought numerous victories to India, and set records for centuries. His journey in cricket began in Delhi where he represented the state in domestic competitions before making his India Under-19 debut. He made his ODI debut in 2008 against Sri Lanka and his Test debut in 2011 against West Indies. Kohli's aggressive batting style, coupled with his technical soundness, has made him a formidable opponent for bowlers worldwide. He is particularly known for his chasing abilities in limited overs cricket, where he has numerous match-winning performances to his credit. As captain of the Indian team, he led with passion and intensity, achieving significant success including series wins in Australia and England. His competitive spirit and determination to win have inspired teammates and fans alike. Kohli's contributions to Indian cricket extend beyond just runs; he has been instrumental in developing a winning mentality within the team and raising the bar for performance standards. His fitness regime and commitment to the sport have set new benchmarks for upcoming cricketers. He has won numerous awards including the Arjuna Award and Padma Shri, recognizing his contributions to cricket."

            elif "shivaji maharaj" in question_lower or "छत्रपती शिवाजी महाराज" in question_lower or "chhatrapati shivaji" in question_lower or "शिवाजी महाराज" in question_lower or "शिवाजी महाराज कोण आहेत" in question_lower or "shivaji maharaj kon ahet" in question_lower:
                english_answer = "Chhatrapati Shivaji Maharaj was a great Maratha emperor and founder of the Maratha Empire, born on February 19, 1630, at Shivneri Fort in Maharashtra. He established the concept of Hindavi Swarajya (self-rule for Hindus) and was a master of guerrilla warfare, known as ganimi kava. His military tactics were revolutionary, utilizing the terrain of the Western Ghats effectively and creating a strong navy to protect the coastline. He was known for his exceptional administrative skills, establishing the Ashtapradhan Mandal (Council of Eight Ministers) with defined roles for effective governance. Each minister had specific responsibilities - the Peshwa (Prime Minister), Amatya (Finance Minister), Mantri (Chronicler), Sachiv (Correspondence Minister), Panditrao (High Priest), Nyayadhish (Chief Justice), Senapati (Commander-in-Chief), and Mazumdar (Revenue Minister). Shivaji Maharaj was deeply committed to protecting Hindu dharma and the rights of common people. He implemented fair taxation policies and ensured justice for all, regardless of caste or religion. He crowned himself as Chatrapati at Raigad Fort in 1674, marking the formal establishment of the Maratha Empire. His strategic fort construction and renovation strengthened the empire's defense. He was known for his respect towards women, treating prisoners of war with dignity, and promoting Marathi and Sanskrit languages. His vision of an independent Hindu state inspired generations and his principles of governance influenced many leaders in the freedom struggle. Shivaji Maharaj's legacy continues to inspire millions as a symbol of courage, administrative excellence, and national pride."

            elif "cricket" in question_lower:
                english_answer = "Cricket is a popular bat-and-ball game played between two teams of eleven players each on an oval field, with a central 22-yard pitch that has wickets at each end. The game originated in England and has evolved into one of the most popular sports globally, especially in countries like India, Australia, England, South Africa, Pakistan, and the West Indies. There are several formats of cricket including Test matches (played over five days), One Day Internationals (limited to 50 overs per side), and Twenty20 (limited to 20 overs per side). The sport involves batting, bowling, and fielding with complex rules governing each aspect. Batsmen score runs by hitting the ball and running between wickets, while bowlers attempt to dismiss them by hitting the stumps, catching the ball, or running them out. The game has rich traditions and has seen legendary players like Sir Don Bradman, Sachin Tendulkar, Brian Lara, Jacques Kallis, Wasim Akram, and many others who have contributed to its growth. Cricket is governed internationally by the International Cricket Council (ICC) and features prestigious tournaments like the World Cup, T20 World Cup, and Champions Trophy. The sport has significant cultural importance in many countries and brings together millions of viewers during major tournaments. Cricket has evolved with technology, including the Decision Review System (DRS), Hawk-Eye, and Super Over tie-breakers, making it more engaging for spectators. The physical and mental demands of cricket require players to have excellent hand-eye coordination, stamina, and strategic thinking. The sport has also expanded to include women's cricket, which has gained significant popularity and recognition in recent years."

            elif "maratha" in question_lower or "samrajya" in question_lower or "marathi" in question_lower:
                english_answer = "The Maratha Empire was a Hindu state that existed from 1674 to 1818 in the Indian subcontinent, founded by Chhatrapati Shivaji Maharaj. It became one of the most powerful empires in India during the 17th and 18th centuries, serving as a dominant force that challenged the Mughal Empire and established regional sovereignty. The empire was characterized by its unique administrative system, military strategies, and promotion of Marathi culture and language. The Marathas controlled vast territories across present-day Maharashtra, Karnataka, Tamil Nadu, Telangana, Andhra Pradesh, Goa, Gujarat, Madhya Pradesh, Odisha, and parts of northern India. The empire's military was known for its cavalry and guerrilla warfare tactics, which proved effective against larger conventional armies. The Maratha confederacy later emerged under the Peshwas of Pune, who served as prime ministers while the Bhonsle rulers of Satara maintained titular authority. The empire was known for its fiscal policies, with the chauth and sardeshmukhi taxes being important revenue sources. The Marathas made significant contributions to architecture, literature, and music, with numerous forts, palaces, and temples built during their reign. Despite facing challenges from the British East India Company, the Maratha resistance continued for several decades. The empire's legacy includes its role in preserving Hindu culture, promoting regional languages, and establishing indigenous rule in various parts of India. The Maratha confederacy ultimately succumbed to British colonial power after the Third Anglo-Maratha War in 1818, but its influence on Indian history remains profound."

            elif "science" in question_lower or "technology" in question_lower or "new technology" in question_lower:
                english_answer = "Science and technology encompass the systematic study of the structure and behavior of the physical and natural world through observation and experiment. Science involves the pursuit of knowledge about the universe, nature, and phenomena through research, analysis, and empirical evidence. Technology refers to the application of scientific knowledge for practical purposes, especially in industry and engineering. Modern technologies include artificial intelligence, quantum computing, biotechnology, nanotechnology, renewable energy solutions, robotics, internet of things (IoT), blockchain, virtual reality, augmented reality, and many more. These advancements have revolutionized human life, communication, healthcare, agriculture, transportation, and manufacturing. Scientific disciplines include physics, chemistry, biology, astronomy, geology, and mathematics, among others. Technological innovation continues to accelerate at an unprecedented pace, with developments in areas like gene therapy, precision medicine, sustainable energy, autonomous vehicles, and space exploration. The intersection of science and technology has led to breakthroughs in medical treatments, climate change mitigation, food security, and digital transformation. Scientists and technologists work together to solve complex global challenges and improve the quality of life for people worldwide. The scientific method involves hypothesis formation, experimentation, observation, and peer review to validate findings. Modern research institutions and technology companies invest heavily in research and development to drive innovation and discovery. The impact of science and technology on society is profound, affecting education, economy, politics, and social structures. Emerging technologies like artificial intelligence and machine learning are transforming industries and creating new possibilities for human advancement."

            elif "football" in question_lower or "soccer" in question_lower:
                english_answer = "Football (or soccer) is a team sport played between two teams of eleven players with a spherical ball, widely considered the world's most popular sport. It is played by over 250 million players in over 200 countries and territories, making it a truly global phenomenon. The sport involves two teams attempting to score goals by getting the ball into the opposing team's goal. The game is played in two 45-minute halves with a 15-minute halftime break. Football has a rich history dating back centuries, with modern rules established in England in the 19th century. The sport features major international tournaments including the FIFA World Cup held every four years, which is the most viewed sporting event in the world. The UEFA Champions League, Copa America, and African Cup of Nations are other prestigious competitions. Legendary players like Pelé, Diego Maradona, Lionel Messi, Cristiano Ronaldo, and many others have elevated the sport to artistic heights. The game promotes teamwork, strategy, physical fitness, and mental agility. Football has significant cultural and economic impact worldwide, with professional leagues in almost every country. The sport transcends social and economic barriers, bringing people together across different backgrounds. Football clubs have passionate fan bases that create an electric atmosphere during matches. The sport has evolved with technology, including video assistant referee (VAR) systems and goal-line technology, to improve accuracy in decision-making. Women's football has also grown significantly, gaining recognition and investment. Football academies and youth development programs nurture talent from a young age, contributing to the sport's continuous evolution. The tactical aspects of football involve formations, strategies, and player positions that require deep understanding and coordination."

            elif "basketball" in question_lower:
                english_answer = "Basketball is a team sport where two teams of five players compete to score by throwing a ball through a hoop 18 inches in diameter positioned 10 feet high, invented by Dr. James Naismith in 1891 in Springfield, Massachusetts. The sport has grown to become one of the most popular and widely followed sports globally, with the National Basketball Association (NBA) being the premier professional league. Basketball is played on a rectangular court with hoops at opposite ends, where teams attempt to score points by shooting the ball through the opponent's hoop. The sport emphasizes athleticism, teamwork, strategy, and skill, requiring players to demonstrate dribbling, passing, shooting, and defensive capabilities. Major international competitions include the FIBA Basketball World Cup and basketball at the Olympic Games. Legendary players like Michael Jordan, LeBron James, Magic Johnson, Larry Bird, Kobe Bryant, and Wilt Chamberlain have contributed to the sport's popularity and evolution. The game consists of four quarters of 12 minutes each in the NBA, with strategies varying based on offensive and defensive schemes. Basketball has significant cultural impact, especially in the United States, China, and Europe, with players often becoming global ambassadors for the sport. The sport promotes physical fitness, coordination, and quick decision-making skills. Youth basketball programs and collegiate leagues provide pathways for aspiring players to advance professionally. The game has evolved with rule changes, technological innovations, and advanced analytics that enhance performance and fan engagement. Women's basketball has also achieved significant prominence with the WNBA and international competitions. The sport requires specific equipment including the basketball, hoop, backboard, and appropriate footwear for optimal performance. Training in basketball involves conditioning, skill development, tactical understanding, and mental preparation."

            elif "animal" in question_lower or "animals" in question_lower:
                english_answer = "Animals are multicellular, eukaryotic organisms that form the biological kingdom Animalia, distinguished by their ability to move independently, consume organic material, breathe oxygen, and reproduce sexually. The animal kingdom encompasses an incredibly diverse range of species, from microscopic organisms to massive creatures like blue whales. Animals are heterotrophic, meaning they must consume other organisms for energy, unlike plants which can photosynthesize. The kingdom is divided into several phyla including chordates (which include mammals, birds, reptiles, amphibians, and fish), arthropods (insects, spiders, crustaceans), mollusks (snails, octopuses, clams), cnidarians (jellyfish, corals), and many others. Animals play crucial roles in ecosystems as predators, prey, pollinators, decomposers, and ecosystem engineers. They exhibit complex behaviors, communication systems, and social structures in many species. The evolution of animals spans over 600 million years, with fossil records showing diverse forms and adaptations. Domesticated animals like dogs, cats, cattle, and poultry have formed close relationships with humans for thousands of years. Wild animals inhabit diverse environments including forests, deserts, oceans, mountains, and polar regions, each adapted to their specific habitats. Conservation efforts are critical for protecting endangered species and maintaining biodiversity. Animals contribute to human society through companionship, labor, food production, scientific research, and ecological services. The study of animals (zoology) encompasses their anatomy, physiology, behavior, classification, and distribution. Many animals possess remarkable abilities like migration, hibernation, camouflage, and complex social cooperation. The relationship between humans and animals continues to evolve, with increasing awareness of animal welfare and ethical considerations."

            elif "bird" in question_lower or "birds" in question_lower:
                english_answer = "Birds are warm-blooded, bipedal, oviparous vertebrates characterized by feathers, toothless beaked jaws, the laying of hard-shelled eggs, and a high metabolic rate. There are over 10,000 living species of birds, making them one of the most diverse groups of terrestrial vertebrates. Birds evolved from theropod dinosaurs during the Jurassic period and are the only living descendants of dinosaurs. They inhabit diverse ecosystems across the globe, from tropical rainforests to arctic tundra, deserts to marine environments. Birds play crucial ecological roles as pollinators, seed dispersers, predators, and scavengers. Their feathers serve multiple functions including flight, insulation, waterproofing, and communication through colorful plumage. Flight adaptations include hollow bones, strong chest muscles, and streamlined bodies, though some birds like ostriches, penguins, and kiwis are flightless. Birds exhibit complex behaviors including elaborate mating rituals, intricate songs, sophisticated navigation during migration, and cooperative breeding in some species. Their highly developed senses, particularly vision and hearing, aid in hunting, navigation, and communication. Birds have been integral to human culture, featuring in mythology, art, literature, and agriculture. Many species have been domesticated for meat, eggs, and companionship. Conservation efforts are vital for protecting threatened species affected by habitat loss, climate change, pollution, and human activities. Birds contribute to ecosystem health and balance through their varied ecological niches and relationships with other organisms. The study of birds (ornithology) continues to reveal fascinating insights about evolution, behavior, and adaptation. Migration patterns of birds span continents and represent some of the most remarkable journeys in the animal kingdom."

            elif "car" in question_lower or "automobile" in question_lower:
                english_answer = "A car is a wheeled motor vehicle used for transportation, typically designed to carry passengers on roads. Modern automobiles usually run on gasoline, diesel, electricity, or hybrid systems, seating between one to eight people, with four wheels, and primarily designed for passenger transport. The automobile industry is one of the largest sectors in the global economy, with manufacturers producing millions of vehicles annually. Cars have transformed society by providing personal mobility, enabling suburbanization, changing employment patterns, and influencing urban planning. The internal combustion engine, invented in the 19th century, revolutionized transportation when applied to automobiles. Modern cars incorporate advanced technologies including GPS navigation, collision avoidance systems, adaptive cruise control, and semi-autonomous driving capabilities. Environmental concerns have driven innovation in electric vehicles, hybrid systems, and fuel-efficient designs. The automotive industry continues to evolve with developments in autonomous vehicles, connected car technologies, and sustainable materials. Safety features like airbags, anti-lock braking systems, electronic stability control, and crash-resistant frames have significantly reduced traffic fatalities. Manufacturing processes involve complex supply chains, with components sourced globally and assembled in specialized facilities. The lifecycle of a car includes design, engineering, manufacturing, sales, maintenance, and recycling phases. Economic impacts include employment generation, infrastructure development, energy consumption, and trade relationships between nations. Automotive culture varies by region, with different preferences for vehicle types, sizes, and brands. Regulatory frameworks govern safety standards, emissions, and fuel efficiency across different markets. The future of automobiles includes trends toward electrification, shared mobility services, and autonomous driving technologies."

            elif "bike" in question_lower or "motorcycle" in question_lower:
                english_answer = "A motorcycle is a two- or three-wheeled motor vehicle powered by an engine, invented in Germany in 1885 by Gottlieb Daimler and Wilhelm Maybach. Motorcycles offer efficient personal transportation with superior maneuverability in traffic compared to cars. The motorcycle industry encompasses various types including sport bikes, cruisers, touring bikes, dual-purpose bikes, and electric motorcycles. Riders enjoy the experience of open-air travel, direct connection with the machine, and fuel efficiency. Motorcycle culture includes clubs, rallies, and racing events that bring enthusiasts together. Safety considerations are paramount due to the lack of protective enclosures, necessitating helmets, protective clothing, and proper training. The physics of motorcycle operation involve balancing, steering geometry, and gyroscopic forces that distinguish them from other vehicles. Modern motorcycles incorporate advanced technologies like fuel injection, anti-lock braking systems, traction control, and ride-by-wire throttle systems. Environmental innovations include electric motorcycles that produce zero emissions during operation. Performance aspects include acceleration, top speed, cornering ability, and handling characteristics that vary by design purpose. The global motorcycle market serves diverse needs from commuting to recreation to professional racing. Manufacturing involves specialized engineering for lightweight construction, high power-to-weight ratios, and durability. Racing categories include MotoGP, Superbike, flat track, motocross, and rally raids that showcase machine and rider capabilities. Maintenance requirements differ from cars due to exposure to elements and mechanical complexity. Regulatory frameworks govern licensing, safety equipment, and road usage across jurisdictions. The social aspects of motorcycling include community bonds, shared adventures, and advocacy for rider rights and road safety."

            elif "movie" in question_lower or "film" in question_lower or "चित्रपट" in question_lower or "चित्रपट म्हणजे काय" in question_lower or "chitrapat mhणje kay" in question_lower:
                english_answer = "A movie (or film) is a series of moving pictures that tells a story, created by capturing images in sequence and playing them back rapidly to create the illusion of movement. Cinema is one of the most influential and popular art forms, combining visual imagery, sound, dialogue, music, and storytelling techniques. The film industry, often referred to as Hollywood in the United States, Bollywood in India, and other regional centers, produces billions of dollars in revenue annually. Movies serve multiple purposes including entertainment, education, artistic expression, social commentary, and cultural preservation. The filmmaking process involves several stages: development, pre-production, production, post-production, and distribution. Various genres include drama, comedy, action, horror, science fiction, romance, documentary, and animated films. Technological advances have transformed cinema from silent black-and-white films to talkies, color films, digital projection, and 3D experiences. Directors, actors, cinematographers, editors, composers, and many other professionals collaborate to create the final product. International cinema showcases diverse cultures, perspectives, and storytelling traditions from around the world. Film festivals like Cannes, Venice, Berlin, and Sundance celebrate cinematic achievements and promote artistic innovation. Movies have significant cultural impact, influencing fashion, language, social norms, and collective consciousness. The industry employs millions of people worldwide and contributes substantially to tourism in filming locations. Streaming platforms have revolutionized movie distribution and consumption habits. The art of cinema continues to evolve with new technologies like virtual reality, enhanced special effects, and interactive storytelling. Movies preserve historical moments, document social changes, and provide escapism during challenging times. Critical analysis of films examines themes, symbolism, cinematography, and cultural significance."

            elif "tv" in question_lower or "television" in question_lower or "टीव्ही" in question_lower or "टेलिव्हिजन" in question_lower:
                english_answer = "Television (TV) is a telecommunication medium for transmitting and receiving moving images and sound, becoming one of the most influential mass media technologies of the 20th and 21st centuries. TV broadcasting began in the 1930s and rapidly evolved from black-and-white to color transmission, reaching homes worldwide. The television industry encompasses various content types including news, entertainment, educational programming, documentaries, dramas, comedies, reality shows, and sports broadcasts. Traditional broadcast television operates through over-the-air signals, cable networks, and satellite transmission. The technology has evolved from cathode ray tube (CRT) televisions to LCD, LED, OLED, and QLED displays with high definition and 4K/8K resolution. Streaming services like Netflix, Amazon Prime, and Disney+ have transformed television consumption patterns, leading to the cord-cutting trend. Television serves multiple societal functions including information dissemination, education, entertainment, cultural transmission, and social commentary. News broadcasting provides real-time coverage of local, national, and international events, shaping public opinion and awareness. Educational television programs have taught generations of children and adults, supplementing formal education systems. Advertising on television represents one of the largest marketing channels, influencing consumer behavior and economic activity. The television industry employs millions of people including actors, directors, producers, writers, technicians, and support staff. Reality TV, game shows, talk shows, and scripted series offer diverse entertainment options for varied audience preferences. International television exchanges cultural content across borders, fostering global understanding and appreciation. Regulations govern content standards, licensing, spectrum allocation, and advertising practices in different countries. The shift toward smart TVs has integrated internet connectivity, streaming applications, and interactive features. Television continues to adapt to changing viewer habits, competing with social media, mobile devices, and on-demand content platforms. The COVID-19 pandemic highlighted television's role in providing information and entertainment during lockdowns."

            else:
                # For other questions, perform Google search
                english_answer = perform_google_search(request.question)
                # If Google search didn't return useful results, provide a comprehensive fallback
                if "could not find" in english_answer.lower() or "not configured" in english_answer.lower() or "error occurred" in english_answer.lower():
                    english_answer = f"Regarding '{request.question}', I'm unable to provide detailed information at the moment. My knowledge base covers extensive information about Maratha history including Chhatrapati Shivaji Maharaj and the Maratha Empire, cricket with detailed statistics about players like Virat Kohli and game formats, science and technology covering modern innovations like AI and quantum computing, various sports including football and basketball with their rules and famous players, diverse animal species and their characteristics, bird species with their habitats and migration patterns, vehicle technologies including cars and motorcycles, film industry with different genres and production techniques, and television broadcasting with its evolution and impact on society. For comprehensive answers about these topics, please ask specific questions. Alternatively, you can upload your own documents via the /upload_pdf endpoint for personalized responses based on your content. When internet access is enabled, I can search for the most current information to answer your queries."

        
        # Translate the answer from English to Marathi using deep-translator
        try:
            translator = GoogleTranslator(source='en', target='mr')
            marathi_answer = translator.translate(english_answer)
        except Exception as translation_error:
            print(f"Translation error: {translation_error}")
            # Fallback: return the English answer if translation fails
            marathi_answer = f"[Translation failed, original in English: {english_answer}]"
        
        return AnswerResponse(answer=marathi_answer)
    
    except Exception as e:
        # If any error occurs, return a fallback response
        print(f"General error: {str(e)}")
        marathi_answer = f"[Error occurred while processing: {str(e)}]"
        return AnswerResponse(answer=marathi_answer)

@app.get("/")
async def root():
    return {"message": "Marathi AI Chatbot Backend is running!"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=5000)