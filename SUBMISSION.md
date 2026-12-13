# Submission guide: Price change explainer (Scenario 1) and Price change explainer extended (Scenario 2)

Each scenario is submitted in **its own public GitHub repository**. Never put both scenarios in one repository, and
never mix their code. Each repository contains your working system, **a Windows installer for users**,
instructions for developers, your cost and evaluation evidence, and your architecture notes.

You build a solution for each scenario, so you hand in **two repositories** and **one text file** with their links
(section 1.2). Each repository must be **public** and must have an **MIT** or **Apache 2.0** licence
([GITHUB_GUIDE.md](GITHUB_GUIDE.md) explains how to publish it). A private repository is not marked.

This is an individual project. Where a rule differs, it says **Scenario 1** or **Scenario 2** (a Nuxt
supplier page built as a production-ready system).

## 1. What must be in the repository

```
your-repo/
  README.md             user instructions (section 3.4), what the system does, demo video, time saved, improvement plan
  DEVELOPING.md         developer instructions (section 4), including how to build the installer
  ARCHITECTURE.md       architecture and data flow (section 6)
  LICENSE               MIT or Apache 2.0
  .env.example          every setting the system needs, with NO real values (developers only)
  .gitignore            must list .env, build/, dist/ and the other entries in section 2
  submission/
    cost_estimate.md    your cost estimate, checked against your run log (section 5)
    evaluation.md       your test set and results (section 5)
  logs/                 your run log of AI calls (no keys, no personal data)
  prompts/              your prompts
  sample_data/          a small fictional sample of the legacy files, so anyone can try the system (section 3.6)
  docs/
    architecture.png    the architecture and data-flow diagram, shown in README.md and ARCHITECTURE.md
    runbook.md          Scenario 2 only (PR-16)
  installer/            scripts and settings that build the Windows installer (section 3)
  .github/workflows/    release.yml builds the installer and attaches it to a GitHub Release.
                        Scenario 2 also needs ci.yml (PR-13)
  tests/                your automated tests (Scenario 2: required; Scenario 1: recommended)
  src/                  Scenario 1: your source code
                        Scenario 2: the Nuxt project files (package.json, lock file, nuxt.config.ts, pages/,
                        components/, server/), Dockerfile and docker-compose.yml
```

The finished installer is **not** committed. It is attached to a **GitHub Release** of the repository (Releases, Draft a
new release, upload the file), and `README.md` links to that page.

Your demo video is **not** committed either. It is embedded in `README.md` as described in
[GITHUB_GUIDE.md](GITHUB_GUIDE.md) (up to 3 minutes, under 10 MB).

### 1.1 The link between the two repositories

The two scenarios answer one question for two kinds of company, so **each repository links to the other**. Put this
section in `README.md`, near the top, with a working link:

Scenario 1 repository (`price-change-explainer`):

> ## Which scenario fits you?
> This is **Scenario 1**: the company does not change how it works. Suppliers keep emailing prices and the item
> manager keeps the Excel price lists, and this tool finds the reasons behind a price change.
> If your company is **ready to adopt a new supplier price submission system**, go to
> [Price change explainer extended](LINK TO THE SCENARIO 2 REPOSITORY) (Scenario 2).

Scenario 2 repository (`price-change-explainer-extended`):

> ## Which scenario fits you?
> This is **Scenario 2**: a new supplier price submission system that the company has to roll out and adopt.
> If your company is **not ready to roll out and adopt a new system** and needs a workaround on its existing files,
> go to [Price change explainer](LINK TO THE SCENARIO 1 REPOSITORY) (Scenario 1).

Replace the link text with the real address of your other repository. The link must open without signing in.

### 1.2 What you hand in: name_capstone1.txt

Hand in a plain text file named `name_capstone1.txt`, where `name` is your own name (for example `siti_aminah_capstone1.txt`),
with your name and the address of each of your two repositories:

```
Name: <your full name>
Scenario 1 (Price change explainer): https://github.com/<your-username>/price-change-explainer
Scenario 2 (Price change explainer extended): https://github.com/<your-username>/price-change-explainer-extended
```

Both repositories must be public and open without signing in. Hand in this file; the code stays in the repositories.

## 2. Secrets: the real `.env` is never uploaded

