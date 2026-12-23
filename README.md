# Expense Evidence Auditor

**Level:** Intermediate · Agentic AI portfolio

Review fictional claims against configurable policy and flag duplicates, missing receipts and limit breaches.

## Architecture

JSON case → bounded planner → allowlisted ready tools → observations and trace → audited result.

The offline baseline is deterministic tool orchestration, not an LLM. The optional local Ollama model selects from tools whose dependencies are satisfied. Invalid or unavailable selections fall back safely; tool implementations, dependency constraints and budgets remain authoritative. No external action is performed.

Inspect agent.py for tool contracts, domain rules, dependency graph and outputs. The demo input is a fictional, reproducible JSON fixture; edit the case to explore counterexamples.

## Run

Python 3.12 recommended. CLI has no third-party dependency.

    python agent.py
    python -m unittest -v

Output: output/result.json with tool trace and observations.

Optional interactive UI:

    python -m pip install -r requirements.txt
    streamlit run app.py

Optional LLM planner: install [Ollama](https://docs.ollama.com/quickstart), start its local server and pull a suitable model. Then use python agent.py --model YOUR_INSTALLED_MODEL. The model receives the case and permitted tools via localhost; do not use sensitive real inputs. Model choice is optional, never required for tests.

## Evaluation and scope

- Domain-specific expected output and edge conditions.
- Execution budget, invalid planner selection, alternate valid ordering, complete trace.
- GitHub Actions executes CLI and unit tests.
- Synthetic expenses, not a fraud determination or payment approval.
- Offline evaluation does not establish live LLM quality, production readiness, or real-world benchmark accuracy.
- AI-assisted educational implementation; understand and adapt the code before interviews.

The Streamlit UI shows explicit completion or incomplete status. Install requirements before running `python -m unittest discover -v`; it includes a Streamlit AppTest for valid and malformed input.
