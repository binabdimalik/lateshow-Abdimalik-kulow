from flask_sqlalchemy import SQLAlchemy
from sqlalchemy import MetaData
from sqlalchemy_serializer import SerializerMixin
from sqlalchemy.orm import validates
from sqlalchemy.ext.associationproxy import association_proxy

# Define naming convention for integrity constraints to avoid issues with migrations
metadata = MetaData(naming_convention={
    "ix": "ix_%(column_0_label)s",
    "uq": "uq_%(table_name)s_%(column_0_name)s",
    "ck": "ck_%(table_name)s_%(constraint_name)s",
    "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
    "pk": "pk_%(table_name)s"
})

db = SQLAlchemy(metadata=metadata)

class Episode(db.Model, SerializerMixin):
    """
    Represents an episode of the Late Show.
    """
    __tablename__ = 'episodes'

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.String)
    number = db.Column(db.Integer)

    # Relationships
    appearances = db.relationship('Appearance', back_populates='episode', cascade='all, delete-orphan')
    guests = association_proxy('appearances', 'guest', creator=lambda guest_obj: Appearance(guest=guest_obj))

    # Serialization rules to prevent recursion
    serialize_rules = ('-appearances.episode', '-guests.episodes', '-guests.appearances')

    def __repr__(self):
        return f'<Episode {self.number} - {self.date}>'

class Guest(db.Model, SerializerMixin):
    """
    Represents a guest who appears on the show.
    """
    __tablename__ = 'guests'

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String)
    occupation = db.Column(db.String)

    # Relationships
    appearances = db.relationship('Appearance', back_populates='guest', cascade='all, delete-orphan')
    episodes = association_proxy('appearances', 'episode', creator=lambda episode_obj: Appearance(episode=episode_obj))

    serialize_rules = ('-appearances.guest', '-episodes.guests', '-episodes.appearances')

    def __repr__(self):
        return f'<Guest {self.name}>'

class Appearance(db.Model, SerializerMixin):
    """
    Association table between Episode and Guest, including a rating.
    """
    __tablename__ = 'appearances'

    id = db.Column(db.Integer, primary_key=True)
    rating = db.Column(db.Integer)
    episode_id = db.Column(db.Integer, db.ForeignKey('episodes.id'), nullable=False)
    guest_id = db.Column(db.Integer, db.ForeignKey('guests.id'), nullable=False)

    # Relationships
    episode = db.relationship('Episode', back_populates='appearances')
    guest = db.relationship('Guest', back_populates='appearances')

    serialize_rules = ('-episode.appearances', '-guest.appearances')

    @validates('rating')
    def validate_rating(self, key, rating):
        """
        Validates that the rating is between 1 and 5 inclusive.
        """
        if not (1 <= rating <= 5):
            raise ValueError("Rating must be between 1 and 5")
        return rating

    def __repr__(self):
        return f'<Appearance Episode:{self.episode_id} Guest:{self.guest_id} Rating:{self.rating}>'
