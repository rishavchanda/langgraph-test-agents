# LangGraph test agents

Two small LangGraph agents for testing Code Repo agents in GGX. They follow fixed rules and need no API key.

| Agent | File | Entrypoint |
|---|---|---|
| Denial triage | `agents/triage/graph.py` | `graph` |
| Appeal drafter | `agents/appeals/drafter.py` | `drafter_graph` |

Both are `StateGraph(MessagesState)` graphs: they take OpenAI-style `messages` and answer with one assistant message.

## Branches for testing

| Branch | What changes | Expected in GGX for the triage agent |
|---|---|---|
| `main` | Both agents | Found |
| `feature/better-triage` | Triage routes more denial reasons; other files change too | Found, new behaviour |
| `dev/remove-triage` | `agents/triage/` is deleted | Not found |
| `dev/rename-entrypoint` | `graph` is renamed `triage_graph` | Not found |

## Run locally

```sh
pip install -r requirements.txt
python -m pytest tests
```

Hill climbing: the triage agent also routes duplicate claims.
