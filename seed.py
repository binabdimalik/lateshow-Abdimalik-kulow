from app import app
from models import db, Episode, Guest, Appearance

with app.app_context():
    print("Deleting existing data...")
    Appearance.query.delete()
    Episode.query.delete()
    Guest.query.delete()

    print("Creating episodes...")
    ep1 = Episode(date="1/11/99", number=1)
    ep2 = Episode(date="1/12/99", number=2)
    db.session.add_all([ep1, ep2])

    print("Creating guests...")
    g1 = Guest(name="Michael J. Fox", occupation="actor")
    g2 = Guest(name="Sandra Bernhard", occupation="Comedian")
    g3 = Guest(name="Tracey Ullman", occupation="television actress")
    db.session.add_all([g1, g2, g3])

    print("Creating appearances...")
    app1 = Appearance(rating=4, episode=ep1, guest=g1)
    app2 = Appearance(rating=5, episode=ep2, guest=g3)
    db.session.add_all([app1, app2])

    db.session.commit()
    print("Seeding complete!")
