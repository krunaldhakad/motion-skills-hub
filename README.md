# Motion & Animation Skills Hub (`/home/antigravity/motion-skills-hub`)

All 79 verified GitHub repositories, their installed runtimes/dependencies, and 80 Antigravity skills (`79` repo skills + `motion-skills-hub`) live inside this single unified folder.

## Folder Structure

```text
/home/antigravity/motion-skills-hub/
├── repos.json            # Master list of all 79 tracked GitHub repositories
├── manifest.json         # Complete indexed catalog (79 repos + install status + 2,364 indexed SKILL.md files)
├── CATALOG.md            # Human & agent searchable catalog of every repo and sub-skill
├── .agents/
│   └── skills.json       # Registers ./skills/ for automatic Antigravity discovery
├── repos/                # Git clones (<owner>__<repo>) for all 79 repositories
├── skills/               # Detailed SKILL.md directories (79 repo skills + motion-skills-hub manager + preserved sub-skills)
├── venvs/                # Isolated Python virtual environments (core + per-repo venvs)
├── tools/                # Installed standalone binaries (e.g. Blender 5.3)
├── scripts/              # Hub management scripts (hub.py, clone_all.py, audit_repos.py, install_all.py, build_skills.py)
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
