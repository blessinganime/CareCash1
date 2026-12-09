# CareCash1

**One line:** My partner is my mom, a private home care aide who gets paid weekly, keeps going over the weekly spending budget she sets for herself, and wants a simple way to see where she stands so she stays under it.

**Partner:** Mom (Private Home Care Aide) · **Partner's role:** Owner / End User · **Team:** Blessing Thomas · **Course:** CMP 464/343 Product 2 · **Last updated:** 12/08/2026 · **Live demo:** Runs locally via Flask (`http://127.0.0.1:5000`) — see Demo section

---

## 1. About the Partner
My partner is a private home care aide who works directly with clients, sometimes in live-in arrangements. Her pay comes in weekly checks, and she wants to manage that money so she can stick to a budget and save consistently. Other home care aides—especially those doing live-in work with demanding schedules—face the same challenge, so they are the broader group this could help. She is trying to improve spending control by separating her bills and savings upfront so she stays within her weekly limit.

---

## 2. Discovery Log

### Conversation #1 · 11/21/2026 · In person · with Mom
* **Their goals:** To budget weekly savings better so she always has enough set aside for savings and essential weekly expenses like bills, gas, and groceries.
* **How the work happens today:** She receives a weekly paycheck, sets a rough weekly spending limit in her head, and pays for gas, groceries, and bills directly from that same check throughout the week.
* **Pain points (how often · what it costs):** Happens every week; because bills and savings are not separated from everyday spending money upfront, she accidentally overspends on weekly errands, costing her consistent weekly savings progress (missing her weekly savings target multiple times a month) and adding financial stress by the end of the week.
* **Tools they use now:** Mental math, occasional handwritten notes, and checking her bank account balance after purchases are already made.
* **What they've tried / wish existed:** Tried keeping a strict weekly spending cap in her head, but wishes she had a dead-simple tool where she can enter her check, subtract fixed weekly bills, set a savings percentage, and immediately see her safe-to-spend limit.
* **Best quote:** *"[Insert your mom's exact quote from Conversation #1]"*

### Conversation #2 (Check-in & Prototype Walkthrough) · 11/23/2026 · Phone & In person · with Mom
* **Their goals:** Confirm the exact order of her weekly math (subtracting fixed weekly bills first, then taking a percentage of the remaining money for savings) and make sure she can look back at past weeks.
* **How the work happens today:** When she tries to track past weeks on paper, notes get misplaced, so she has no running record of whether she stayed on track week to week.
* **Pain points (how often · what it costs):** Every payday cycle (once a week), spending 10–15 minutes recalculating bills and guessing what is left over.
* **Tools they use now:** Phone calculator and memory.
* **What they've tried / wish existed:** Wished for an automatic weekly log that saves each week's numbers without complicated menus or bank logins.
* **Best quote:** *"[Insert your mom's exact quote from Conversation #2]"*

---

## 3. Workflow Map (today)

```mermaid
flowchart LR
    A[Receive Weekly Paycheck] --> B[🔁 Estimate bills & savings in head]
    B --> C[❌ Pay for gas, groceries & bills from one mixed pool]
    C --> D[🔴 Check bank balance mid-week & guess remaining limit]
    D --> E[🕳️ Go over weekly spending limit; weekly savings falls short]
```

---

## 4. Problem Statement
When she receives her weekly paycheck and begins paying for weekly expenses like bills, gas, and groceries, my partner struggles to keep her everyday spending separate from her bills and savings goal, which costs her consistent weekly savings and causes end-of-week stress every week. This happens because her fixed bills, savings target, and spending money stay combined in one pool without an upfront breakdown. Right now she relies on mental math and checking her total bank balance after making purchases, but that falls short because her total balance hides how much is actually safe to spend without dipping into savings.

**They'll know this is solved when:** Every week she sees her exact dollar amount for savings and her exact safe-to-spend limit before making weekly purchases, and she logs her weekly savings consistently without going over her limit.

---

## 5. Existing vs Desired Solutions

| Area | Today (existing) | Desired | Gap |
| :--- | :--- | :--- | :--- |
| **Paycheck Breakdown** | Mental math or phone calculator every payday | Instant calculation subtracting weekly bills first, then splitting savings vs. spending | No structured formula separating bills and savings percentage upfront |
| **Safe Spending Visibility** | Checks total bank balance (which mixes bill and savings money) | Clear, high-contrast display showing exact **Savings ($)** and **Safe Spending ($)** | Total bank balance hides her true weekly spending cap |
| **Weekly Record Keeping** | Loose paper notes or memory; loses track of past weeks | Automatic saved list of past weekly savings and spending splits | No lightweight, persistent history log across weeks |

