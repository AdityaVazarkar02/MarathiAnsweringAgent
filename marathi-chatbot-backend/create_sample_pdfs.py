from fpdf import FPDF
from datetime import datetime

def create_maratha_history_pdf():
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", size=16)
    pdf.cell(200, 10, txt="मराठा साम्राज्याचा इतिहास", ln=True, align='C')
    pdf.ln(10)
    
    # Content
    pdf.set_font("Arial", size=12)
    content = """
    मराठा साम्राज्य हे 1674 साली छत्रपती शिवाजी महाराज यांनी स्थापन केलेले एक हिंदू साम्राज्य होते. 
    ते 1818 पर्यंत अस्तित्वात होते आणि भारतीय उपखंडातील सर्वात शक्तिशाली साम्राज्यांपैकी एक होते.
    
    छत्रपती शिवाजी महाराजांचा जन्म 19 फेब्रुवारी 1630 रोजी झाला. त्यांचे वडील शहाजी भोसले आणि 
    आई जिजाऊभागीन होत्या. त्यांनी देशात स्वराज्य नामक एक स्वतंत्र शासनपद्धती स्थापन केली.
    
    मराठा साम्राज्याची राजधानी रायगड येथे होती. शिवाजी महाराजांनी अष्टप्रधान मंडळ नामक 
    प्रशासकीय यंत्रणा स्थापन केली. त्यात सदर, मंत्री, अमात्य, संस्थान, सरनोबत, सरआसामी, 
    पंडितराव आणि नायक यांचा समावेश होता.
    
    मराठा साम्राज्याचा कालखंड अतिशय महत्वाचा आहे कारण त्याने भारतातील मुघलांचे प्रभुत्व कमी केले 
    आणि हिंदू धर्म आणि संस्कृतीचे संरक्षण केले.
    """
    
    for line in content.split('\n'):
        if line.strip():
            pdf.cell(0, 10, txt=line.strip(), ln=True)
    
    pdf.output("maratha_history.pdf")
    print("Created: maratha_history.pdf")

def create_cricket_players_pdf():
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", size=16)
    pdf.cell(200, 10, txt="क्रिकेट खेळाडूंची माहिती", ln=True, align='C')
    pdf.ln(10)
    
    # Content
    pdf.set_font("Arial", size=12)
    content = """
    विराट कोहली: भारतीय क्रिकेट संघाचे माजी कर्णधार आणि एक उत्कृष्ट फलंदाज. त्यांना "किंग कोहली" म्हणून ओळखले जाते.
    ते एक उत्कृष्ट चेंडू खेळणारा फलंदाज आहेत आणि त्यांच्या शतकांची संख्या अतिशय उच्च आहे.
    
    सचिन तेंडुलकर: भारतीय क्रिकेटचे "गॉड ऑफ क्रिकेट" म्हणून ओळखले जाते. त्यांनी 100 आंतरराष्ट्रीय शतके पूर्ण केली.
    त्यांचा जन्म 24 एप्रिल 1973 रोजी मुंबई, महाराष्ट्र येथे झाला.
    
    महेंद्रसिंग धोनी: भारतीय क्रिकेट संघाचे माजी कर्णधार आणि फिनिशर म्हणून प्रसिद्ध. त्यांना "थला" म्हणून ओळखले जाते.
    त्यांनी 2007 T20 विश्वचषक, 2011 क्रिकेट विश्वचषक आणि 2013 चॅम्पियन्स ट्रॉफी जिंकली.
    
    रोहित शर्मा: वनडे आणि T20 विश्वविक्रमाचे धारक. त्यांना "हिटमॅन" म्हणून ओळखले जाते.
    त्यांनी 3 वनडे शतके एका वनडे मालिकेत झळकावली आहेत.
    """
    
    for line in content.split('\n'):
        if line.strip():
            pdf.cell(0, 10, txt=line.strip(), ln=True)
    
    pdf.output("cricket_players.pdf")
    print("Created: cricket_players.pdf")

