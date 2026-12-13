# How to publish your project on GitHub

The repository must be **public** and must have an **MIT** or **Apache 2.0** licence.
Suggested repository name: `price-change-explainer` (Scenario 1) and `price-change-explainer-extended` (Scenario 2).

You have **two repositories**, one for each scenario. Do everything in this guide once for each of them, in a separate
folder, and then hand in `name_capstone1.txt` with both links (see [SUBMISSION.md](SUBMISSION.md) section 1.2).

## 1. Set up your project folder

Keep your project in its own folder, outside the legacy system folder you were given. [SUBMISSION.md](SUBMISSION.md)
shows the folder layout your repository must have, for Scenario 1 and for Scenario 2. Scenario 2 is a Nuxt project;
`npm create nuxt` creates most of it.

Create `.gitignore` **before** your first commit:

```
.env
*.key
__pycache__/
.venv/
node_modules/
.nuxt/
.output/
.data/
build/
dist/
*.exe
*.sqlite
*.db
backups/
exports/
company_files/
legacy-sap-image.tar
```

Create `.env.example` with placeholder values only, listing the settings your solution uses:

```
# Copy this file to .env and fill in your own values.
LLM_API_KEY=your-api-key-here
LLM_MODEL=your-model-name
```

Scenario 2: Nuxt reads private settings on the server only. Declare them under `runtimeConfig` in
`nuxt.config.ts` (not under `runtimeConfig.public`, which is sent to the browser) and set them with
variables that start with `NUXT_`, for example `NUXT_LLM_API_KEY=your-api-key-here`. A production-ready Scenario 2 also lists the database location,
the session secret and the first administrator's settings (placeholders only), for example
`NUXT_SESSION_SECRET=a-long-random-text`.

Never publish API keys, passwords, your `.env` file or the legacy system image. A public repository can
be read by anyone, so check your run log and screenshots for keys too.

## 2. Write the README

Copy this into `README.md` and fill in every section. Keep it short and factual.

````markdown
# <Project name>

<One sentence: what it does and for whom.>

- Author: <your name>

## Which scenario fits you?
<Two sentences and a link to the other scenario's repository: see SUBMISSION.md section 1.1.>

## Problem
Who is affected, how a "why did the price go up?" question is answered today, and what is slow.

## What it does
- Built and working: <list>
- Designed only: <list>

## Install and use (user copy)
Download the installer from the Releases page (link), run it (Windows: More info, Run anyway), open the system,
enter your key and select the two folders (or press Use sample data) on first start. Screenshot of the pop-up.

## Demo video
<paste the video link here, on its own line (see step 6)>

## Architecture
Diagram of the data flow: what comes from the legacy system and what is new.
![Architecture](docs/architecture.png)

## Run from source (developers)
Full steps are in `DEVELOPING.md`. In short:

1. Prerequisites: <versions>
2. Install: <commands>
3. Settings: copy `.env.example` to `.env` and fill in your own values.
4. Data: <which exported files are needed and which folder to put them in>
5. Start: <command, and the address to open>
6. Scenario 2 only: <the test supplier accounts you created (fake names and passwords)>

## Example
One real question, the answer shown, and where each reason came from (a screenshot is fine). Scenario 2: also one submission and the answer it produced.

## Production readiness (Scenario 2)
How to run the production build, the health check, how to run the tests and the CI status, backup and
restore, a link to `docs/runbook.md`, and what is simulated (for example email).

## Time saved
| Step | Before (minutes) | After (minutes) |
| --- | --- | --- |
| ... | ... | ... |
| **Total** | ... | ... |

Time saved: ... minutes (... %). Assumptions: ...

## Cost estimate
Model, tokens per question, price with source and date, cost per question and per month.

## Evaluation
Test questions, reasons found, reasons made up, models compared, errors explained.

## Security
How keys, supplier access or file handling, and prompt injection are handled.

## Assumptions, risks and limits
Include when the answer should not be trusted.

## Improvement plan
Your own discussion: weaknesses of your prototype, changes to the company's way of working, what
comes first, effort and cost, who has to change, and risks.

## AI assistance
Which AI coding assistants you used and for what.

## License
MIT (or Apache 2.0). See [LICENSE](LICENSE).
````

