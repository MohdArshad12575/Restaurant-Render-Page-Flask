from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

# Load the data into memory
def load_data():
    restaurants = []
    file_path = 'ncr_enriched_final.jsonl'
    if os.path.exists(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            for line in f:
                try:
                    restaurants.append(json.loads(line))
                except:
                    continue
        print(f"✅ Data Loaded: {len(restaurants)} restaurants")
    return restaurants

all_data = load_data()

@app.route('/')
def index():
    query = request.args.get('name', '')
    selected_res = None
    raw_json = None

    if query:
        # Search for exact or partial match
        match = next((r for r in all_data if query.lower() in r['restaurant_name'].lower()), None)
        if match:
            selected_res = match
            raw_json = json.dumps(match, indent=4 , ensure_ascii=False) # Format JSON with 4 spaces

    return render_template('index.html', restaurant=selected_res, raw_json=raw_json, query=query)

@app.route('/suggestions')
def suggestions():
    q = request.args.get('q', '').lower()
    if len(q) < 2:
        return jsonify([])
    # Get top 10 unique names for suggestions
    matches = list(set([r['restaurant_name'] for r in all_data if q in r['restaurant_name'].lower()]))[:10]
    return jsonify(matches)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)