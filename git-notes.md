# Git and GitHub Notes

My personal notes, so I can do everything myself without asking anyone.

- GitHub username: `rishisanapala4-dev`
- Repo: `python-practice`
- Repo link: `https://github.com/rishisanapala4-dev/python-practice.git`
- My project folder: `C:\Users\ggnxt\Desktop\python-practice`

---

## 1. What are Git and GitHub?

- **Git** is a tool on my computer that keeps the history of my code. It remembers every version I save.
- **GitHub** is a website that stores my code online, so it is safe and recruiters can see it.
- **Repo (repository)** = a project folder that Git is tracking.
- **Local** = on my computer. **Remote** = on GitHub. The remote is called `origin`.

Simple picture:

```
My computer (VS Code)  --->  git add / commit / push  --->  GitHub (online)
```

---

## 2. One-time setup (already done, never repeat)

1. Created a GitHub account (signed up with Google).
2. Created a public repo named `python-practice`.
3. Installed Python, VS Code and Git.
4. Told Git who I am:
   ```
   git config --global user.name "Your Name"
   git config --global user.email "your-gmail@gmail.com"
   ```
5. Cloned the repo to the Desktop:
   ```
   cd C:\Users\ggnxt\Desktop
   git clone https://github.com/rishisanapala4-dev/python-practice.git
   ```
6. Pushed the first file and signed in to GitHub in the browser once. The login is now saved.

---

## 3. Daily workflow (do this every time I code)

1. Open VS Code.
2. **File -> Open Folder** -> choose `python-practice`.
3. Write code and **save with Ctrl+S**. Unsaved files are NOT included in a commit.
4. Open the terminal: **Ctrl + `** (the backtick key, above Tab). Check the path shown ends with `python-practice`.
5. Run these 3 commands:
   ```
   git add .
   git commit -m "what I did today"
   git push
   ```
6. Refresh the GitHub repo page and check that the files are there.

### What each command means

| Command | Meaning |
|---|---|
| `git add .` | Pick all changed files to include. The `.` means everything in this folder. |
| `git commit -m "message"` | Save a snapshot of those files with a short message. |
| `git push` | Upload the saved snapshots to GitHub. |

Memory trick: **add = pick, commit = save, push = upload.**

### Good commit messages

- `day 1 python practice`
- `solved contains duplicate`
- `added expense tracker project`

Write what was done, in a few words.

---

## 4. Useful commands

| Command | What it does |
|---|---|
| `git status` | Shows which files are changed or not yet committed. Use it when confused. |
| `git log --oneline` | Shows the list of my commits. |
| `git pull` | Downloads new changes from GitHub to my computer. |
| `git clone <link>` | Copies a GitHub repo to my computer (done once per repo). |
| `git branch` | Shows the current branch name (should be `main`). |

---

## 5. Terminal basics (folders)

| Command | What it does |
|---|---|
| `cd foldername` | Go into a folder. |
| `cd ..` | Go up one folder (out of the current folder). |
| `cd C:\Users\ggnxt\Desktop` | Jump straight to the Desktop. |
| `dir` | List files in the current folder. |
| `cls` | Clear the screen. |

The terminal prompt shows where I am, for example:
`PS C:\Users\ggnxt\Desktop\python-practice>`

Git commands only work **inside a repo folder** (`python-practice`).

---

## 6. Running Python files

In the VS Code terminal, inside the folder:

```
python filename.py
```

If `python` is not recognized, try `py filename.py`.

---

## 7. Errors I have seen and how I fixed them

### "fatal: not a git repository"
- Cause: I was in the wrong folder (like `hello`), not the cloned repo.
- Fix: `cd` into `python-practice`, or `cd ..` and then `cd python-practice`.

### "src refspec refs/heads/main does not match any"
- Cause: nothing was committed yet, so there was nothing to push.
- Fix: create a file, save it, then run `git add .` and `git commit -m "message"`, then push again.
- If the branch is called `master`, run `git branch -M main` first.

### "Please tell me who you are"
- Fix: run the two `git config --global` commands from section 2.

### 403 "Permission denied to <other account>"
- Cause: Windows had saved an old GitHub login (a different account).
- Fix:
  1. Windows key -> **Credential Manager** -> **Windows Credentials**.
  2. Find `git:https://github.com` -> click the arrow -> **Remove**.
  3. Run `git push` again.
  4. In the sign-in popup choose **Sign in with a code**, open `github.com/login/device` in an incognito window, sign in as `rishisanapala4-dev`, paste the code and authorize.

### "destination path already exists" (when cloning)
- Cause: a folder with that name is already there.
- Fix: rename or delete the old folder, or clone with a new name:
  `git clone <link> new-folder-name`

### "cloned an empty repository" warning
- Normal for a new empty repo. Ignore it.

---

## 8. Checklist when something goes wrong

1. Which folder am I in? Look at the terminal path.
2. Did I save the file (Ctrl+S)?
3. Run `git status` and read what it says.
4. Read the **last line** of the error message. It usually tells the problem.
5. Copy the exact error and search it, or ask for help.

---

## 9. Habits to keep

- Commit and push **every day**, even small work. A GitHub page with daily activity looks great to recruiters.
- Keep all practice and projects in this repo (or new repos), each with a clear name.
- Write a `README.md` for each project: what it does, how to run it.
- Never put passwords or secret keys in code that I push.

---

## 10. My other note files (to create later)

- `dsa-notes.md` for pattern notes, for example "Two Sum: store seen numbers in a dict and check if target minus current exists."
- `python-notes.md` for Python concepts I learn.