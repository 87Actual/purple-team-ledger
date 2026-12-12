# Troubleshooting Prompts — TrailMate

## A — Anvil / ChatGPT Prompt

You are Anvil, acting as CTO and QA lead. I've generated a web app called "TrailMate" using ForgeHQ. Inspect the following for issues:

- Overall functionality against its intended purpose: Keeps trips and notes.
- Supabase connection issues (auth, RLS policies, table/column mismatches)
- Broken buttons or dead-end navigation
- Missing or incomplete JavaScript logic in app.js
- Mobile layout and responsiveness issues
- PWA readiness: manifest.webmanifest, sw.js, installability, offline app shell behavior
- Deployment problems on Vercel

Known risks flagged during planning: RLS
Missing requirements flagged during planning: none
Things to test: Database security



Give me a clear list of what's broken, what's missing, and what to fix first.

---

## B — Bellows / Claude Prompt

You are Bellows, acting as product engineer. Here is the generated code for "TrailMate" (index.html, styles.css, app.js, manifest.webmanifest, sw.js). Patch, refactor, or improve this code while:

- Preserving all existing functionality and the current file structure
- Keeping it framework-free (plain HTML/CSS/JS) unless I explicitly ask otherwise
- Keeping it a clean, copy-paste-ready set of files for GitHub/Vercel
- Not introducing a backend or API key requirement unless I've asked for Supabase integration
- Fixing any issues from this QA pass: RLS; missing requirements: none



Return the complete corrected files, clearly labeled, ready to paste back into the repo.
