from flask import Flask, request, jsonify, send_from_directory
import os
from astra_assistant import AstraAssistant

app = Flask(__name__, static_folder='static')

# Initialize Astra Assistant
base_path = os.path.dirname(os.path.abspath(__file__))
m_path = os.path.join(base_path, "astra_model_advanced.pkl")
e_path = os.path.join(base_path, "label_encoder.pkl")
k_path = os.path.join(base_path, "astra_kb.joblib")

print("Backend: Loading Astra Engine...")
assistant = AstraAssistant(m_path, e_path, k_path)
print("Backend: Astra Engine Ready.")

@app.route('/')
def index():
    return send_from_directory(app.static_folder, 'index.html')

@app.route('/diagnose', methods=['POST'])
def diagnose():
    data = request.json
    user_input = data.get('query', '')
    if not user_input:
        return jsonify({"error": "No query provided"}), 400
    
    response = assistant.get_response(user_input)
    return jsonify({"response": response})

if __name__ == '__main__':
    # Ensure static directory exists
    if not os.path.exists('static'):
        os.makedirs('static')
    app.run(host='0.0.0.0', port=5000, debug=True)