**Solution type:** Custom web app (`CareCash1`).
**Why does this fit your partner?** Standard budgeting apps are built around monthly salaries, bank-account syncing, and complex categories that feel overwhelming and intrusive. A custom lightweight web tool built specifically for a **weekly paycheck** gives her one clean, high-contrast screen where she enters three numbers and gets an immediate answer.

---

## 6. Features & Benefits

| Feature (what it does) | Benefit for the partner | MVP or Later? |
| :--- | :--- | :--- |
| **Upfront Paycheck Split (`calculate_budget`)** — Subtracts weekly bills from weekly pay, applies a custom savings rate (e.g., `0.20` for 20%), and outputs exact Savings and Spending amounts | Eliminates mental math and protects bills and savings before she starts spending | **MVP** |
| **Invalid Paycheck Guard** — Checks that weekly pay is greater than `0` and alerts the user if invalid | Prevents confusing negative results or broken calculations | **MVP** |
| **Persistent Weekly History (`history.json`)** — Automatically saves each calculated week and loads all past weeks on screen | Lets her see her weekly savings consistency without losing records when closing the browser | **MVP** |
| **Whole-Number Percentage Input** — Lets her enter `20` instead of `0.20` for 20% | Makes entering her savings target faster and more intuitive | **Later** |
| **Payday Date Stamps & Goal Bar** — Adds the date to each saved week and shows total cumulative savings | Helps her track long-term progress toward a larger savings milestone | **Later** |

* **MVP (3 features):** Weekly paycheck split calculator (`Bills -> Savings -> Spending`), input validation guard, and persistent JSON history log.
* **Later:** Whole-number percentage input (`20` instead of `0.20`), automatic date stamps per week, and cloud hosting for mobile access.
* **Not doing:** Bank account API syncing (unnecessary complexity and privacy risk for her).

---

## 7. Tech Stack & Architecture

### Surface
* **Surface:** Web (Local browser interface served via Flask).
* **Why:** Runs cleanly in a desktop or mobile browser with large, easy-to-read inputs and high-contrast cards, requiring zero app-store installation.

### Stack

| Piece | Choice | Why |
| :--- | :--- | :--- |
| **Front end / interface** | HTML5, CSS3, Vanilla JavaScript (`index.html`, `style.css`, `script.js`) | Wanted to learn how to connect a custom frontend to a Python backend using asynchronous `fetch()` requests |
| **Back end / logic** | Python 3 + Flask (`CareCash1.py`, `app.py`) | Python handles clean financial math and file storage; Flask provides lightweight routes (`/`, `/calculate`, `/history`) |
| **Data** | Local JSON file (`history.json`) | Python's built-in `json` module saves weekly dictionaries permanently without needing a heavy database server |
| **Outside services / APIs** | None | Keeps her financial numbers completely private and self-contained |
| **Hosting / where it runs** | Localhost (`http://127.0.0.1:5000`) via VS Code | Reliable local execution for development and live partner walkthroughs |

### Architecture
```mermaid
sequenceDiagram
    actor Mom as Partner (Browser)
    participant JS as script.js (Frontend)
    participant Flask as app.py (Routes)
    participant Py as CareCash1.py (Logic)
    participant DB as history.json (Storage)

    Mom->>JS: Enters Weekly Pay, Bills, Savings Rate & clicks "Calculate & Save"
    JS->>Flask: POST /calculate (JSON payload)
    Flask->>Py: calculate_budget(pay, bills, rate)
    Py-->>Flask: Returns {"Savings": X, "Spending": Y}
    Flask->>Py: save_week(result)
    Py->>DB: Appends week to history.json
    Flask-->>JS: Returns JSON result
    JS-->>Mom: Displays Savings & Spending and refreshes Past Weeks list
```

---

## 8. Solution Brief (for your partner)
The problem we heard: "I make good money every week, but because my bills, savings, and everyday spending all stay in the same place, it's too easy to lose track and go over my weekly spending limit."
What we're building: CareCash1, a simple weekly paycheck splitter made specifically for your weekly schedule. You type in three numbers—your weekly pay, your weekly bills, and the percentage you want to save—and it instantly tells you how much to put into savings and how much is safe to spend.
How it will help: Saves you from doing mental math every payday, protects your savings before you start spending on gas or groceries, and keeps an automatic list of every week you've saved so you can see your progress.
What you'll need to do: Once a week when you get paid, open the page, type in your paycheck, bills, and savings rate (like 0.20 for 20%), and click Calculate & Save.
What it won't do (yet): It does not connect directly to your bank account or automatically track individual store receipts—you stay in full control of entering your weekly check.




https://github.com/user-attachments/assets/4b2b58de-06fc-4359-879e-6c728ee24957


<img width="1858" height="967" alt="Screenshot 2026-12-08 215321" src="https://github.com/user-attachments/assets/1949b890-ff91-4693-96d3-a1436ecce2ee" />
