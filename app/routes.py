from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db import get_session

router = APIRouter(tags=["beers"])


# TODO: Implement the following routes:
#
# GET /beers
#   - Returns a list of all beers (name only)
#   - Supports optional query parameters:
#       - country: filter by country
#       - with_brewery (bool): if True, return only beers with a brewery; if False, return only beers without a brewery
#
# GET /beers/{beer_id}
#   - Returns the details of a specific beer
#   - Response format:
#     {
#       "id": 1,
#       "name": "Leffe Blonde",
#       "country": "Belgium",
#       "brewery": "Leffe",       <- brewery name or null if no brewery
#       "tags": ["blonde", "forte"]
#     }
#
# GET /tags
#   - Returns a list of all available tags
#
# DELETE /beers/{beer_id}
#   - Deletes a specific beer from the database
#   - Returns 404 if the beer does not exist
#
# POST /beers
#   - Creates a new beer
#   - Body: name (required), country (required), brewery_id (optional), tag_ids (optional list)
#   - Returns 404 if brewery_id or any tag_id does not exist
#
# PUT /beers/{beer_id}
#   - Updates the name of a specific beer
#   - Returns 404 if the beer does not exist
