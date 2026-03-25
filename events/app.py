from flask import Flask, render_template, request, jsonify
import json

app = Flask(__name__)

# Load data from JSON file
def load_data():
    with open('attendees.json', 'r') as f:
        return json.load(f)

# Save data to JSON file
def save_data(data):
    with open('attendees.json', 'w') as f:
        json.dump(data, f, indent=4)

@app.route('/')
def index():
    return render_template('index.html', attendees=load_data())

@app.route('/checkin/<ticket_id>', methods=['POST'])
def checkin(ticket_id):
    data = load_data()
    for person in data:
        if person['id'] == ticket_id:
            if person['status'] == 'Checked In':
                return jsonify({"message": f"{person['name']} already checked in!"}), 400
            
            person['status'] = 'Checked In'
            save_data(data)
            return jsonify({"message": f"Welcome, {person['name']}!"}), 200
            
    return jsonify({"message": "Ticket not found!"}), 404

if __name__ == '__main__':
    app.run(debug=True)
