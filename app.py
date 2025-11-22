from flask import Flask, jsonify

app = Flask(__name__)

# Data to be returned by the API
FRIEND_DATA = {
    "name": "Alex",
    "goal_in_germany": "Master German and get a full-time software engineering role.",
    "tech_stack": ["Python", "JavaScript", "React", "Docker", "Kubernetes"]
}

@app.route('/', methods=['GET'])
def get_friend_data():
    """Returns the friend's information as a JSON object."""
    return jsonify(FRIEND_DATA)

if __name__ == '__main__':
    # Running on 0.0.0.0 makes it accessible outside of localhost within the container's network
    app.run(host='0.0.0.0', port=5000)