`.env` holds your AI service key and any database or mail settings. It must **not** be in the repository.
`.env.example` is the empty template that **is** in the repository. The same rule covers the installer: **it contains no key,
no password, no `.env` and none of the company's data**. Users type their own key into the first-run pop-up (section 3.3).

`.gitignore` must contain at least:

```
.env
.venv/
__pycache__/
.pytest_cache/
node_modules/
.nuxt/
.output/
.data/
build/
dist/
*.exe
*.sqlite
*.db
exports/
company_files/
```

Check before you push (both commands must print nothing):

```powershell
git ls-files | Select-String -Pattern '(^|/)\.env$'
```

```powershell
git grep -n -I -E "sk-[A-Za-z0-9_-]{20,}"
```

If a key was ever committed, deleting the file is not enough: it stays in the history. **Revoke the key with the provider and
create a new one**, then remove it from the history or start a fresh repository.

## 3. User copy: one installer, nothing else to set up

A user is not a developer. The whole user experience is:

> **Download, run, install, use.**

No Docker, Python, Node.js, terminal, `.env` file or database to set up. Everything the system needs is compiled into **one
Windows installer**. The only things the user brings are their own AI service key and the folders that hold the legacy
system's files, which they select in a pop-up the first time the system starts.

### 3.1 What you deliver

The file is attached to a GitHub Release and linked from `README.md`:

| System | File | How the user installs it |
| --- | --- | --- |
| Windows 10 and 11 (64-bit) | `<ProjectName>-Setup-<version>.exe` | Double-click, Next, Finish. A Start menu and desktop shortcut are created |

A Linux installer (AppImage or `.deb`) is optional and earns no extra marks. Because the installer is not code-signed,
Windows may show "Windows protected your PC". The README must tell the user to click **More info, then Run anyway**.

### 3.2 What the installer must contain

| Part | Requirement |
| --- | --- |
| Runtime | The runtime and every library are bundled (for example Python with PyInstaller, or the Node.js runtime for Nuxt). The user never installs them |
| Web page | The page is built ahead of time and served by the program itself. One local address, no separate web server to install |
| Database | Scenario 2: an **embedded** file database (SQLite) in the user's data folder, no Docker and no database server. Scenario 1: any files you create are kept in the user's data folder |
| Launcher | The shortcut starts the system on `127.0.0.1` (a free port if the usual one is busy) and opens the user's browser at it. Closing the launcher window stops the system |
| Pictures, fonts | Inside the installer |
| Sample data | The small sample of section 3.6, in a read-only folder next to the program |
| **Not** inside | any API key, `.env`, test accounts, developer databases, tests, and **the full legacy data** (the user points to their own folders, or tries the small sample, sections 3.3 and 3.6) |

Keep one code base. A developer can run the same code from source against a server database, and Scenario 2 keeps its
Docker deployment (PR-1) next to the installer.

### 3.3 First-run pop-up: key, data folders and, for Scenario 2, the first administrator

The first time the system starts (no saved settings), a pop-up opens **before** anything else. It can be reopened later from
Settings.

| Field | Required | Notes |
| --- | --- | --- |
| AI service key | **Yes** | Masked field and a link to where the user gets a key. A **Test key** button makes one tiny request; **Save and start** stays disabled until the test passes |
| Model | No | Pre-filled, under "Advanced" |
| Folder with the legacy system's export files | **Yes**, unless the sample is used | A folder picker. The pop-up checks that the folder is not empty and says in plain words what it found |
| Folder with the company's own Excel files | **Yes**, unless the sample is used | Same |
| **Use sample data** button | No | Selects the built-in sample instead of the two folders, so someone who does not have the legacy system can try the system (section 3.6) |
| First administrator (Scenario 2) | **Yes** | Name, email and a password chosen by the user. No default password exists |
| Email settings (Scenario 2) | No | Only if you send real email. Otherwise notifications are shown on the page or written to an outbox log, and the pop-up does not ask |

Rules the pop-up must follow:

1. **Where it is saved:** the user's own data folder, outside the install folder: `%APPDATA%\<ProjectName>\settings.json`.
   It is never in the repository, never in the installer, never written to a log.
2. **The browser never gets the secret back.** After saving, the page can only show the key masked (last four characters).
3. **Local only.** The setup endpoint accepts requests only from `127.0.0.1`, and only until the first run is complete.
   It can write only the settings file.
