from flask import Flask, render_template, request
from src.inference.fracture_detector import FractureDetector
from src.chatbot.responder import ChatbotResponder

app = Flask(__name__)
detector = FractureDetector()
chatbot = ChatbotResponder()

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/upload', methods=['POST'])
def upload_file():
    if 'file' not in request.files:
        return "No file part"
    file = request.files['file']
    if file.filename == '':
        return "No selected file"
    
    # Process the uploaded file
    image_path = f"./data/sample_images/{file.filename}"
    file.save(image_path)
    
    # Detect fractures
    results = detector.detect_fracture(image_path)
    
    return render_template('results.html', results=results)

@app.route('/chat', methods=['POST'])
def chat():
    user_input = request.form['user_input']
    response = chatbot.get_response(user_input)
    return response

if __name__ == '__main__':
    app.run(debug=True)