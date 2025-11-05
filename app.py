from flask import Flask, render_template, request, jsonify
import google.generativeai as genai

app = Flask(__name__)

# configure your Gemini API key
genai.configure(api_key="AIzaSyCkocMnvL-GW4jZ8mmHRIV_8eEXyrIpAoQ")

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/ask', methods=['POST'])
def ask():
    user_input = request.json.get('prompt')
    try:
        model = genai.GenerativeModel("gemini-1.5-flash")
        response = model.generate_content(user_input)
        return jsonify({"response": response.text})
    except Exception as e:
        return jsonify({"error": str(e)})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)