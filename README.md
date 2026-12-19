# 💸 MoneyWise — Pocket Money & Savings Tracker

**IAIB 2026 · MoneyWise Problem Statement**

MoneyWise helps students see exactly where their pocket money goes. Log money
received and money spent, watch spending by category, set a savings goal with a
target date, and get smart alerts that do the maths for you — like
*“Save ₹55 a day to reach your goal in 20 days.”*

> All data is sample/fictional and stays **in your own browser** (localStorage).
> No login, no account, no server-side storage.

---

## 📱 Live app

**Live link:** `<< add your deployed link here after publishing >>`
(tested in a private/incognito window — opens straight into the app)

## ✨ Features

### The six mandatory features

| # | Feature | What you get |
|---|---------|--------------|
| **F1** | **Add an entry** | Slide-in form with date, money in/out toggle, category (with quick-pick chips), amount and optional note. Validation rejects blank fields, zero/negative amounts, non-numeric input, impossible dates (e.g. 31 Feb) and future dates, with a message under each field. |
| **F2** | **Saved history** | Every record is stored in the browser's localStorage and shown newest-first. Refresh the page, close the tab, come back tomorrow — records are still there. A counter shows “X records shown · Y total saved in this browser”. |
| **F3** | **Edit & delete** | Pencil/trash buttons on every row (with a confirm step for delete). Totals, both charts, the progress bar and every alert recalculate instantly. |
| **F4** | Filter or search | Search box (matches notes and categories), category dropdown, from/to date range, plus one-tap chips: All time, This week (today + 6 days before), This month, Money in, Money out. |
| **F5** | Goal & dashboard | Set a target amount and date. Dashboard shows total received, total spent, current balance, saved-so-far, a doughnut chart of spending by category, a 7-day in-vs-out bar chart, and a progress bar with % and days left. |
| **F6** | Smart alerts | Date-based: “Save ₹X a day to reach your goal in N days” (also: goal reached, deadline passed, last-day). Data-based: “Food & snacks = 45% of your spending”, inactivity warning after 7 days with no entries, overspending warning when balance goes negative, monthly-budget status. |

### Bonus features

- 🗓️ **Monthly spending budget** — set a cap for the current month with a colour-coded progress bar.
- 🔥 **No-spend streak** — counts consecutive days without any expense.
- 🏅 **Savings milestones / badges** — nine earnable badges (First step, 3-day streak, Halfway to goal, Goal achieved, Budget hero…).
- 🤖 **Money Coach** — a rule-based coach that reads *your* numbers and suggests practical next steps (50/30/20 rule, snack-cost trade-offs, budget pace). Runs fully offline — no AI API, no data leaves the browser.
- 🎭 **Sample data** — one click loads “Kabir's” fictional records (the example journey from the problem statement: saving ₹2,000 for headphones).

## 🖼️ Screenshots

| Dashboard & smart alerts | History, filters & search |
|---|---|
| ![Dashboard](screenshots/dashboard.png) | ![History](screenshots/history.png) |

| Add / edit entry form | Money Coach (bonus) |
|---|---|
| ![Add entry](screenshots/add-entry.png) | ![Coach](screenshots/coach.png) |

| Phone view (375 px) |
|---|
| ![Mobile](screenshots/mobile.png) |

## 🛠️ Tech & tools used (per competition rules)

| Tool | Used for |
|---|---|
| HTML5 / CSS3 / JavaScript (ES6) | the whole app — one self-contained `index.html` |
| [Bootstrap 5.3](https://getbootstrap.com/) + Bootstrap Icons 1.11 | responsive layout, components, icons |
| [Chart.js 4.4](https://www.chartjs.org/) | category doughnut chart & weekly bar chart |
| Browser **localStorage** | all data storage (no backend) |
| Python 3 + [Flask 3](https://flask.palletsprojects.com/) | tiny static-file server for hosting (`app.py`) |
| [agent-browser (headless Chrome)](https://github.com/vercel-labs/agent-browser) | automated end-to-end testing of all six features |
| GitHub | code hosting |
| AI tools | **<< list every AI tool you actually used, e.g. “ZCode (z.ai) agent — code generation, README drafting” >>** |

*(Update the AI-tools row and the live link before submitting — the README must
list every tool you used.)*

## 🚀 Run it locally

**Option A — just open it**

Double-click `index.html`. Everything works from the file system; the Flask
server is only needed for hosting.

**Option B — Flask server**

```bash
pip install -r requirements.txt
python app.py        # → http://localhost:5000
```

## 🌍 Deploy (free options)

- **Render / Railway:** create a web service from this repo → it detects
  `requirements.txt` + `Procfile` automatically. Start command: `python app.py`.
- **GitHub Pages:** the app is static, so you can also serve `index.html` from a
  `gh-pages` branch (no server needed at all).

## 📁 Project structure

```
moneywise/
├── index.html          # the entire app (HTML + CSS + JS)
├── app.py              # optional Flask static server for hosting
├── requirements.txt    # Flask (for hosting only)
├── Procfile            # hosting start command
└── screenshots/        # screenshots for this README
```

## 🧪 How I tested

- Verified each of the six features on desktop **and** at a 375 px phone width.
- Validation checks: blank fields, negative/zero amounts, non-numbers,
  31-February style dates, future dates — all rejected with clear messages.
- Refreshed and reopened the browser — records persisted (localStorage).
- Checked that edit/delete instantly update totals, charts, progress bar and alerts.
- Confirmed no passwords, API keys or secrets are in this repository.

## 🗺️ What I'd add next

- CSV export/backup so students can move data between devices.
- Recurring entries (e.g. weekly ₹200 allowance added automatically).
- More charts: monthly trend line, comparison with last month.
