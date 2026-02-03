from fpdf import FPDF

def create_maratha_history_pdf():
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Title
    pdf.set_font("Helvetica", size=16)
    pdf.cell(200, 10, txt="History of Maratha Empire", ln=True, align='C')
    pdf.ln(10)
    
    # Content
    pdf.set_font("Helvetica", size=12)
    content = """The Maratha Empire was a Hindu state that existed from 1674 to 1818 in the Indian subcontinent. 
Founded by Chhatrapati Shivaji Maharaj, it became one of the most powerful empires in India during the 17th and 18th centuries.
    
Chhatrapati Shivaji Maharaj was born on February 19, 1630. His father was Shahaji Bhonsle and his mother was Jijabai.
He established an independent governance system called Swarajya.
    
The capital of the Maratha Empire was initially at Raigad. Shivaji Maharaj established an administrative council known as the Ashtapradhan Mandal.
This council included ministers such as P sachiv, P Pandit, Amatya, Mantri, Nitnemukhya, and others.
    
The Maratha Empire period is historically significant as it reduced Mughal dominance in India and protected Hindu religion and culture."""
    
    for line in content.split('\n'):
        if line.strip():
            pdf.cell(0, 10, txt=line.strip(), ln=True)
    
    pdf.output("maratha_history_eng.pdf")
    print("Created: maratha_history_eng.pdf")

def create_cricket_players_pdf():
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Title
    pdf.set_font("Helvetica", size=16)
    pdf.cell(200, 10, txt="Information about Cricket Players", ln=True, align='C')
    pdf.ln(10)
    
    # Content
    pdf.set_font("Helvetica", size=12)
    content = """Virat Kohli: Former captain of the Indian cricket team and an excellent batsman. He is known as "King Kohli".
He is an exceptional cover drive player and holds numerous centuries in international cricket.
    
Sachin Tendulkar: Known as the "God of Cricket" in Indian cricket. He completed 100 international centuries.
He was born on April 24, 1973 in Mumbai, Maharashtra.
    
MS Dhoni: Former captain of the Indian cricket team famous as a finisher. He is known as "Thala".
He won the 2007 T20 World Cup, 2011 Cricket World Cup, and 2013 Champions Trophy.
    
Rohit Sharma: Holder of the record for most centuries in ODIs and T20s. He is known as "Hitman".
He scored 3 ODI centuries in a single ODI series."""
    
    for line in content.split('\n'):
        if line.strip():
            pdf.cell(0, 10, txt=line.strip(), ln=True)
    
    pdf.output("cricket_players_eng.pdf")
    print("Created: cricket_players_eng.pdf")

def create_science_technology_pdf():
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Title
    pdf.set_font("Helvetica", size=16)
    pdf.cell(200, 10, txt="Science and Technology", ln=True, align='C')
    pdf.ln(10)
    
    # Content
    pdf.set_font("Helvetica", size=12)
    content = """Science is a systematic enterprise that builds and organizes knowledge in the form of testable explanations and predictions.
Technology is the practical application of scientific knowledge.
    
Artificial Intelligence (AI): This involves giving machines the ability to think like humans.
Machine Learning is a subset of AI that learns from data.
    
Quantum Computing: This is a new generation computer system that uses quantum mechanics principles.
This system can perform very complex calculations at high speed.
    
Biotechnology: Industrial application of biological sciences. Used for medicines, agriculture, and environment.
    
Nanotechnology: Creating and studying materials at a very small scale (nanometer level)."""
    
    for line in content.split('\n'):
        if line.strip():
            pdf.cell(0, 10, txt=line.strip(), ln=True)
    
    pdf.output("science_technology_eng.pdf")
    print("Created: science_technology_eng.pdf")

def create_animals_birds_pdf():
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Title
    pdf.set_font("Helvetica", size=16)
    pdf.cell(200, 10, txt="Animals and Birds", ln=True, align='C')
    pdf.ln(10)
    
    # Content
    pdf.set_font("Helvetica", size=12)
    content = """Animals: Living beings that consume other organisms to survive. They have abilities to move, communicate, and perform other functions.
    
Lion: Known as the king of the jungle. It is extremely powerful and lives in groups.
In India, Asiatic lions are found in Gir National Park.
    
Elephant: Largest land animal. Very intelligent with long tusks.
In India, elephants are found in Kerala, Karnataka, and Assam.
    
Birds: Animals with wings that can fly. Their bodies are covered with feathers.
    
Peacock: National bird of India. Has beautiful feathers and performs dances.
    
Crow: Highly intelligent bird. Can mimic some words and lives long.
    
Cow: Considered sacred in Hindu religion. Its milk, dung, and urine have various uses."""
    
    for line in content.split('\n'):
        if line.strip():
            pdf.cell(0, 10, txt=line.strip(), ln=True)
    
    pdf.output("animals_birds_eng.pdf")
    print("Created: animals_birds_eng.pdf")

def create_vehicles_pdf():
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Title
    pdf.set_font("Helvetica", size=16)
    pdf.cell(200, 10, txt="Vehicles", ln=True, align='C')
    pdf.ln(10)
    
    # Content
    pdf.set_font("Helvetica", size=12)
    content = """Vehicles are machines that increase human mobility, transporting people from one place to another.
    
Car: Four-wheeled vehicle powered by electricity, petrol, or diesel.
Generally designed for 4 to 8 people and used for general transportation.
    
Motorcycle: Two-wheeled vehicle that can travel at high speeds and navigate through traffic.
Harley Davidson, Honda, Yamaha are famous brands.
    
Bus: Vehicle designed for multiple passengers. Used for public transportation.
Technically, a large car is called a bus.
    
Truck: Large vehicle for cargo transportation. Moves heavy goods from one place to another.
Tata, Ashok Leyland are famous truck brands."""
    
    for line in content.split('\n'):
        if line.strip():
            pdf.cell(0, 10, txt=line.strip(), ln=True)
    
    pdf.output("vehicles_eng.pdf")
    print("Created: vehicles_eng.pdf")

if __name__ == "__main__":
    create_maratha_history_pdf()
    create_cricket_players_pdf()
    create_science_technology_pdf()
    create_animals_birds_pdf()
    create_vehicles_pdf()
    print("\nAll sample PDFs have been created successfully!")
    print("You can now upload these PDFs to train your Marathi chatbot.")
    print("\nTo use your own Marathi content:")
    print("1. Create PDFs with your Marathi text content")
    print("2. Upload them to the /upload_pdf endpoint")
    print("3. Ask questions in English about the content")
    print("4. Receive answers in Marathi based on your documents")