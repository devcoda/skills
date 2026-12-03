<p align="center">
  <img src="./logo.svg" alt="Planform – a questionnaire for your project" width="440">
</p>

<p align="center">
  <b>A skill that turns your project idea into an interactive questionnaire –<br>
  and then translates your answers into decisions, assumptions and follow-up questions.</b>
</p>

<p align="center">
  <img alt="Agent Skill" src="https://img.shields.io/badge/Agent-Skill-4338ca">
  <img alt="Languages" src="https://img.shields.io/badge/Language-DE%20%7C%20EN%20%7C%20more-4338ca">
  <img alt="Offline" src="https://img.shields.io/badge/HTML-offline%2C%20no%20server-157347">
  <img alt="Export" src="https://img.shields.io/badge/Export-JSON%20%7C%20Markdown-5a6272">
</p>

<p align="center">
  <b>English</b> · <a href="./README.de.md">Deutsch</a>
</p>

---

## Contents

- [Contents](#contents)
- [What it's about](#what-its-about)
- [How it works](#how-it-works)
- [How the questions are created](#how-the-questions-are-created)
- [Evaluating answers and follow-up questions](#evaluating-answers-and-follow-up-questions)
- [Installation](#installation)
- [Prompt examples](#prompt-examples)
- [Good to know](#good-to-know)
- [License](#license)

## What it's about

Before a project gets built, dozens of things have to be decided: target audience, scope,
accounts, privacy, costs, operations … Going through these questions one by one in a chat is
tedious.

**Planform** creates a standalone HTML page for this that you fill out in your browser at your
own pace. Every question is tailored to your project, offers answers you can click, explains why
it matters, and often comes with a reasoned recommendation from Claude. You hand the finished
answers back as a JSON file – Claude evaluates them and continues from there.

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="./screenshot-dark.png">
    <img src="./screenshot-light.png" alt="A Planform questionnaire in the browser" width="760">
  </picture>
</p>

## How it works

1) Describe your project in the chat and ask your agent to create a questionnaire with the planform skill.
2) Planform picks suitable topics, writes the questions and builds the page `docs/discovery/fragenkatalog.html`.
3) Open the page in your browser and answer the questions.
4) **Export** your answers and save the file as `docs/discovery/answers.json` (or mention the path in the chat).
5) Optional: Ask your agent to evaluate the answers, spot contradictions and add follow-up questions if needed.
6) Finally, you can have your agent implement the project, or let it create a plan first.

You can repeat steps 3) to 5) as often as you like: the extended questionnaire takes over your
previous answers via import, only the follow-up questions are new.

## How the questions are created

Planform has **no fixed set of questions**. The LLM generates the questions from your
description every time – following fixed rules:

1. **Analyze the description** – What is already settled isn't asked again; it's listed at the
   top of the page as "Already decided". Open, ambiguous or merely assumed points become
   questions. Unverified assumptions ("provider X has an API") are marked as *to be verified*.
2. **Choose topics** – The agent goes through a checklist of possible topic areas and only picks
   those where your project involves real decisions:
   - *Core:* target audience, value and success, scope/MVP, costs, quality and acceptance, design
   - *Software:* accounts and roles, login, data model, search, import/export, integrations,
     workflows, error cases, files, storage, privacy, security, UI, technology, operations,
     analytics, support, launch
   - *Depending on project type:* AI features, mobile app, marketplace, e-commerce, B2B/SaaS,
     internal tools, API/library, game, hardware, website relaunch
   - *Non-software* (event, campaign, research …): stakeholders, schedule, budget, resources,
     risks, approvals
3. **Write the questions** – each with predefined answers, a rationale, a priority and – where
   there is a professionally justifiable default – a recommendation.
4. **Check for gaps** – finally, the agent uses the skill to look specifically for commonly
   forgotten points: What happens on deletion? What does a failure cost? What if an external
   service goes away?

**How many questions?**

| Project | Typical size |
|---|---|
| Small project (tool, landing page, event) | **25–50 questions** |
| Typical software product (web app, mobile app, SaaS) | **60–120 questions** |

Completeness comes from covering the topics, not from filler questions – every question should
force a decision that changes the outcome.

**What this means**

- **Every questionnaire is unique.** Two runs with the same description produce similar, but not
  identical questions.
- **The better the description, the more targeted the questions.** With a brief description
  Planform asks more about the basics; with a detailed one it gets into specifics faster.
- **Only the format is fixed:** the page, the answer format and the checks are always the same.

**Priorities**

| Priority | Meaning |
|---|---|
| 🔴 **MVP-blocking** | Implementation can't sensibly start without an answer – or the decision is expensive to reverse later (data model, login, hosting, jurisdiction). |
| 🟠 **MVP-relevant** | Important, but can be bridged with a reasonable assumption. |
| ⚪ **Later** | Can be clarified after the first release. |

## Evaluating answers and follow-up questions

Give Claude the exported file, for example with
*"I've filled out the questionnaire, please evaluate the answers."* Planform then creates
`docs/discovery/auswertung.md` with:

- **Decisions by topic** – selected options, your own answers, remarks
- **Contradictions** between answers (e.g. "online payment ruled out" *and*
  "online payment with commission")
- **Assumptions** for every deliberately open question – concrete and reasoned
- **Open blocking questions** and **deviations** from Claude's recommendations

If new decisions come up, Planform appends **follow-up questions** to the existing questionnaire.
Existing questions stay unchanged so your previous export can still be imported.

## Installation

**A) With the skills CLI (npx)**

Straight from the GitHub repo, for Claude Code and many other agents:
```bash
npx skills add https://github.com/devcoda/skills --skill planform
```

**or B) From the package file**

`dist/planform.skill` is a ZIP archive containing the folder `planform/`.
Run the commands below in the root folder of the repo.

**Claude Code – for all your projects**
```bash
unzip dist/planform.skill -d ~/.claude/skills/
```

**Claude Code – for a single project** (run in the project folder)
```bash
unzip /path/to/repo/dist/planform.skill -d .claude/skills/
```

**Shared folder for several agents** – install and link:
```bash
unzip dist/planform.skill -d ~/.agents/skills/
ln -s ~/.agents/skills/planform ~/.claude/skills/planform
```

**Claude app / claude.ai** – upload the `.skill` file in the settings under *Skills*.

New sessions pick up the skill automatically. You can call it directly with `/planform`.

## Prompt examples

Planform kicks in as soon as you want a questionnaire or want to clarify things before a project
starts – the word "questionnaire" doesn't have to come up:

**Have a questionnaire created**
> I'd like to have a web app built for our tennis club: court booking, courses and SEPA
> membership fees. Create a questionnaire with everything we need to clarify first.

> Ask me everything you need to know to build my tracker app.

> I'm planning a mobile app with an AI coach. Put together a questionnaire with every question
> I need to answer before building.

**Evaluate the answers, add follow-up questions if needed**
> Here's my answers.json – evaluate it and add follow-up questions.

**Create a plan and build**

> Create a plan based on answers.json and then implement it.

The questionnaire's language follows yours. German and English are built in; the LLM translates
into other languages when needed.

## Good to know

- **Don't enter secrets.** Passwords, API keys or credentials don't belong in the questionnaire –
  the page warns when something looks like one.
- **Answers live in the browser.** They stay on this device and in this browser. To switch
  devices or as a backup: export and import again.
- **Recommendations are suggestions.** Only your click turns them into a decision.
- **Uncertain things are flagged.** Prices, capabilities of external services or legal questions
  are treated by Planform as *to be verified*, not as facts.

## License

[MIT](../../LICENSE)
