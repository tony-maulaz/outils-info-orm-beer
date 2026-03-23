from pydantic import BaseModel, Field

# TODO: Define your Pydantic schemas here
#
# Suggested schemas to implement:
#
# BeerSummary       - used for GET /beers  (id + name only)
# BeerDetail        - used for GET /beers/{id} (id, name, country, brewery name, list of tag names)
# BeerCreate        - used for POST /beers (name, country, optional brewery_id, optional list of tag ids)
# BeerUpdateName    - used for PUT /beers/{id} (name only)
# TagOut            - used for GET /tags (id + name)