4. **The system never connects to the legacy database.** It only reads the files in the folders the user selected,
   and leaves them unchanged.
5. **A bad key does not crash the system.** If the AI service rejects the key later (revoked, no credit), the user sees
   a clear message and the pop-up opens again.
6. **One settings loader for everyone.** Setting names stay the same as in `.env.example`; the loader reads, in this order,
   environment variables (developers), then `settings.json` (installed system).
7. Updating the system keeps the user's data and settings. The uninstaller asks "Also remove my data?", default no.

### 3.4 What the README user section contains

Short, with a screenshot of the pop-up, for a person who has never programmed:

1. **Download** the installer from the Releases page (link).
2. **Run it** and follow the screens (the "More info, Run anyway" note).
3. **Open the system** from the Start menu or the desktop icon.
4. **First time only:** paste your key, select the two folders or press **Use sample data** (Scenario 2: create the first
   administrator), press Save and start.
5. **Use it:** Scenario 1, choose a product and read why its price changed. Scenario 2, sign in; a supplier submits a price, the
   item manager approves it, and procurement reads the explanation.

Also in the README: what the system is and who uses it; the fact that the key is the user's own and the AI service charges
that account (quote your cost per question from `submission/cost_estimate.md`); where the data lives; how to uninstall; and
troubleshooting ("the page does not open", "key rejected", "port in use", "folder not accepted").

### 3.5 How the installer is built (belongs in DEVELOPING.md)

- The installer is built **on Windows**; a PyInstaller build does not cross-compile.
- A GitHub Actions workflow `.github/workflows/release.yml` runs on a `v*` tag, builds on a Windows runner and uploads the
  file to the Release. It is required for Scenario 2 and recommended for Scenario 1; if you build by hand, say so in
  `DEVELOPING.md` and attach the file to the Release yourself.
- Suggested tools: PyInstaller (Python runtime), Inno Setup (Windows installer), the Node.js runtime with Nuxt's production
  build for Scenario 2. Any equivalent tool is fine if it meets sections 3.2 and 3.3.

### 3.6 Sample data: so anyone can try it

People outside the course do not have the legacy system. Your repository therefore includes a small **`sample_data/`**
folder, so that a user, a reviewer or a developer can try the system straight away:

- **Fictional data only,** taken from the course's legacy system. Nothing real or personal.
- **Small:** at most 3 finished products, with only the items, suppliers, price lists and old product BOM sheets that those
  products use. It is not the whole data set, and it does not include the products you keep unseen for your evaluation.
- **Same layout as the real folders:** one folder with the SAP export files and one with the company's Excel files, so the
  code that reads the real files reads the sample unchanged. Cut it down with a script that is in the repository
  (for example `sample_data/make_sample.py`), not by hand-editing the files.
- **Easy to use:** the installer carries it and the first-run pop-up has **Use sample data**; a fresh `git clone` can use it
  too (`DEVELOPING.md` says how).
- **Scenario 2:** choosing the sample may create a few demonstration supplier accounts with a stated demo password, only in
  that mode. A normal installation never has default accounts (PR-6).
- **The README says** which products are in the sample and which question to ask first.

Your system must still run on the full, real folders (and on newly generated ones at marking time), not only on the sample.

## 4. Developer copy (DEVELOPING.md): clone, run, test, continue the work

**Getting the code:** `git clone <repo-url>`. To suggest a change to someone else's repository, fork it on GitHub, clone
your fork and open a pull request.

**Run it from source** (developers only; users use the installer). Say which versions are needed (Scenario 1: Python;
Scenario 2: Node.js 20 or later, Docker for the production deployment). Give the steps for Windows PowerShell.

1. Copy the settings template and fill in your key. Never share this file:

   ```powershell
   Copy-Item .env.example .env
   ```

2. Install what the project needs, then start it. Give each command, and the address to open.
3. Point it at the folders that hold the legacy system's export files and the company's Excel files, or at `sample_data/`.

**Tests:** the command that runs them. They must pass without calling the AI service (use a stand-in model) so they cost
nothing. Scenario 2: this is the command that CI runs.

**Build the installer:** follow `installer/` and section 3.5; test the result on a clean machine (section 7).

