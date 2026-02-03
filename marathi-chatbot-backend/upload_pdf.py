import requests

def upload_pdf(pdf_path):
    url = "http://localhost:5000/upload_pdf"
    
    with open(pdf_path, 'rb') as f:
        files = {'file': (pdf_path, f, 'application/pdf')}
        response = requests.post(url, files=files)
        
    print(f"Status Code: {response.status_code}")
    print(f"Response: {response.text}")
    return response

if __name__ == "__main__":
    # Upload the maratha history PDF
    response = upload_pdf("maratha_history_eng.pdf")
    
    if response.status_code == 200:
        print("\nPDF uploaded successfully! The RAG system is now trained on this document.")
        print("You can now ask questions about the Maratha Empire in English and get answers in Marathi.")
    else:
        print(f"\nUpload failed with status code: {response.status_code}")
        print(f"Error: {response.text}")