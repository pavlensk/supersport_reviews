from flask import Flask, jsonify
import pandas as pd
import os

app = Flask(__name__)

#  ќб€зательна€ ENV SHEET_URL Ч без неЄ ошибка!
SHEET_CSV_URL = os.environ.get('SHEET_URL')
if not SHEET_CSV_URL:
    raise ValueError("SHEET_URL environment variable is required! Set it in Bothost Settings.")

def get_reviews():
    try:
        df = pd.read_csv(SHEET_CSV_URL)
        reviews = df.to_dict('records')[:20]
        return reviews
    except Exception as e:
        print(f"Error reading sheet: {e}")
        return []

@app.route('/reviews')
def reviews():
    return jsonify(get_reviews())

@app.route('/ping')
def ping():
    return {'status': 'OK', 'sheet_url': SHEET_CSV_URL[:50] + '...'}

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)