**Working rules:** work on a branch and merge through a pull request, commit small, never commit `.env`, installer files, a
key or the company's files, and run the two checks in section 2 before you push. A pull request says what changed and how
you checked it.

**Where things live:** a table of the main changes a developer may want to make, and the file to edit for each (for example
the prompts, the cleaning code, the costing rule, the page, the permissions, the installer scripts).

## 5. Evidence files (required)

**`submission/cost_estimate.md`** (about half a page):

- the model, the date of your run and the number of questions in your run log;
- the price per million input and output tokens, with the pricing page and the date you read it;
- tokens in and out per question, from `logs/`;
- the cost of one question and of a month at a volume you justify. It must agree with your run log (a gap above about 20% needs an
  explanation).

**`submission/evaluation.md`**:

- at least 5 test questions with known correct answers, including hard cases (a blank or vague reason, several suppliers);
- products you kept unseen while building and used only here;
- reasons found and reasons made up, with each error explained;
- the same test with two models, compared.

**`logs/`**: the run log of your AI calls (input, output, tokens, time). Remove keys and personal data first.

**Scenario 2 also:** `docs/runbook.md` (PR-16), the automated tests, a passing GitHub Actions run, and the measurements for
PR-15 (capacity) and the results of the backup and restore test (PR-5), in `submission/` or `docs/`.

## 6. The architecture notes (ARCHITECTURE.md, required)

Explain, with the diagram `docs/architecture.png` and a table, how the parts connect. Use the real files of your
project. Show **both layouts**: running from source, and the installed system. The notes must show:

- what comes from the legacy system (which exported files and company files, read only) and what is new;
- where the AI is called, what is sent to it and how the answer is checked against the data;
- Scenario 1: the path from the files to one answer, step by step, with the file that does each step;
- Scenario 2: the path of one submission, from the supplier's page through the server, the database, the approval and the
  procurement answer, with the file that does each step; the endpoints the page may call and who may call each; and how the
  legacy system would stay in step without your system writing to its database (the export file for SAP);
- the protection points: where the key lives and that it never reaches the browser, how supplier text is kept from changing
  the AI's behaviour, how access is limited, and where the settings file is read.

If you change an endpoint, a port or a permission, update this file in the same pull request.

## 7. Before you submit: checklist

Test the installer on a **clean machine**: a computer or virtual machine with **no Python, no Node.js and no Docker**, on
Windows 10 or 11. Install only from the file on your Release page, as a user would.

- [ ] The README has the "Which scenario fits you?" section and its link to the other scenario's repository opens.
- [ ] `name_capstone1.txt` has your name and the links to both repositories, and both open when you are signed out.
- [ ] Each repository URL opens without signing in and shows `README.md`, `DEVELOPING.md`, `ARCHITECTURE.md`, `installer/`,
      `submission/` and a `LICENSE` (MIT or Apache 2.0).
- [ ] The Releases page has the Windows installer, and `README.md` links to it.
- [ ] No `.env` in the repository; `.env.example` is there with empty values; both checks in section 2 print nothing.
- [ ] The installer contains no key (search it for `sk-`), no `.env` and no legacy data apart from the small sample.
- [ ] `sample_data/` is in the repository: small, fictional, cut by a script, and the system runs on it from the installer and
      from a fresh clone.
- [ ] Clean Windows machine: download, run, install, open. The first-run pop-up appears; a wrong key is rejected by
      **Test key**; a right key and the two folders (or the sample data) let you in; a real question is answered (Scenario 2: also the first
      administrator is created, a supplier submits, the item manager approves).
- [ ] The settings file is in the user's data folder (not the install folder), and the browser never shows the full key.
- [ ] Closing and reopening the system keeps its data and settings; uninstalling asks about removing data.
- [ ] A fresh `git clone` follows `DEVELOPING.md` and starts the system from source, and the tests pass.
- [ ] The demo video plays inside the README and is no longer than 3 minutes.
- [ ] `README.md` has the time-saved table and your own improvement plan; `ARCHITECTURE.md` shows both layouts and matches the
      code.
- [ ] `submission/cost_estimate.md`, `submission/evaluation.md` and `logs/` are committed.
- [ ] Scenario 2: the production build starts from a clean clone, the PR-1 to PR-17 points are covered, and the GitHub Actions
      runs are green.
- [ ] No key, password or personal data in any file or in the git history.
