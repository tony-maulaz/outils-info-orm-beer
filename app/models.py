from sqlalchemy import ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    pass


class Brewery(Base):
    __tablename__ = "breweries"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(150), unique=True)

    # TODO: relationship beers


class Beer(Base):
    __tablename__ = "beers"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(200))
    country: Mapped[str] = mapped_column(String(100))
    brewery_id: Mapped[int | None] = mapped_column(ForeignKey("breweries.id"), nullable=True)

    # TODO: relationship brewery
    # TODO: relationship beer_tags


class Tag(Base):
    __tablename__ = "tags"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(50), unique=True)

    # TODO: relationship beer_tags


class BeerTag(Base):
    __tablename__ = "beer_tags"

    beer_id: Mapped[int] = mapped_column(ForeignKey("beers.id"), primary_key=True)
    tag_id: Mapped[int] = mapped_column(ForeignKey("tags.id"), primary_key=True)

    # TODO: relationship beer
    # TODO: relationship tag
