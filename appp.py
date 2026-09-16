from flask import Flask, render_template_string, request

app = Flask(__name__)

# Alphabet to Morse dictionary
morse_code_dict = {
    "A": ".-", "B": "-...", "C": "-.-.", "D": "-..", "E": ".",
    "F": "..-.", "G": "--.", "H": "....", "I": "..", "J": ".---",
    "K": "-.-", "L": ".-..", "M": "--", "N": "-.", "O": "---",
    "P": ".--.", "Q": "--.-", "R": ".-.", "S": "...", "T": "-",
    "U": "..-", "V": "...-", "W": ".--", "X": "-..-", "Y": "-.--", "Z": "--.."
}

@app.route('/', methods=['GET', 'POST'])
def index():
    result = ""
    if request.method == 'POST':
        # Get user input, convert to uppercase
        text = request.form.get('text', '').upper()
        # Translate each character, leave spaces or unknown chars as they are
        translated = [morse_code_dict.get(char, char) for char in text]
        result = " ".join(translated)
        
    return render_template_string(HTML_TEMPLATE, morse_dict=morse_code_dict, result=result)

HTML_TEMPLATE = """
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <title>Simple Morse Translator</title>
    <style>
        body { font-family: Arial, sans-serif; padding: 20px; max-width: 600px; margin: auto; background: #f9f9f9; }
        h2 { color: #333; }
        .table-container { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 20px; }
        .box { background: white; border: 1px solid #ddd; padding: 8px 12px; border-radius: 4px; font-size: 0.9rem; }
        form { background: white; padding: 20px; border-radius: 8px; box-shadow: 0 2px 5px rgba(0,0,0,0.1); }
        input, button { width: 100%; padding: 10px; margin-top: 10px; font-size: 1rem; box-sizing: border-box; }
        button { background: #3498db; color: white; border: none; border-radius: 4px; cursor: pointer; }
        button:hover { background: #2980b9; }
        .result { margin-top: 20px; background: #e8f8f5; padding: 15px; border-radius: 8px; font-weight: bold; text-align: center; color: #27ae60; font-size: 1.2rem; }
    </style>
</head>
<body>

    <h2>Morse Code Reference Table</h2>
    <div class="table-container">
        {% for char, code in morse_dict.items() %}
            <div class="box"><strong>{{ char }}</strong>: {{ code }}</div>
        {% endfor %}
    </div>

    <h2>Alphabet to Morse Translator</h2>
    <form method="POST">
        <input type="text" name="text" placeholder="Type letters here (e.g., HELLO)" required>
        <button type="submit">Translate</button>
    </form>

    {% if result %}
        <div class="result">Output: {{ result }}</div>
    {% endif %}

</body>
</html>
"""

if __name__ == '__main__':
    app.run(debug=True)