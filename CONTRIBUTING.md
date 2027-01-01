# Contributing to Motion Skills Hub

Contributions that add high-signal, verified open-source skills or improve cross-agent compatibility are welcome!

## Adding a New Skill Repository

1. **Verify safety & authenticity first:**
   - The repository must contain genuine open-source code, documentation, or `SKILL.md` agent instructions.
   - **Never submit** closed-source binary droppers, license/crack wrappers, obfuscated click-bait pages, or bot-starred mirrors.
2. **Add the repository to the hub:**
   ```bash
   python3 scripts/hub.py add <owner/repo> --category <category> --note "<when an agent should use this skill>"
   ```
3. **Update credits & validate locally:**
   ```bash
   python3 scripts/validate_hub.py
   ```
4. **Open a Pull Request:**
   - Include only tracked hub files (`repos.json`, `manifest.json`, `CATALOG.md`, `README.md`, `NOTICE.md`, `skills/`).
   - Never commit `repos/`, `venvs/`, `tools/`, `node_modules/`, or any secrets/API keys.

## Reporting Issues or Suggesting Repositories

Use the **Suggest a Skill Repository** issue template on GitHub or open an issue describing the repository and use case.
