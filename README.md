# LangGraph test agents

Two small LangGraph agents for testing Code Repo agents in GGX. The triage agent asks Gemini (`gemini-3.8-flash`, with the
system prompt in `agents/triage/prompts.py`) for the reason of the denial and needs `GOOGLE_API_KEY`; in GGX the Google
integration of Org Settings provides it. The appeal drafter follows fixed rules and needs no key.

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

# GitHub side of the divergence test
