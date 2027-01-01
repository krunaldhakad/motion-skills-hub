---
name: auto-subs
description: "Use when working with tmoroney/auto-subs (video-subtitles) \u2014 On-device subtitle generation connecting directly to DaVinci Resolve, Premiere, and After Effects. Includes 4 skills such as davinci-resolve-fusion, greploop, prepare-release, ui-sdk."
---

# tmoroney/auto-subs

## Overview

On-device subtitle generation connecting directly to DaVinci Resolve, Premiere, and After Effects.

- **GitHub:** `https://github.com/tmoroney/auto-subs`
- **Local Repository:** `/home/antigravity/motion-skills-hub/repos/tmoroney__auto-subs`
- **Skill Package:** `/home/antigravity/motion-skills-hub/skills/auto-subs`
- **Category:** `video-subtitles`
- **Install Status:** `installed`

### Installed Manifests & Tooling

- Node (`Adobe-Extension/package.json`): package `com.autosubs.adobe`, scripts: `dev, watch, build, zxp, zip, serve, symlink, delsymlink`
- Node (`AutoSubs-App/package.json`): package `autosubs`, scripts: `dev, build, build:web, build:adobe-extension, build:tauri-prep, preview, tauri, dev:frontend, dev:mac:arm64, dev:mac:x86_64, dev:win, dev:linux, build:win, build:linux, build:mac:arm64`
- Rust (`Cargo.toml`): crates fetched via `cargo fetch`

### Platform & Environment Notes

- DaVinci Resolve / Premiere MCP or subtitle bridge installed; live timeline commands connect to a running DaVinci Resolve instance.

## Detailed Skill Instructions (From Repository)

### Source: `.claude/skills/davinci-resolve-fusion/SKILL.md` (`davinci-resolve-fusion`)

Preserved copy: `subskills/.claude/skills/davinci-resolve-fusion/skill.ref.md`

> Scripting and automating DaVinci Resolve and building Fusion compositions, macros, and animations. Covers the Resolve scripting API (projects, timelines, media pool, rendering), the Fusion object model, building/editing .setting macros, exposing macro controls, and animating with BezierSpline keyframes, handles, easing, and StyledTextFollower. Use this skill for any DaVinci Resolve Lua/Python script, Fusion macro authoring, or Fusion keyframe/animation work.

# DaVinci Resolve & Fusion

This skill helps you write DaVinci Resolve automation scripts (Lua/Python) and build or edit
Fusion compositions, macros (`.setting` files), and animations. It bundles a reference set
and helper scripts so you can build new things, not just modify existing ones.

## Source of truth — read this first

When sources disagree, trust them in this order:

1. **`references/resolve-api.txt`** — the official Resolve scripting `README.txt`, kept as
   plain text (it is monospace column-aligned and unreadable rendered as Markdown). This is
   **authoritative for the DaVinci Resolve API**. It is a snapshot; if a Resolve install is
   present, the live file at
   `…/Blackmagic Design/DaVinci Resolve/Developer/Scripting/README.txt` is the very latest
   and supersedes the snapshot. Re-sync it after a Resolve update with
   `scripts/update-resolve-api.sh` (macOS/Linux) or `scripts/update-resolve-api.bat`
   (Windows).
2. **Tested, working code** — a real script that runs correctly beats any doc for usage
   details (exact parameter shapes, return values, ordering).
3. **`references/fusion-manual/`** — the Fusion 8 scripting manual. Use it for Fusion-specific
   concepts the Resolve API doc does not cover (object model, splines, tools, GUIs). It was
   converted from a PDF and is an **older snapshot that can be outdated or inaccurate**, so
   defer to (1) and (2) on anything they also describe.

Every manual file carries a banner repeating this, so the warning travels with the content
even when only one file is open.

## What's here

```
references/
  resolve-api.txt           # Resolve scripting API — SOURCE OF TRUTH (plain text; view monospace)
  animation.md              # Fusion animation: keyframes, handles, easing, connecting props
  macro-authoring.md        # Building .setting macros, exposing/hiding controls
  fusion-templates.md       # Transitions, generators, titles, effects as macros
  fusion-manual/
    00-index.md             # START HERE for the manual — map of every section & class
    01-introduction.md … 06-class-hierarchy.md
    classes/<ClassName>.md  # one file per Fusion class (46 of them)
scripts/
  run-script.sh / .bat          # run a script via fuscript (Studio only)
  update-resolve-api.sh / .bat  # re-sync resolve-api.txt from your Resolve install
  split-fusion-manual.py        # regenerate fusion-manual/ from a converted manual PDF
```

## How to use it

**Writing a Resolve automation script** (timelines, media pool, rendering, project
management): start from `references/resolve-api.txt`. For working examples, see "Example
scripts" below. See "Running a script" below for how to actually run it.

## Example scripts

