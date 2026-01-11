from flask import Flask, jsonify, request, make_response
from flask_migrate import Migrate
from models import db, Episode, Guest, Appearance

app = Flask(__name__)
# Configure the database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///lastshow.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialize migrations and database
migrate = Migrate(app, db)
db.init_app(app)

@app.route('/')
def home():
    """Welcome to the Late Show API."""
    return '<h1>Late Show API</h1>'

@app.route('/episodes', methods=['GET'])
def get_episodes():
    """
    Retrieves all episodes.
    excludes appearances to keep the response lightweight.
    """
    episodes = Episode.query.all()
    # Serialize rules help exclude nested relationships we don't need here
    episodes_dict = [episode.to_dict(rules=('-appearances',)) for episode in episodes]
    return make_response(jsonify(episodes_dict), 200)

@app.route('/episodes/<int:id>', methods=['GET'])
def get_episode_by_id(id):
    """
    Retrieves a single episode by its ID.
    Includes appearances.
    """
    episode = Episode.query.filter_by(id=id).first()
    if not episode:
        return make_response(jsonify({"error": "Episode not found"}), 404)
    return make_response(jsonify(episode.to_dict()), 200)

@app.route('/guests', methods=['GET'])
def get_guests():
    """
    Retrieves all guests.
    """
    guests = Guest.query.all()
    guests_dict = [guest.to_dict(rules=('-appearances',)) for guest in guests]
    return make_response(jsonify(guests_dict), 200)

@app.route('/appearances', methods=['POST'])
def create_appearance():
    """
    Creates a new appearance record.
    Requires 'rating', 'episode_id', and 'guest_id' in the request body.
    """
    data = request.get_json()
    try:
        new_appearance = Appearance(
            rating=data.get('rating'),
            episode_id=data.get('episode_id'),
            guest_id=data.get('guest_id')
        )
        db.session.add(new_appearance)
        db.session.commit()
        return make_response(jsonify(new_appearance.to_dict()), 201)
    except ValueError as e:
        # Validation error from the model
        return make_response(jsonify({"errors": ["validation errors"]}), 400)
    except Exception as e:
        # General error fallback
        return make_response(jsonify({"errors": ["validation errors"]}), 400)

if __name__ == '__main__':
    app.run(port=5555, debug=True)
