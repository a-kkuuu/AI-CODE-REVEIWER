import os
from flask import Flask, render_template, request, jsonify
from google import genai
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

app = Flask(__name__)

# Initialize Gemini client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# System instruction for code review
SYSTEM_INSTRUCTION = """You are a Senior Code Reviewer. Analyze the provided code and output a concise, professional review in Markdown format with these sections:

## Bugs & Errors
List critical issues only. Be specific and brief.

## Optimization
Suggest 2-3 key improvements for performance or code quality.

## Security
Highlight vulnerabilities if any. Skip if none found.

## Refactored Code
Provide the improved version with fixes applied.

Keep responses concise and actionable. Use professional technical language."""


@app.route('/')
def index():
    """Render the main page."""
    return render_template('index.html')


@app.route('/review', methods=['POST'])
def review_code():
    """
    Endpoint to review code using Gemini API.
    Expects JSON: { "code": "..." }
    Returns JSON: { "markdown": "..." }
    """
    try:
        data = request.get_json()
        code = data.get('code', '')
        
        if not code.strip():
            return jsonify({'error': 'No code provided'}), 400
        
        # Create the prompt
        prompt = f"{SYSTEM_INSTRUCTION}\n\nCode to review:\n```\n{code}\n```"
        
        # Call Gemini API
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt
        )
        
        # Extract the markdown response
        markdown_response = response.text
        
        return jsonify({'markdown': markdown_response})
    
    except Exception as e:
        return jsonify({'error': str(e)}), 500


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