def create_science_technology_pdf():
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", size=16)
    pdf.cell(200, 10, txt="विज्ञान आणि तंत्रज्ञान", ln=True, align='C')
    pdf.ln(10)
    
    # Content
    pdf.set_font("Arial", size=12)
    content = """
    विज्ञान हे निसर्गाचे निरीक्षण, अभ्यास आणि विश्लेषण करणारे एक प्रणालीकृत प्रयत्न आहे.
    तंत्रज्ञान हे विज्ञानाचे व्यावहारिक उपयोगात रूपांतर आहे.
    
    कृत्रिम बुद्धिमत्ता (AI): यामध्ये मशीनला मानवासारखे विचार करण्याची क्षमता दिली जाते.
    मशीन लर्निंग ही AI ची उपशाखा आहे जी डेटा वापरून शिकते.
    
    क्वांटम कंप्युटिंग: ही एक नवीन पिढीची संगणक प्रणाली आहे जी क्वांटम मेकेनिक्सचे सिद्धांत वापरते.
    ही प्रणाली खूप जटिल गणना अतिशय वेगाने करू शकते.
    
    बायोटेक्नॉलॉजी: जीवशास्त्राचे औद्योगिक उपयोगात रूपांतर. औषधे, कृषी आणि पर्यावरणासाठी वापरली जाते.
    
    नॅनोटेक्नॉलॉजी: अत्यंत लहान पातळीवर (नॅनोमीटर) वस्तू बनवणे आणि त्यांचा अभ्यास करणे.
    """
    
    for line in content.split('\n'):
        if line.strip():
            pdf.cell(0, 10, txt=line.strip(), ln=True)
    
    pdf.output("science_technology.pdf")
    print("Created: science_technology.pdf")

def create_animals_birds_pdf():
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", size=16)
    pdf.cell(200, 10, txt="प्राणी आणि पक्षी", ln=True, align='C')
    pdf.ln(10)
    
    # Content
    pdf.set_font("Arial", size=12)
    content = """
    प्राणी: प्राणी हे सजीव असतात जे इतर सजीवांचे सेवन करून जगतात. त्यांना चालण्याची, बोलण्याची 
    आणि इतर गोष्टी करण्याची क्षमता असते.
    
    सिंह: वनांचा राजा म्हणून ओळखला जातो. तो अतिशय शक्तिशाली प्राणी आहे आणि गटात राहतो.
    भारतात गिर नॅशनल पार्क मध्ये एशियाई सिंह आढळतात.
    
    हत्ती: सर्वात मोठा स्थलीय प्राणी. तो अतिशय बुद्धिमान आहे आणि लांब शिंग असते.
    भारतात केरळ, कर्नाटक, आसाम मध्ये हत्ती आढळतात.
    
    पक्षी: पंख असलेले प्राणी जे उडू शकतात. त्यांचे शरीर पिसांनी झाकलेले असते.
    
    मोर: भारताचा राष्ट्रीय पक्षी. त्याचे सुंदर पंख असतात आणि तो नृत्य करतो.
    
    कावळा: अतिशय बुद्धिमान पक्षी. तो काही शब्द बोलू शकतो आणि जास्त काळ जगतो.
    
    गाय: हिंदू धर्मात पवित्र मानली जाते. तिचे दूध, शेण, गोमूत्र यांचा उपयोग होतो.
    """
    
    for line in content.split('\n'):
        if line.strip():
            pdf.cell(0, 10, txt=line.strip(), ln=True)
    
    pdf.output("animals_birds.pdf")
    print("Created: animals_birds.pdf")

def create_vehicles_pdf():
    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()
    
    # Title
    pdf.set_font("Arial", size=16)
    pdf.cell(200, 10, txt="वाहने", ln=True, align='C')
    pdf.ln(10)
    
    # Content
    pdf.set_font("Arial", size=12)
    content = """
    वाहने ही मानवाची गती वाढवणारी यंत्रे आहेत जी एका ठिकाणाहून दुसरे ठिकाणी नेतात.
    
    कार: चार पैडी असलेले विद्युत, पेट्रोल किंवा डिझेलने चालणारे वाहन. 
    ती सामान्यतः ४ ते ८ लोकांसाठी असतात आणि सर्वसाधारण प्रवासासाठी वापरली जातात.
    
    मोटारसायकल: दोन पैडी असलेले वाहन जे वेगाने चालू शकते आणि गर्दीतही जाण्यास उपयुक्त.
    हर्ले डेव्हिडसन, होंडा, यामाहा ही प्रसिद्ध ब्रँड्स आहेत.
    
    बस: अनेक प्रवाशांसाठी असलेले वाहन. सार्वजनिक वाहतूकीसाठी वापरले जाते.
    तांत्रिकरित्या एक मोठी कार म्हणजे बस होय.
    
    ट्रक: माल वाहतूक करणारे मोठे वाहन. ते भारपूर्ण वस्तू एका ठिकाणाहून दुसरे ठिकाणी नेते.
    टाटा, एशोक लेलॅंड ही प्रसिद्ध ट्रक ब्रँड्स आहेत.
    """
    
    for line in content.split('\n'):
        if line.strip():
            pdf.cell(0, 10, txt=line.strip(), ln=True)
    
    pdf.output("vehicles.pdf")
    print("Created: vehicles.pdf")

if __name__ == "__main__":
    create_maratha_history_pdf()
    create_cricket_players_pdf()
    create_science_technology_pdf()
    create_animals_birds_pdf()
    create_vehicles_pdf()
    print("\nAll sample PDFs have been created successfully!")
    print("You can now upload these PDFs to train your Marathi chatbot.")