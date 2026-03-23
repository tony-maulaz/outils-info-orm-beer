import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.logger import logger

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql+psycopg://postgres:postgres@db:5432/beer_db",
)

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)


def get_session():
    session = SessionLocal()
    try:
        yield session
    finally:
        session.close()


def init_db() -> None:
    from app.models import Base, Beer, BeerTag, Brewery, Tag

    # Drop all tables and recreate them (clean slate)
    logger.info("Dropping database...")
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)

    logger.info("Inserting fake data...")
    with SessionLocal() as session:
        breweries = [
            Brewery(name="Brasserie du Mont Blanc"),    # 0
            Brewery(name="Leffe"),                       # 1
            Brewery(name="Chimay"),                      # 2
            Brewery(name="Rochefort"),                   # 3
            Brewery(name="Duvel Moortgat"),              # 4
            Brewery(name="Guinness"),                    # 5
            Brewery(name="Sierra Nevada"),               # 6
            Brewery(name="Paulaner"),                    # 7
        ]
        session.add_all(breweries)
        session.flush()

        beers = [
            Beer(name="Mont Blanc Blonde", country="France", brewery_id=breweries[0].id),      # 0
            Beer(name="Mont Blanc Ambrée", country="France", brewery_id=breweries[0].id),      # 1
            Beer(name="Leffe Blonde", country="Belgium", brewery_id=breweries[1].id),          # 2
            Beer(name="Leffe Brune", country="Belgium", brewery_id=breweries[1].id),           # 3
            Beer(name="Chimay Blue", country="Belgium", brewery_id=breweries[2].id),           # 4
            Beer(name="Chimay Red", country="Belgium", brewery_id=breweries[2].id),            # 5
            Beer(name="Rochefort 10", country="Belgium", brewery_id=breweries[3].id),          # 6
            Beer(name="Duvel", country="Belgium", brewery_id=breweries[4].id),                 # 7
            Beer(name="Guinness Stout", country="Ireland", brewery_id=breweries[5].id),        # 8
            Beer(name="Sierra Nevada Pale Ale", country="USA", brewery_id=breweries[6].id),    # 9
            Beer(name="Paulaner Hefeweizen", country="Germany", brewery_id=breweries[7].id),   # 10
            # Beers without brewery
            Beer(name="Bière Artisanale IPA", country="France"),                               # 11
            Beer(name="Bière Sauvage", country="Belgium"),                                     # 12
            Beer(name="Craft Lager", country="Switzerland"),                                   # 13
        ]
        session.add_all(beers)
        session.flush()

        tags = [
            Tag(name="blonde"),         # 0
            Tag(name="brune"),          # 1
            Tag(name="ambrée"),         # 2
            Tag(name="blanche"),        # 3
            Tag(name="trappiste"),      # 4
            Tag(name="stout"),          # 5
            Tag(name="ipa"),            # 6
            Tag(name="pale-ale"),       # 7
            Tag(name="légère"),         # 8
            Tag(name="forte"),          # 9
            Tag(name="fruitée"),        # 10
            Tag(name="amère"),          # 11
        ]
        session.add_all(tags)
        session.flush()

        beer_tags = [
            BeerTag(beer_id=beers[0].id,  tag_id=tags[0].id),   # Mont Blanc Blonde -> blonde
            BeerTag(beer_id=beers[0].id,  tag_id=tags[8].id),   # Mont Blanc Blonde -> légère
            BeerTag(beer_id=beers[1].id,  tag_id=tags[2].id),   # Mont Blanc Ambrée -> ambrée
            BeerTag(beer_id=beers[1].id,  tag_id=tags[10].id),  # Mont Blanc Ambrée -> fruitée
            BeerTag(beer_id=beers[2].id,  tag_id=tags[0].id),   # Leffe Blonde -> blonde
            BeerTag(beer_id=beers[2].id,  tag_id=tags[9].id),   # Leffe Blonde -> forte
            BeerTag(beer_id=beers[3].id,  tag_id=tags[1].id),   # Leffe Brune -> brune
            BeerTag(beer_id=beers[3].id,  tag_id=tags[9].id),   # Leffe Brune -> forte
            BeerTag(beer_id=beers[4].id,  tag_id=tags[4].id),   # Chimay Blue -> trappiste
            BeerTag(beer_id=beers[4].id,  tag_id=tags[9].id),   # Chimay Blue -> forte
            BeerTag(beer_id=beers[5].id,  tag_id=tags[4].id),   # Chimay Red -> trappiste
            BeerTag(beer_id=beers[5].id,  tag_id=tags[2].id),   # Chimay Red -> ambrée
            BeerTag(beer_id=beers[6].id,  tag_id=tags[4].id),   # Rochefort 10 -> trappiste
            BeerTag(beer_id=beers[6].id,  tag_id=tags[9].id),   # Rochefort 10 -> forte
            BeerTag(beer_id=beers[7].id,  tag_id=tags[0].id),   # Duvel -> blonde
            BeerTag(beer_id=beers[7].id,  tag_id=tags[9].id),   # Duvel -> forte
            BeerTag(beer_id=beers[8].id,  tag_id=tags[5].id),   # Guinness -> stout
            BeerTag(beer_id=beers[8].id,  tag_id=tags[1].id),   # Guinness -> brune
            BeerTag(beer_id=beers[9].id,  tag_id=tags[7].id),   # Sierra Nevada -> pale-ale
            BeerTag(beer_id=beers[9].id,  tag_id=tags[11].id),  # Sierra Nevada -> amère
            BeerTag(beer_id=beers[10].id, tag_id=tags[3].id),   # Paulaner -> blanche
            BeerTag(beer_id=beers[10].id, tag_id=tags[10].id),  # Paulaner -> fruitée
            BeerTag(beer_id=beers[11].id, tag_id=tags[6].id),   # IPA artisanale -> ipa
            BeerTag(beer_id=beers[11].id, tag_id=tags[11].id),  # IPA artisanale -> amère
            BeerTag(beer_id=beers[12].id, tag_id=tags[0].id),   # Bière Sauvage -> blonde
        ]
        session.add_all(beer_tags)
        session.commit()

    logger.info("Database initialized.")
