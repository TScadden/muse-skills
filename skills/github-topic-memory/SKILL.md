---
name: github-topic-memory
description: Keep long-term memory in a private GitHub repo, one Markdown file per topic, with a slim local MEMORY.md that holds only the repo link, the file index, the retrieval and update rules, and a small always-loaded core of safety-critical rules. Use when setting up this memory system, when MEMORY.md has grown large enough to waste context or get truncated, or when working under the system day to day (picking the right topic file to read, and committing memory updates the same turn they happen).
---

# GitHub Topic Memory

Move topical long-term memory out of the always-loaded `~/MEMORY.md` and into a private GitHub repo, one file per topic. The local file shrinks to an index plus a small safety core, so each conversation loads a few hundred tokens of memory scaffolding instead of the whole memory, and pulls in only the topic file a question actually touches.

Reference setup (this machine): repo `<GITHUB_USERNAME>/<MEMORY_REPO>` (PRIVATE), local clone `~/workspace/<MEMORY_REPO>/`.

## Why

- `~/MEMORY.md` is injected into every conversation. A large one costs thousands of tokens per turn and can be silently truncated in the middle, dropping exactly the facts that matter.
- One topic per file means a question about health never loads the project notes, and an update touches one small file instead of a monolith.
- Git gives the memory version history and an off-machine backup for free.

## What the finished system looks like

- **The repo** (private, always): one Markdown file per topic with a plain, obvious name (`health.md`, `family.md`, `project-name.md`), a `README.md` carrying the same file index as the local file, and an `archive/` folder holding the pre-split originals unchanged.
- **The local clone** on the Muse machine, pulled before topic work and pushed after every update.
- **The slim local `~/MEMORY.md`**: the repo link, the retrieval and update rules below, the file index (one line per topic file with a short description), and a compact always-loaded core of safety-critical standing rules that must hold even if GitHub is unreachable.

## Setup

1. **Create the repo PRIVATE and verify it.** Create the GitHub repo as private, then read its visibility back and confirm PRIVATE before pushing a single byte of memory into it. Memory is personal; a public memory repo is a leak, not a backup.
2. **Clone it locally** to a stable workspace path.
3. **Inventory the current `~/MEMORY.md`.** Group its entries by topic. Every entry lands in exactly one topic file; nothing is dropped. If an entry fits two topics, put it in the closer one and let the index descriptions overlap slightly.
4. **Write the topic files.** Plain names a person would guess from the question (`health-and-fitness.md`, not `hf2.md`). Start each file with a one-line header saying what it covers.
5. **Archive the originals.** Copy the complete pre-split `MEMORY.md` into the repo under `archive/` unchanged, as the safety copy. Do the same for `AGENTS.md` if you split it too (step 8).
6. **Write the repo `README.md`**: how the system works (the retrieval and update rules below) and the file index, kept in step with the local index.
7. **Rewrite the local `~/MEMORY.md` slim.** Keep only: the repo link and clone path, the retrieval and update rules, the file index, and the always-loaded core. The core holds only rules that must never be missed: identity basics, hard safety lines, and standing permissions. Everything else moves to topic files.
8. **Optional: split `AGENTS.md` the same way.** Operating lessons group naturally by work area (`lessons-<area>.md`); the slim local file keeps a pointer, the retrieval rule, and a compact always-on core.
9. **Commit and push**, then verify the push landed (local HEAD matches the remote).

## Daily operation

- **Retrieval:** when a question or task touches a topic, pick the file whose name and description best fit, pull the clone, read that file, and answer or act from it. Read more than one file when a task spans topics.
- **Updates:** when a conversation produces a durable fact, preference, decision, commitment, or correction, update the matching repo file in the same turn: edit it in the clone, commit, push. Never leave a durable update only in a chat transcript or a local note.
- **New topics:** a genuinely new topic gets a new file with a plain, obvious name, plus a new index line in the local `~/MEMORY.md` and the repo `README.md`, in the same commit.
- **Local-only memory stays local.** Anything the platform maintains on its own (relationship files, daily notes, background summaries) does not move into the repo; when something durable surfaces there, fold it into the matching topic file.
- **Corrections:** fix the superseded claim in the topic file where it lives, in the same turn the correction arrives, so no file keeps an outdated fact active.

## Hard rules

- The repo stays **private forever**. Never make it public, and never copy its contents into public repos, posts, or shared documents.
- **No secrets in memory files.** Passwords, tokens, codes, and card or account numbers never go in a topic file, the local core, or a commit message. Record where a secret is stored, never its value.
- **Pull before reading, push after writing.** A stale clone gives stale answers; an unpushed update is an update that can be lost.
- **The safety core stays local.** The always-loaded core must work with no network and no GitHub; never move a safety-critical rule into the repo only.
- Memory is curated understanding, not a transcript or a transaction log: durable facts, preferences, decisions, and corrections belong in the files; routine progress and tool-call trails do not.
