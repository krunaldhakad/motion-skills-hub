# Motion & Animation Skills Hub (`/home/antigravity/motion-skills-hub`)

All 63 GitHub repositories, their installed runtimes/dependencies, and their detailed Antigravity skills live inside this single unified folder.

## Folder Structure

```text
/home/antigravity/motion-skills-hub/
├── repos.json            # Master list of all tracked GitHub repositories
├── manifest.json         # Complete indexed catalog (repos + install status + 2,188+ sub-skills)
├── CATALOG.md            # Human & agent searchable catalog of every repo and sub-skill
├── .agents/
│   └── skills.json       # Registers ./skills/ for automatic Antigravity discovery
├── repos/                # Git clones (<owner>__<repo>) for all repositories
├── skills/               # Detailed SKILL.md directories (1 per repo + motion-skills-hub manager + preserved sub-skills)
├── venvs/                # Isolated Python virtual environments (core + per-repo venvs)
├── tools/                # Installed standalone binaries (e.g. Blender 5.3)
├── scripts/
│   ├── hub.py            # CLI to list, search, sync, and add new GitHub repos into this folder
│   ├── clone_all.py      # Parallel cloner/updater for repos.json
│   └── audit_repos.py    # Repository and SKILL.md inventory scanner
└── logs/                 # Clone, audit, and install verification logs
```

## Adding a New GitHub Repo in the Future

Run one command from anywhere to clone, install dependencies, generate/extract its detailed `SKILL.md`, and register it inside this exact same folder:

```bash
python3 /home/antigravity/motion-skills-hub/scripts/hub.py add <owner/repo> --category <category> --note "<short description>"
```

## Searching & Listing

```bash
python3 /home/antigravity/motion-skills-hub/scripts/hub.py list
python3 /home/antigravity/motion-skills-hub/scripts/hub.py search remotion
python3 /home/antigravity/motion-skills-hub/scripts/hub.py sync-links
```
