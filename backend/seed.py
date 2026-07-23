"""Seed the catalog with sample titles. Run: python seed.py"""

from app.database import Base, SessionLocal, engine
from app.models import Title

TITLES = [
    ("Inception", "movie", "Sci-Fi", 2010, 8.8, "A thief who steals secrets through dream-sharing takes on an inverse task: planting an idea."),
    ("Interstellar", "movie", "Sci-Fi", 2014, 8.7, "Explorers travel through a wormhole in search of a new home for humanity."),
    ("The Dark Knight", "movie", "Action", 2008, 9.0, "Batman faces an agent of chaos who pushes Gotham to its limits."),
    ("Parasite", "movie", "Thriller", 2019, 8.5, "A poor family schemes its way into the household of a wealthy one."),
    ("The Grand Budapest Hotel", "movie", "Comedy", 2014, 8.1, "A legendary concierge and his lobby boy are swept into a caper over a priceless painting."),
    ("Whiplash", "movie", "Drama", 2014, 8.5, "A young drummer collides with a ruthless instructor at a cutthroat conservatory."),
    ("Spirited Away", "movie", "Animation", 2001, 8.6, "A girl must work in a bathhouse for spirits to free her parents."),
    ("Dune", "movie", "Sci-Fi", 2021, 8.0, "A gifted heir must travel to the most dangerous planet in the universe."),
    ("3 Idiots", "movie", "Comedy", 2009, 8.4, "Two friends search for a long-lost companion while recalling their college days."),
    ("Dangal", "movie", "Drama", 2016, 8.3, "A former wrestler trains his daughters to become world-class competitors."),
    ("Gully Boy", "movie", "Drama", 2019, 7.9, "A street rapper from Mumbai rises through the underground hip-hop scene."),
    ("Andhadhun", "movie", "Thriller", 2018, 8.2, "A piano player pretending to be blind is entangled in a murder."),
    ("The Social Network", "movie", "Drama", 2010, 7.8, "The founding of a social media empire and the lawsuits that followed."),
    ("Mad Max: Fury Road", "movie", "Action", 2015, 8.1, "In a wasteland, two rebels flee a warlord in a high-octane chase."),
    ("Arrival", "movie", "Sci-Fi", 2016, 7.9, "A linguist races to decode an alien language before tensions boil over."),
    ("Knives Out", "movie", "Mystery", 2019, 7.9, "A detective investigates the death of a patriarch in an eccentric family."),
    ("Coco", "movie", "Animation", 2017, 8.4, "A boy journeys to the Land of the Dead to uncover his family's history."),
    ("Oppenheimer", "movie", "Drama", 2023, 8.3, "The story of the physicist who led the effort to build the atomic bomb."),
    ("Everything Everywhere All at Once", "movie", "Sci-Fi", 2022, 7.8, "A laundromat owner is swept into a multiversal battle."),
    ("Breaking Bad", "show", "Drama", 2008, 9.5, "A chemistry teacher turns to making methamphetamine to secure his family's future."),
    ("Stranger Things", "show", "Sci-Fi", 2016, 8.6, "Kids in a small town confront a hidden world beneath their own."),
    ("The Office", "show", "Comedy", 2005, 9.0, "A mockumentary about the everyday lives of office employees."),
    ("Sacred Games", "show", "Thriller", 2018, 8.5, "A Mumbai cop receives a cryptic warning from a legendary crime lord."),
    ("The Family Man", "show", "Action", 2019, 8.7, "A middle-class man secretly works as an intelligence officer."),
    ("Panchayat", "show", "Comedy", 2020, 8.9, "An engineering graduate takes a job as a village panchayat secretary."),
    ("Kota Factory", "show", "Drama", 2019, 8.9, "Students navigate the pressure-cooker world of entrance-exam coaching."),
    ("Dark", "show", "Sci-Fi", 2017, 8.7, "A child's disappearance exposes secrets spanning generations in a German town."),
    ("Chernobyl", "show", "Drama", 2019, 9.3, "A dramatization of the 1986 nuclear disaster and its aftermath."),
    ("Succession", "show", "Drama", 2018, 8.9, "A media dynasty's siblings vie for control of the family empire."),
    ("Ted Lasso", "show", "Comedy", 2020, 8.8, "An American football coach takes over an English soccer club with relentless optimism."),
]


def run() -> None:
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Title).count() > 0:
            print("Catalog already seeded; skipping.")
            return
        db.add_all(
            Title(
                name=name,
                type=type_,
                genre=genre,
                release_year=year,
                rating=rating,
                description=desc,
            )
            for name, type_, genre, year, rating, desc in TITLES
        )
        db.commit()
        print(f"Seeded {len(TITLES)} titles.")
    finally:
        db.close()


if __name__ == "__main__":
    run()
