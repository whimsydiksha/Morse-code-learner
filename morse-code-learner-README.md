# Morse Code Learner

A simple web page where you can translate your text into Morse code. Built with Python and Flask.

## Features

- A Morse code reference table for the letters A to Z
- A translator: type letters and get the Morse code for each one
- Spaces and characters that aren't letters are left as they are

## How to run it

1. Install Python 3 and open a terminal in the project folder.
2. Install Flask:
   ```
   pip install -r requirements.txt
   ```
3. Start the app:
   ```
   python appp.py
   ```
4. Open **http://127.0.0.1:5000** in your browser.
5. Type some letters (for example `HELLO`) and click **Translate**.

To stop the app, press `Ctrl + C` in the terminal.

## Example

Input: `SOS`
Output: `... --- ...`

## Files

- `appp.py`: the Flask app, including the page template
- `requirements.txt`: the Python packages needed to run it

## Ideas for later

- Translate Morse code back into text
- Support numbers and punctuation
- Play the sound of each letter
- A quiz mode for practising

## Author

Diksha Tayade ([@whimsydiksha](https://github.com/whimsydiksha))

Built with help from Claude, an AI assistant made by Anthropic.