DaVinci Resolve ships representative example scripts. They are not bundled into this skill (to
avoid redistributing Blackmagic's code); read them from your local install instead, in the
`Examples` subfolder of the Scripting folder:

- **macOS:** `/Library/Application Support/Blackmagic Design/DaVinci Resolve/Developer/Scripting/Examples`
- **Windows:** `%PROGRAMDATA%\Blackmagic Design\DaVinci Resolve\Support\Developer\Scripting\Examples`
- **Linux:** `/opt/resolve/Developer/Scripting/Examples` (or `/home/resolve/...`)

For **real, working** Resolve API usage (not just illustrative examples), the most reliable
reference is the AutoSubs Lua server, `autosubs_core.lua`, in the AutoSubs project. It shows
the API used in production for timelines, the media pool, rendering, and driving the Fusion
macro.

## Running a script

There are two ways to run a script, depending on the Resolve edition:

**Menu method (works on every edition, free and Studio).** Place the `.lua`/`.py` file in
Resolve's Fusion Scripts folder, then in Resolve go to **Workspace → Scripts** (top menu) and
pick it from the list. Put it under the `Utility` subfolder to have it listed on all pages.
The Scripts folder (from `references/resolve-api.txt`) is:

- **macOS:** `~/Library/Application Support/Blackmagic Design/DaVinci Resolve/Fusion/Scripts`
  (or `/Library/...` for all users)
- **Windows:** `%APPDATA%\Roaming\Blackmagic Design\DaVinci Resolve\Support\Fusion\Scripts`
  (or `%PROGRAMDATA%\...` for all users)
- **Linux:** `$HOME/.local/share/DaVinciResolve/Fusion/Scripts` (or `/opt/resolve/Fusion/Scripts`)

**External runner (DaVinci Resolve Studio only).** `scripts/run-script.sh <file.lua>`
(macOS/Linux) or `scripts/run-script.bat` (Windows) invoke Resolve's `fuscript` directly, so
you can run a script from anywhere without going through the menu. This is often more
convenient, especially for AI agents, but external/`fuscript` invocation of the scripting API
requires Resolve **Studio** — it does not work on the free edition. The menu method above works
on both, so it's the reliable fallback.

**Building or editing a Fusion macro** (`.setting`): read `references/macro-authoring.md`
for the two-layer control model (UserControls vs published InstanceInputs) and the common
gotchas. For tool/class details, open `references/fusion-manual/00-index.md` and jump to the
specific class file.

**Animating** (keyframes, easing, character/word effects): read `references/animation.md`.
The single biggest gotcha: `SetKeyFrames()` handle coordinates are **relative**, but
`.setting` files store them **absolute**.

**Making a reusable template** (transition/generator/title/effect for the Edit & Cut
pages): read `references/fusion-templates.md`.

## Navigating the Fusion manual efficiently

The manual is large, so it is split into one file per topic and per class. **Do not read it
whole.** Open `references/fusion-manual/00-index.md`, find the section or class you need from
its one-line summaries, then open only that file. To locate something by keyword, grep across
`references/fusion-manual/` rather than scrolling.

To regenerate the split (e.g. from a newer manual), convert Blackmagic's Fusion scripting PDF
to Markdown for free with Mistral Document AI
(<https://console.mistral.ai/build/document-ai/ocr-playground>), then run
`python3 scripts/split-fusion-manual.py <converted.md>`.

## Tips

- Lua and Python are both supported by Resolve/Fusion; the object model is the same across
  both — see `fusion-manual/02-scripting-languages.md`.
- Connect an input to a modifier with `tool.Input = modifier.Result`; disconnect with
  `tool.Input = nil` then `tool:SetInput(...)` for a static value.
- After changing a macro's published controls, reload the comp or drop a fresh node
  instance — the Inspector layout is cached per instance.
- For editing `.setting` files, the Fusion Setting Highlighter VS Code extension adds proper
  highlighting (incl. embedded Lua). See `references/macro-authoring.md` for the install
  command, or <https://github.com/tmoroney/fusion-setting-highlighter>.

### Source: `.claude/skills/greploop/SKILL.md` (`greploop`)

Preserved copy: `subskills/.claude/skills/greploop/skill.ref.md`

> Iteratively improves a PR (GitHub), MR (GitLab), or shelved changelist (Perforce) until Greptile gives it a 5/5 confidence score with zero unresolved comments. Triggers Greptile review, fixes all actionable comments, pushes/re-shelves, re-triggers review, and repeats. Use when the user wants to fully optimize a PR/MR/CL against Greptile's code review standards.

# Greploop

Iteratively fix a PR/MR/CL until Greptile gives a perfect review: 5/5 confidence, zero unresolved comments.

## Inputs

- **PR/MR/CL number** (optional): If not provided, detect the PR/MR for the current branch, or the default pending changelist for p4.

## Instructions

### 0. Detect platform

First check for Perforce, then fall back to git remote detection:

```bash
# Check for Perforce environment
if p4 info >/dev/null 2>&1; then
  VCS="perforce"
else
  REMOTE_URL=$(git remote get-url origin)
  if echo "$REMOTE_URL" | grep -qi "gitlab"; then
    VCS="gitlab"
  else
    VCS="github"
  fi
fi
```

For self-hosted GitLab instances whose hostname doesn't contain "gitlab", the user can override by passing `--vcs gitlab` as an input. For Perforce, pass `--vcs perforce`.

### 1. Identify the PR/MR/CL

**GitHub:**
```bash
gh pr view --json number,headRefName -q '{number: .number, branch: .headRefName}'
```

**GitLab:**
```bash
glab mr view --output json | jq '{iid: .iid, branch: .source_branch}'
```

Switch to the PR/MR branch if not already on it.

**Perforce:**
```bash
# List pending changelists for current user/client
p4 changes -s pending -u $P4USER -c $P4CLIENT

# Describe a specific CL
p4 describe -s <CL_NUMBER>
```

Ensure the correct workspace (`p4 client`) is set before proceeding.

Key field differences:
- GitHub: `number`, `headRefName`, `headRefOid`
- GitLab: `iid`, `source_branch`, `sha`
- Perforce: changelist number, `P4CLIENT`, shelved files

### 2. Loop

Repeat the following cycle. **Max 5 iterations** to avoid runaway loops.

#### A. Trigger Greptile review

Push/shelve the latest changes (if any):

**GitHub/GitLab:**
```bash
git push
```

**Perforce:**
```bash
# Re-shelve to update the shelved files for review
p4 shelve -f -c <CL_NUMBER>
```

Wait for checks to start after push/shelve:

```bash
sleep 5
```

**GitHub** — check if Greptile is already running before posting a new trigger comment:

```bash
GREPTILE_STATE=$(gh pr checks <PR_NUMBER> --json name,state | jq -r '.[] | select(.name | test("greptile"; "i")) | .state')
```

If Greptile is **not** already running (`PENDING` or `IN_PROGRESS`), request a fresh review:

```bash
if [ "$GREPTILE_STATE" != "PENDING" ] && [ "$GREPTILE_STATE" != "IN_PROGRESS" ]; then
  gh pr comment <PR_NUMBER> --body "@greptile review"
fi
```

Then poll for the Greptile check run to complete:

```bash
HEAD_SHA=$(gh pr view <PR_NUMBER> --json headRefOid -q .headRefOid)

while true; do
  GREPTILE_CHECK=$(gh api "repos/{owner}/{repo}/commits/$HEAD_SHA/check-runs" \
    --jq '.check_runs[] | select(.name | test("greptile"; "i"))' 2>/dev/null)
  
  if [ -z "$GREPTILE_CHECK" ]; then
    echo "Waiting for Greptile check to appear..."
    sleep 5
    continue
  fi
  
  STATUS=$(echo "$GREPTILE_CHECK" | jq -r '.status // "completed"')
  CONCLUSION=$(echo "$GREPTILE_CHECK" | jq -r '.conclusion // "pending"')
  
  if [ "$STATUS" = "completed" ]; then
    if [ "$CONCLUSION" = "success" ]; then
      echo "Greptile check passed!"
    else
      echo "Greptile check completed with: $CONCLUSION"
    fi
    break
  fi
  
  echo "Waiting for Greptile... (status: $STATUS)"
  sleep 10
done
```

**GitLab** — check if Greptile is already running before posting a trigger comment:

```bash
PIPELINES=$(glab api "projects/:fullpath/merge_requests/<MR_IID>/pipelines")
GREPTILE_RUNNING=$(echo "$PIPELINES" | jq '[.[] | select(.status == "running" or .status == "pending")] | length')
```

If no pipeline is running, post a trigger comment:

```bash
if [ "$GREPTILE_RUNNING" = "0" ]; then
  glab mr note <MR_IID> --message "@greptile review"
fi
```

**Perforce** — Perforce does not have native check runs. If Greptile is integrated via a webhook triggered on `p4 shelve`, wait for it to process. Check your Greptile installation's webhook endpoint or dashboard for the review status. Poll by re-fetching the Greptile review comment on the CL until a score appears.

Then poll for the Greptile pipeline job to complete (see [GitLab API reference](references/gitlab-api.md)):

```bash
HEAD_SHA=$(glab mr view <MR_IID> --output json | jq -r '.sha')

while true; do
  PIPELINES=$(glab api "projects/:fullpath/merge_requests/<MR_IID>/pipelines")
  # Find the most recent pipeline for this SHA
  PIPELINE_ID=$(echo "$PIPELINES" | jq -r --arg sha "$HEAD_SHA" \
    '[.[] | select(.sha == $sha)] | sort_by(.id) | last | .id // empty')

  if [ -z "$PIPELINE_ID" ]; then
    echo "Waiting for Greptile pipeline to appear..."
    sleep 5
    continue
  fi

  JOBS=$(glab api "projects/:fullpath/pipelines/$PIPELINE_ID/jobs")
  GREPTILE_JOB=$(echo "$JOBS" | jq '.[] | select(.name | test("greptile"; "i"))')

  if [ -z "$GREPTILE_JOB" ]; then
    echo "Waiting for Greptile job to appear..."
    sleep 5
    continue
  fi

  JOB_STATUS=$(echo "$GREPTILE_JOB" | jq -r '.status')

  if [ "$JOB_STATUS" = "success" ] || [ "$JOB_STATUS" = "failed" ] || [ "$JOB_STATUS" = "canceled" ]; then
    echo "Greptile job completed with: $JOB_STATUS"
    break
  fi

  echo "Waiting for Greptile... (status: $JOB_STATUS)"
  sleep 10
done
```

#### B. Fetch Greptile review results

Greptile may surface its score in several places — check **all** of the relevant sources:

**GitHub:**

**1. PR description (body):**
```bash
gh pr view <PR_NUMBER> --json body -q '.body'
```

**2. General PR comments (issue comments):**
```bash
gh api --paginate "repos/{owner}/{repo}/issues/<PR_NUMBER>/comments?per_page=100"
```

Filter for Greptile-authored comments and use the body from the most recently updated comment (`updated_at`), not the most recently created comment. Greptile may edit the same general PR comment on each review cycle; parse the current body, including the "Prompt to fix all with AI" section, before deciding there are no remaining issues.

**3. PR reviews:**
```bash
gh api repos/{owner}/{repo}/pulls/<PR_NUMBER>/reviews
```

Look for the most recent entry from `greptile-apps[bot]` or `greptile-apps-staging[bot]`.

**GitLab:**

**1. MR description (body):**
```bash
glab mr view <MR_IID> --output json | jq -r '.description'
```

**2. MR notes (comments):**
```bash
glab api "projects/:fullpath/merge_requests/<MR_IID>/notes"
```

Filter for notes from the Greptile bot user (check the `author.username` field — the exact username may vary per installation; verify on first run).

**Perforce:**

**1. CL description:**
```bash
p4 describe -s <CL_NUMBER>
```
Check the description field for a Greptile-appended score block.

**2. CL comments / review notes:**
If your installation uses a review tool such as Helix Swarm, fetch comments via its API.

Example (Swarm API):
GET /api/v11/comments?topic=reviews/<REVIEW_ID>

Response fields of interest typically include:
- user (author username)
- body (comment text)
- flags/state indicating whether the comment is resolved

Filter to comments authored by the Greptile bot:
- Prefer exact username match if known
- Otherwise, use a heuristic where the author name contains "greptile" (case-insensitive)

For all platforms, parse the text for:
- **Confidence score**: a pattern like `3/5` or `5/5` (or `Confidence: 3/5`).
- **Comment count**: Number of inline review comments noted in the summary.

Use whichever source has the **most recently updated** score. For GitHub, prefer `updated_at` from issue comments when comparing an edited Greptile summary against older review entries.

Also fetch all unresolved inline comments:

**GitHub:**
```bash
gh api repos/{owner}/{repo}/pulls/<PR_NUMBER>/comments
```

Also carry forward actionable items from the latest Greptile general PR comment, especially the "Prompt to fix all with AI" section, even if the inline comment endpoint returns zero unresolved comments.

**GitLab:**
```bash
glab api "projects/:fullpath/merge_requests/<MR_IID>/discussions"
```

Filter to `DiffNote` type discussions (`notes[0].type == "DiffNote"`) from Greptile that are on the latest commit and not yet resolved (`"resolved": false`).

**Perforce:**
If using Swarm:

# Fetch inline diff comments for the review associated with the CL
GET /api/v11/comments?topic=reviews/<REVIEW_ID>

Filter to comments from the Greptile bot user that have not been marked as resolved/addressed.

#### C. Check exit conditions

Stop the loop if **any** of these are true:

- Confidence score is **5/5** AND there are **zero unresolved comments**
- Max iterations reached (report current state)

#### D. Fix actionable comments

For each unresolved Greptile comment:

1. Read the file and understand the comment in context.
2. Determine if it's actionable (code change needed) or informational.
3. If actionable, make the fix.
4. If informational or a false positive, note it but still resolve the thread.

#### E. Resolve threads

**GitHub** — fetch unresolved review threads and resolve all that have been addressed (see [GraphQL reference](references/graphql-queries.md)):

```bash
gh api graphql -f query='
query($cursor: String) {
  repository(owner: "OWNER", name: "REPO") {
    pullRequest(number: PR_NUMBER) {
      reviewThreads(first: 100, after: $cursor) {
        pageInfo { hasNextPage endCursor }
        nodes {
          id
          isResolved
          comments(first: 1) {
            nodes { body path author { login } }
          }
        }
      }
    }
  }
}'
```

Resolve addressed threads:

```bash
gh api graphql -f query='
mutation {
  t1: resolveReviewThread(input: {threadId: "ID1"}) { thread { isResolved } }
  t2: resolveReviewThread(input: {threadId: "ID2"}) { thread { isResolved } }
}'
```

**GitLab** — fetch unresolved discussions and resolve each one (see [GitLab API reference](references/gitlab-api.md)):

```bash
glab api "projects/:fullpath/merge_requests/<MR_IID>/discussions?per_page=100"
```

Filter for `"resolved": false` discussions. Then resolve each by its `id`:

```bash
glab api --method PUT \
  "projects/:fullpath/merge_requests/<MR_IID>/discussions/<DISCUSSION_ID>" \
  --field resolved=true
```

Repeat for each unresolved discussion ID. (GitLab has no batch resolution — loop through each one.)

#### F. Commit and push / re-shelve

**GitHub/GitLab:**
```bash
git add -A
git commit -m "address greptile review feedback (greploop iteration N)"
git push
```

**Perforce:**
```bash
# Stage changes back into the CL and re-shelve for the next review round
p4 shelve -f -c <CL_NUMBER>
```

Wait for checks to start after push/shelve:

```bash
sleep 5
```

Then go back to step **A**.

### 3. Report

After exiting the loop, summarize:

| Field              | Value      |
| ------------------ | ---------- |
| Platform           | GitHub / GitLab / Perforce |
| Iterations         | N          |
| Final confidence   | X/5        |
| Comments resolved  | N          |
| Remaining comments | N (if any) |

If the loop exited due to max iterations, list any remaining unresolved comments and suggest next steps.

## Output format

```
Greploop complete.
  Platform:      GitHub
  Iterations:    2
  Confidence:    5/5
  Resolved:      7 comments
  Remaining:     0
```

If not fully resolved:

```
Greploop stopped after 5 iterations.
  Platform:      GitLab
  Confidence:    4/5
  Resolved:      12 comments
  Remaining:     2

Remaining issues:
  - src/auth.ts:45 — "Consider rate limiting this endpoint"
  - src/db.ts:112 — "Missing index on user_id column"
```

**Perforce example:**

```
Greploop complete.
  Platform:      Perforce
  Changelist:    12345
  Iterations:    3
  Confidence:    5/5
  Resolved:      9 comments
  Remaining:     0
```

### Source: `.claude/skills/prepare-release/SKILL.md` (`prepare-release`)

Preserved copy: `subskills/.claude/skills/prepare-release/skill.ref.md`

> Use this skill whenever the user wants to prepare/draft a new release of AutoSubs. Trigger on phrases like "prepare for release", "make a release", "release the app", "draft a release", or any mention of publishing a new version. This skill reads commits since the last tag, writes user-facing release notes, recommends a semantic version bump, asks the user to confirm, regenerates the Resolve caption template if the macro changed, updates all version files via the bump-version script, commits, tags, creates a draft GitHub release, and triggers the Mac/Linux packaging workflow.

# Prepare a new AutoSubs release

This skill turns release preparation into a single conversation. You (the agent) will gather the changelog, write user-friendly release notes, recommend a version bump, ask the user to confirm, regenerate the Resolve caption template if needed, bump the version everywhere, commit and tag, create a draft GitHub release, and trigger the Mac/Linux build workflow.

## Pre-requisites

Before running, verify that these are available and configured:
- `git` is available and the repo has a clean working tree.
- `gh` CLI is authenticated and can create releases for `tmoroney/auto-subs`.
- Node.js and npm are available in `AutoSubs-App/`.
- The user is on a branch where they want to release from (usually `main` or `enhance-model-manager`).

> **Git state:** If there are uncommitted changes, stop and ask the user if they
> want to commit, stash, or abort before continuing.

## Workflow

Run these steps in order. Do not skip the user confirmation step.

### 1. Discover the last release

```bash
cd /Users/moroneyt/Documents/AutoSubsV3
git fetch --tags
git describe --tags --abbrev=0
```

Record this tag as `LAST_TAG` (e.g. `v3.6.2`).

### 2. Collect changes since the last release

Run these commands to get commits for analysis:

```bash
git log ${LAST_TAG}..HEAD --oneline
git log ${LAST_TAG}..HEAD --pretty=format:"%h %s%n%b" --no-merges
```

Also read the shortlog to see who contributed:

```bash
git shortlog ${LAST_TAG}..HEAD --no-merges
```

Check whether the Fusion caption macro has changed since the last release:

```bash
git diff --name-only ${LAST_TAG}..HEAD -- Resolve-Integration/autosubs-macro.setting
```

If that command prints `Resolve-Integration/autosubs-macro.setting`, the caption macro has changed since the last release. Note this (e.g., `caption macro changed`) so Step 6 can enforce regeneration. If the command prints nothing, the macro is unchanged. (The Resolve update script is generated by `AutoSubs-App/scripts/setup-resolve-dev.js` with your checkout path baked in.)

### 3. Write user-facing release notes

Analyze the commits and rewrite them for **end users** of AutoSubs (video
editors, subtitlers, Resolve/Premiere users), not for developers. Focus on the
user-visible impact. Remove or collapse internal refactors, dependency bumps,
test-only changes, and code cleanups unless they fix a user-facing bug.

Use this exact structure:

```markdown
## What's New
- New feature or capability and why it helps the user.

## Improvements
- UX, performance, or quality-of-life improvements.

## Bug Fixes
- Fixes for crashes, incorrect behavior, or workflow blockers.
```

**Writing rules:**
- Start each bullet with a verb in the present tense (`Added`, `Improved`,
  `Fixed`, `Reduced`, `Updated`).
- Explain the benefit, not the implementation.
  - Bad: `refactor(settings): migrate SettingsContext to Zustand store`
  - Good: `Improved settings responsiveness and fixed a brief language flash on
    startup`
- Keep bullets concise (one sentence preferred).
- Group related changes under one bullet.
- If a change only affects developers or internal architecture, omit it.
- If there are no changes in a section, remove the section header.

### 4. Recommend a semantic version bump

Apply these rules to the commits and pick the highest matching level:

| Level | When to use | Examples |
|-------|-------------|----------|
| **major** | Breaking change that requires user action, drops OS support, changes project file formats, or removes a feature users depend on. | Dropping macOS 13 support, changing subtitle file format, removing an engine |
| **minor** | New user-facing feature, significant UX improvement, new integration, or large addition that users would notice in the app. | New transcription engine, new animation, redesigned settings, new editor integration |
| **patch** | Bug fixes, small tweaks, performance improvements, crash fixes, or minor polish. | Fix model download stall, fix UI overflow, fix Resolve bin import |

Compute the recommended version from `AutoSubs-App/package.json`:
- If current version is `3.6.2` and recommended is **patch** → `3.6.3`
- If current version is `3.6.2` and recommended is **minor** → `3.7.0`
- If current version is `3.6.2` and recommended is **major** → `4.0.0`

### 5. Ask the user for confirmation

Use the ask_user_question tool to present the recommendation and options.
Show the draft release notes first, then ask the version question.

**Question header:** `Release version`

**Question text:**

> Based on the changes since `${LAST_TAG}`, I recommend a **{recommended}**
> release to **v{recommendedVersion}**.
>
> Current version: {currentVersion}
>
> {brief reason for recommendation}

**Options:**
- `{recommendedVersion} ({recommended})` (the recommended option)
- `{otherPatchVersion} (patch)`
- `{otherMinorVersion} (minor)`
- `{otherMajorVersion} (major)`
- `Other` (free text for a custom version)

If the user selects `Other`, validate that it is a valid semver string
(`\d+\.\d+\.\d+`). If not, ask again.

### 6. Regenerate the Resolve caption template (if needed)

If the caption macro changed (from Step 2), you must handle this before bumping the version, committing, or tagging:

1. Tell the user: "The Resolve caption macro (`Resolve-Integration/autosubs-macro.setting`) has changed since `${LAST_TAG}`. Open a DaVinci Resolve project and run **AutoSubs - Update Caption Template** from the **Workspace -> Scripts** menu to regenerate `AutoSubs-App/src-tauri/resources/caption-bin.drb` (and any related `caption_template_version.lua` file). Do not proceed with the release until this is done."
2. Use the `ask_user_question` tool with header `Caption template` and question `Have you regenerated the Resolve caption template?` with options `Done` and `Abort release`. Wait for the user to select `Done`.
3. After the user confirms, run `git status` and verify that `AutoSubs-App/src-tauri/resources/caption-bin.drb` and/or `AutoSubs-App/src-tauri/resources/modules/caption_template_version.lua` are modified.
4. Stage and commit those generated changes before continuing:
   ```bash
   cd /Users/moroneyt/Documents/AutoSubsV3
   git add AutoSubs-App/src-tauri/resources/caption-bin.drb AutoSubs-App/src-tauri/resources/modules/caption_template_version.lua
   git commit -m "chore: regenerate Resolve caption template for v${NEW_VERSION}"
   ```
   If only one file changed, adjust the `git add` command accordingly. If the user selects `Abort release`, stop immediately.

If the caption macro did not change, skip this step.

### 7. Bump the version

Once the user confirms the version `NEW_VERSION` (without the leading `v`):

```bash
cd /Users/moroneyt/Documents/AutoSubsV3/AutoSubs-App
npm run bump-version {bump-type-or-version}
```

The `bump-version` script accepts:
- `patch`, `minor`, `major`
- an exact version like `3.7.0`
- no argument (syncs from `package.json` to other files)

This updates:
- `package.json`
- `package-lock.json`
- `src-tauri/Cargo.toml`
- `src-tauri/tauri.conf.json`
- `src-tauri/Cargo.lock`

Verify the files were updated by checking the version strings in those files.

### 8. Commit and tag

Commit all version changes together:

```bash
cd /Users/moroneyt/Documents/AutoSubsV3
git add -A
git commit -m "chore(release): bump version to v${NEW_VERSION}"
git tag "v${NEW_VERSION}"
git push origin HEAD
git push origin "v${NEW_VERSION}"
```

Use the current branch name in place of `HEAD` if needed.

### 9. Create a draft GitHub release

Create the release with the generated notes:

```bash
gh release create "v${NEW_VERSION}" \
  --draft \
  --prerelease \
  --title "AutoSubs v${NEW_VERSION}" \
  --notes-file release-notes.md
```

If you stored the release notes in a different file, adjust the path.

### 10. Trigger the Mac/Linux packaging workflow

```bash
gh workflow run package.yml \
  --repo tmoroney/auto-subs \
  -f tag="v${NEW_VERSION}"
```

### 11. Tell the user what is left

After the draft release is created and the workflow is running, tell the user:
- The draft release URL.
- That the Mac and Linux builds are running in GitHub Actions.
- That they still need to build Windows locally and upload the artifacts (or,
  if a Windows CI job exists, that it will run separately).

Provide the exact Windows commands they need:

```powershell
# On the Windows laptop:
git fetch --tags
git checkout v${NEW_VERSION}
cd AutoSubs-App
npm run dev
npm run build:win
npm run upload:win
```

`npm run dev` is run once first — it launches the app in dev mode so the
toolchain can compile and prepare anything the release build needs; the user
closes the app, then runs the release build. `upload:win`
wraps `scripts/upload-windows-artifacts.ps1`, which auto-detects the newest
draft release when no tag is passed, renames the NSIS installer and `.sig` to
`AutoSubs-windows-x86_64.exe` / `.sig`, uploads them to the draft release, and
triggers `generate-updater-json.yml`.

If `upload-windows-artifacts.ps1` does not exist, tell the user to upload
`AutoSubs_${NEW_VERSION}_x64-setup.exe` and its `.sig` file manually, renaming
them to `AutoSubs-windows-x86_64.exe` and `AutoSubs-windows-x86_64.exe.sig`.

## Common gotchas

- **No tags yet:** If `git describe --tags --abbrev=0` fails, there are no
  tags. Ask the user for the starting version or use the first commit as the
  baseline.
- **No commits since last tag:** If the log is empty, there is nothing to
  release. Stop and tell the user.
- **Working tree not clean:** Ask the user to commit or stash before bumping.
- **Version already exists:** If the tag `v${NEW_VERSION}` already exists, stop
  and ask the user whether to overwrite or pick a different version.
- **Release already exists:** If `gh release create` fails because the release
  exists, use `gh release edit` to update the notes instead.

## Example

**User:** "prepare for release"

**Agent flow:**
1. Run `git describe --tags --abbrev=0` → `v3.6.2`
2. Run `git log v3.6.2..HEAD --oneline` and analyze commits.
3. Draft release notes in the user-facing format.
4. Recommend `minor` → `3.7.0`.
5. Ask the user to confirm.
6. User selects `3.7.0 (minor)`.
7. If the caption macro changed, prompt the user to regenerate the Resolve caption template and commit the generated files.
8. Run `npm run bump-version minor` in `AutoSubs-App/`.
9. Commit, tag `v3.7.0`, and push.
10. Create draft GitHub release.
11. Trigger `package.yml` and report status to the user.

### Source: `.claude/skills/ui-sdk/SKILL.md` (`ui-sdk`)

Preserved copy: `subskills/.claude/skills/ui-sdk/skill.ref.md`

> Builds interfaces with ui-sdk in React, Vue, Svelte, Solid or web components. Covers choosing and composing its components, building a component or behavior it doesn't ship from @ui-sdk/core (like a stepper, splitter, transfer list or emoji picker), making the interface usable by agents through createAgent, agent tools and WebMCP, and testing keyboard, focus, ARIA, server rendering and right to left, including writing tests for an existing component. Use whenever a project has @ui-sdk/* installed or the user mentions ui-sdk.

# Build with ui-sdk

ui-sdk is a library of UI behaviors: keyboard navigation, focus, selection, dismissal, popups, drag and drop and the ARIA they need. Its components are built from those behaviors and render no styles of their own, in React, Vue, Svelte, Solid and web components. `@ui-sdk/core/web.css` gives them an optional default look. When a component is missing, you build it from the same behaviors in `@ui-sdk/core`, and it gets the same keyboard, focus, server rendering and right to left support.

## Read first

The docs for the installed version ship in each package, as Markdown:

- `node_modules/@ui-sdk/<framework>/docs/llms.txt` is the index. Read it first. `<framework>` is `react`, `vue`, `svelte`, `solid` or `web`.
- Then read only the pages your task needs, like `docs/components/select.md`. Don't read the whole `docs/` folder; it's large.
- An interface built from our components doesn't need `docs/core.md`. Only path 2 below does, and even then you search it by heading: it's over 300 KB. `docs/rendering.md` sits next to it in the same `docs/` folder.
- Don't read compiled JavaScript in `dist/*.js`, even to debug. The docs and the `.d.ts` types are the API; when they don't answer, write a small test that tries it.

The same docs are online at https://ui-sdk.dev/docs. Prefer the installed copy: it matches the version in the project.

A page with no build step, like an Artifact, installs nothing: it loads `https://ui-sdk.dev/web.js` and `web.css` with two tags. Read https://ui-sdk.dev/web.md instead of `llms.txt`. It's the web components docs in one file, for that page, and [references/web-components.md](references/web-components.md#without-a-bundler) has the rest.

Otherwise, if no `@ui-sdk` package is installed yet, install `@ui-sdk/core` and the framework's package with the project's package manager. In a Nuxt 4 or newer app using `@ui-sdk/vue`, also add `"@ui-sdk/vue"` to `modules` in `nuxt.config.ts`.

## Pick your path

1. **Build an interface from our components**, like a settings page, a form or a command palette: read [references/build-interface.md](references/build-interface.md).
2. **Build a component or behavior ui-sdk doesn't ship**, or extend one of ours: read [references/create-component.md](references/create-component.md).

Most interfaces only need path 1. When one part of it needs a component we don't have, follow path 2 for that part.

Every path ends the same way:

3. **Make it agent-ready**: [references/agent-ready.md](references/agent-ready.md).
4. **Test it**: [references/testing.md](references/testing.md).

## Rules for every path

- **Import from entries.** Each component has its own entry, like `@ui-sdk/react/select`. Import components from there, not from a package root. Never import `@ui-sdk/core/internal/*`.
- **One shape everywhere.** A root and its parts, nested as the component page's Composition shows. Change a part's element with `render`, never an `as` prop.
- **Default or controlled.** `defaultValue` to start, or `value` with `onValueChange(value, details)` to control it (each framework's idiom: `v-model` in Vue, `bind:value` in Svelte, properties and events in web components). `details` has `reason`, `source` and `cancel()`.
- **Name every control.** Use the component's label part (`FieldLabel`, `SelectLabel`, `DialogTitle`), or `aria-label` when there's no visible text. People using screen readers and agents both find controls by name.
- **Style from state.** Target `data-slot` and state attributes like `data-open` or `data-pressed`, and the CSS variables each component lists. Never inline styles for state, and never generated ids. When the app uses `web.css`, read [references/styles.md](references/styles.md) first: it draws icons and sets sizes you can't see in the markup.
- **Declare the ui-sdk layer.** Put `@layer ui-sdk;` at the top of the global stylesheet, above `@import "tailwindcss"` if there is one.
- **Check color.** Text needs 4.5:1 against what's behind it, and control edges, focus rings and state fills 3:1. jsdom can't see color, so check it in a real browser.
- **Key lists by value or id**, never by index.
- **Right to left needs no provider.** Components read the direction from the page.
- **Comments are rare.** Write one only when a reader would get the code wrong without it, like a browser quirk or a trade-off, in one or two lines. Never comment what the code does, what a value is, or which section starts here, and no JSDoc blocks on app code.
- **Don't hand-roll what we ship.** Before you write any `role=` attribute, look for the component in the table in [references/build-interface.md](references/build-interface.md). A `div` with `role="listbox"`, `"menu"`, `"dialog"`, `"tablist"`, `"separator"`, `"switch"`, `"slider"`, `"radiogroup"`, `"toolbar"` or `"tree"` next to an installed ui-sdk package is almost always a bug.

## When you're done

1. **Typecheck.** If the root `tsconfig.json` has `"files": []` and `references`, `npx tsc --noEmit` checks nothing: run `npx tsc -b` or `npx tsc --noEmit -p <app config>`. For Svelte, run `svelte-check`; for Vue, `vue-tsc`.
2. **Write and run tests** (see testing.md). Every task gets tests, and every interface gets at least the agent test from agent-ready.md. If a test finds a bug in code you were asked only to test, mark it `test.fails` (or `it.fails`) with a one-line reason, report the bug, and leave the suite green.
3. **Read every comment in your diff.** Delete it unless it names a browser quirk, an APG rule or a trade-off, and cut what's left to two lines. Turn JSDoc on app code into a plain comment or delete it. Never tell the reader to replace something.
4. **Report** each command you ran with its exit code, anything you couldn't check, and anything the docs or types got wrong or left out.

## When ui-sdk has a bug

Sometimes the problem isn't in the app: a component does something its docs page says it won't, an error comes from inside `@ui-sdk/*`, or a type and its page disagree. Work around it so the task still finishes, then offer to report it:

> This looks like a bug in ui-sdk: <one sentence>. Want me to report it? I'll show you the issue before I file it.

Offer once for each bug. Never file an issue, or comment on one, without a yes from the user. [references/report-a-bug.md](references/report-a-bug.md) has the steps: check it's ours, look for an existing issue, write it, show it, then file it.
