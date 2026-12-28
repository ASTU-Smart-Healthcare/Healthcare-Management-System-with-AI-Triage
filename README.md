# Smart Healthcare Management System: Member Guide

## 1. Install (once)
- Git: https://git-scm.com/downloads
- Python 3.11 or newer: https://www.python.org/downloads/ (tick **Add Python to PATH**)
- Node.js 22.12 or newer: https://nodejs.org/
- A code editor such as VS Code: https://code.visualstudio.com/



## 2. Download the project (once)
```
git clone https://github.com/ASTU-Smart-Healthcare/Healthcare-Management-System-with-AI-Triage.gitcd 
git switch develop
```

## 3. Set up the backend (once)
```
cd backend
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
python manage.py runserver
```
Open http://127.0.0.1:8000. Press Ctrl+C to stop.

**Do not run `migrate` until the team leader says the login module is merged.**
A warning about unapplied migrations is expected until then. After that, run:
```
python manage.py migrate
```

## 4. Set up the frontend (once, in a second terminal)
From the project folder:
```
cd frontend
npm install
npm run dev
```
Open http://localhost:5173.

## 5. Start a task
From the project folder, get the latest work and create **your own branch**:
```
git switch develop
git pull
git switch -c feature/your-task
```
Example: `feature/pharmacy`. Never work directly on `main` or `develop`.

## 6. Save and upload your work
```
git status
git add .
git commit -m "feat: add medicine list"
git push -u origin feature/your-task
```
Check `git status` first: `.venv`, `node_modules` and `.env` must not be listed.

Then on GitHub, click **Compare & pull request**, set the base to **develop**,
and ask a teammate to review it.

## 7. Every day
Get your teammates' new work into your branch:
```
git switch feature/your-task
git fetch origin
git merge origin/develop
```
If an editor opens for a merge message, save and close it.
Then, only if the files changed:
- Backend: activate `.venv`, then `pip install -r requirements.txt`
  (and `python manage.py migrate` once migrations are allowed).
- Frontend: `npm install`

## 8. After your pull request is merged
Go back to step 5 and start a new branch.

## Common problems
| Message | What to do |
|---|---|
| `python` is not recognized | Reinstall Python with **Add to PATH**, then open a new terminal |
| `No module named django` | Activate: `.venv\Scripts\activate` |
| `No such file or directory` | You are in the wrong folder; run `dir` to check |
| `CONFLICT` after merge | Do not guess or delete code; ask the person who wrote the other change |
| `rejected` when pushing | Run `git pull` on your branch, then push again. Never use `--force` |
| Permission denied (403) | Accept the GitHub invitation and check you are signed in to that account |

## Team rules
- One branch per task, small commits, clear messages (`feat:`, `fix:`, `test:`, `docs:`).
- Write a test for what you build.
- Never upload passwords or `.env` files.