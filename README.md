# The Internet Time Machine

An interactive digital museum for exploring how the internet, technology, and daily life changed from 1990 to 2020, plus clearly labeled speculative scenarios for 2030 and 2050.

The frontend is the main product. The compact AI assistant is a contextual guide that explains what is already in the archive.

## Project structure

- `frontend/`: framework-free responsive website with era transformations, category exploration, and the compact assistant UI.
- `backend/`: FastAPI service with in-memory conversation storage and a real Hugging Face Transformer model.
- `agent-skill/`: a separate, research-backed AI-agent skill with historical references, Pakistan-focused research, comparison templates, and helper scripts.

## Agent skill

The agent skill is developed independently from the website so the original web experience remains intact. Start with [the skill instructions](agent-skill/SKILL.md) and [the skill README](agent-skill/README.md).

The research corpus distinguishes the Internet from the Web, separates technical milestones from mass adoption, records sources, and labels 2030/2050 content as speculative scenarios. It includes an initial global milestones reference and a Pakistan digital-history reference. These documents are a growing research base, not an exhaustive encyclopedia or a guarantee of perfect accuracy.

Run the helper and its tests from the repository root:

```bash
python agent-skill/scripts/compare_eras.py 1990 2020 --topic Internet --region Pakistan
python -m unittest discover -s agent-skill/tests -v
```

## Run the app

### 1. Start the backend

Python 3.10+ is recommended.

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn main:app --reload --port 8000
```

The first assistant request downloads `google/flan-t5-small` from Hugging Face. Set `TIME_MACHINE_MODEL` to another compatible text-to-text model if needed.

### 2. Serve the frontend

From the project root, use any static server. For example, with Python:

```powershell
python -m http.server 5500 --directory frontend
```

Open <http://127.0.0.1:5500>.

The frontend defaults to `http://127.0.0.1:8000`. To point it elsewhere, define `window.TIME_MACHINE_API` before loading `app.js`.

## API

- `GET /api/health` checks service availability.
- `POST /api/conversations` starts a temporary conversation.
- `GET /api/conversations/{conversation_id}` returns current messages.
- `POST /api/conversations/{conversation_id}/reset` clears messages but keeps the conversation id.
- `DELETE /api/conversations/{conversation_id}` removes the conversation.
- `POST /api/chat` accepts `conversation_id`, `message`, `selected_year`, and `selected_category`, then generates a Transformer response.

Conversation data is held in a Python dictionary and disappears when the backend restarts. No permanent database is used.

## Testing

Agent skill helper tests:

```bash
python -m unittest discover -s agent-skill/tests -v
```

Backend smoke checks:

```powershell
cd backend
python -m compileall .
python -c "from main import app; print(app.title)"
```

With the backend running, check `http://127.0.0.1:8000/docs` for the interactive OpenAPI documentation. Then exercise each timeline year, category cards, the assistant, history, New, and Reset controls in a browser at desktop and mobile widths.

The assistant intentionally returns a clear 503 error if the Transformer model cannot load; the frontend displays an offline guide message rather than faking an AI response.
