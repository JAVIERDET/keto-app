# packages/py-lib

Lightweight Python helpers and value objects used by domain packages or the API.

**Guidelines**
- Keep it framework-agnostic (no FastAPI, SQLAlchemy sessions, or HTTP clients).
- Favor simple functions and dataclasses/pydantic models.
