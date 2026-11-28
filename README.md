# HomeReplica3D

An interactive 3D home modeling and interior design system.

## Project Overview

HomeReplica3D aims to provide an interactive environment for creating, furnishing, visualizing, and analyzing 3D home layouts.

The project combines a React-based 3D interface with a Python geometry and spatial analysis engine.

## Technology Stack

### Frontend
- React
- TypeScript
- Vite
- Three.js
- React Three Fiber
- Zustand

### Backend
- Python
- FastAPI
- Trimesh
- Shapely
- Pydantic

### AI
- Google Gemini API
- Offline mock JSON fallback

## Project Structure

- `modules/` — Existing Python geometry, furniture, and analytics engine.
- `frontend/` — React application.
- `backend/` — FastAPI application (under development).
- `tests/` — Python tests.
- `data/` — Project data.
- `exports/` — Generated exports.

## Development Status

- [x] Python room geometry engine
- [x] Procedural furniture generation
- [x] Furniture placement
- [x] Collision detection
- [x] Initial React 3D room viewer
- [ ] FastAPI integration
- [ ] React-Python geometry communication
- [ ] Interactive furniture editor
- [ ] 2D floor plan editor
- [ ] Whole-home modeling
- [ ] AI-assisted design
- [ ] Multi-floor support

## Running the Existing Application

Activate the Python virtual environment and run:

```bash
streamlit run test_furnished_room.py
```

## Running the Frontend

```bash
cd frontend
npm install
npm run dev
```
