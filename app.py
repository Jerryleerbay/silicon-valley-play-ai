from flask import Flask, request, jsonify, render_template
import requests # Make sure to import requests

app = Flask(__name__)

# --- CONFIGURATION ---
# Paste the ngrok URL from your Colab notebook here
COLAB_WORKER_URL = "https://857f4f7189b5.ngrok-free.app"
# COLAB_AI_WORKER_URL = "https://857f4f7189b5.ngrok-free.app/chat_ai"
COLAB_AI_WORKER_URL = COLAB_WORKER_URL +"/chat_ai"
# -------------------

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    user_message = request.json.get('message', '')

    try:
        # Forward the user's message to the Colab worker
        print(f"Forwarding message to Colab worker at {COLAB_AI_WORKER_URL}")
        response = requests.post(COLAB_AI_WORKER_URL, json={'message': user_message}, timeout=20)
        response.raise_for_status() # Raise an exception for bad status codes

        # Get the AI reply from Colab and send it back to the user
        ai_data = response.json()
        return jsonify({'reply': ai_data.get('reply', 'Error getting reply from AI.')})

    except requests.exceptions.RequestException as e:
        print(f"Error connecting to Colab worker: {e}")
        return jsonify({'reply': 'Sorry, the connection to our AI expert is currently down.'})


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)