## 3. Commit your work

You need [Git](https://git-scm.com/downloads) and a [GitHub account](https://github.com/signup).
Your commit email is visible in a public repository; to hide yours, use the `noreply` address shown in
GitHub under **Settings > Emails**.

First time only:

```powershell
git config --global user.name "Your Name"
```

```powershell
git config --global user.email "your-github-noreply-address"
```

In your project folder:

```powershell
git init -b main
```

```powershell
git add .
```

Check the list of files. If `.env` or any key is in it, stop and fix `.gitignore`.

```powershell
git status
```

Search the files you are about to publish for secrets. Placeholders are fine; real values are not.

```powershell
git grep --cached -niE "api[_-]?key|password|secret|token|sk-"
```

```powershell
git commit -m "Initial version"
```

## 4. Create the public repository and push

1. On GitHub, click **+** > **New repository**.
2. Enter the repository name and choose **Public**.
3. Do **not** add a README, `.gitignore` or licence here (the repository must start empty).
4. Click **Create repository**.

Then run, with your own username and repository name (sign in when the browser asks):

```powershell
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPOSITORY.git
```

```powershell
git push -u origin main
```

## 5. Add the licence

Choose one:

- **MIT**: short and simple; others may use your code if they keep your copyright notice.
- **Apache 2.0**: similar, with an explicit patent grant; changed files must be marked as changed.

In your repository on GitHub:

1. Click **Add file** > **Create new file**.
2. Name it `LICENSE`.
3. Click **Choose a license template**, pick **MIT License** or **Apache License 2.0**, and fill in
   your name and the year if asked.
4. Click **Review and submit**, then **Commit changes**.

Bring the file into your local folder:

```powershell
git pull
```

For later changes:

```powershell
git add .
```

```powershell
git commit -m "Describe the change"
```

```powershell
git push
```

## 6. Record and embed your demo video

Record a video of **up to 3 minutes** showing your prototype working, with your voice or captions.

Show at least:

- Scenario 1: the cleaning scripts running, a "why did the price go up?" question, and the AI answer
  traced to file, sheet and row.
- Scenario 2: a supplier signing in and submitting a price with a reason, the item manager approving it, then
  the procurement page showing the re-costed product and the AI answer traced to the submission, and the audit
  entry.

Also show one hard case, such as a blank or vague reason.

**Record** (MP4 with H.264 plays in most browsers):

- Windows: press **Windows + Shift + R**, select the screen area, and save the recording.
- Mac: press **Shift + Command + 5** and choose a screen recording.

The file must be **under 10 MB** (the limit on a free GitHub plan). If it is larger, export it at a
lower resolution (for example 720p in Clipchamp) or make it shorter.

Close `.env` files and anything showing keys or personal information before recording. Anyone with the
video link can watch it.

**Embed:**

1. In your repository, open **Issues** > **New issue**.
2. Drag the video file into the description box and wait for the upload to finish. A link starting
   with `https://github.com/user-attachments/` appears.
3. Copy that link. You do not need to submit the issue.
4. Edit `README.md` and paste the link on its own line under `## Demo video`, with a blank line above
   and below. Do not wrap it in brackets.
5. Commit the change, then run `git pull` in your local folder.
6. Open your repository while signed out and check that the video **plays inside the README**.

## 7. Check before you submit

- [ ] The link opens in a private browser window where you are not signed in.
- [ ] The README displays correctly, including the diagram.
- [ ] The demo video plays inside the README and is no longer than 3 minutes.
- [ ] The licence shows on the repository page as MIT or Apache-2.0.
- [ ] `.env.example` is there; `.env`, keys and passwords are not.
- [ ] A fresh copy runs by following only your README.
- [ ] The Windows installer on your Release page installs on a clean computer and runs, and contains no key (see the
      full checklist in SUBMISSION.md section 7).
- [ ] Scenario 2: the production build starts from a clean clone with your documented commands, and the GitHub
      Actions run is green.
- [ ] `name_capstone1.txt` has the correct links to both of your repositories (SUBMISSION.md section 1.2).

**If you published a key by mistake:** revoke it with the provider and create a new one immediately.
Deleting the file is not enough, because it stays in the Git history.
