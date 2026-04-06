from flask import Flask, jsonify, request

app = Flask(__name__)

# Simulated data
class Event:
    def __init__(self, id, title):
        self.id = id
        self.title = title

    def to_dict(self):
        return {"id": self.id, "title": self.title}

# In-memory "database"
events = [
    Event(1, "Tech Meetup"),
    Event(2, "Python Workshop")
]

# POST - Create a new event
@app.route("/events", methods=["POST"])
def create_event():
    data = request.get_json()

    # Validate input
    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    # Create new event
    new_id = len(events) + 1
    new_event = Event(new_id, data["title"])

    events.append(new_event)

    return jsonify(new_event.to_dict()), 201


# PATCH - Update event title
@app.route("/events/<int:event_id>", methods=["PATCH"])
def update_event(event_id):
    data = request.get_json()

    # Validate input
    if not data or "title" not in data:
        return jsonify({"error": "Title is required"}), 400

    # Find and update event
    for event in events:
        if event.id == event_id:
            event.title = data["title"]
            return jsonify(event.to_dict()), 200

    return jsonify({"error": "Event not found"}), 404


# DELETE - Remove event
@app.route("/events/<int:event_id>", methods=["DELETE"])
def delete_event(event_id):

    for event in events:
        if event.id == event_id:
            events.remove(event)
            return jsonify({"message": "Event deleted"}), 200

    return jsonify({"error": "Event not found"}), 404


# (IMPORTANT for tests) GET all events
@app.route("/events", methods=["GET"])
def get_events():
    return jsonify([event.to_dict() for event in events]), 200


if __name__ == "__main__":
    app.run(debug=True, port=5001)