# Anti-Average Design

**A Claude Code skill that stops your designs from looking like everyone else's.**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Claude Code](https://img.shields.io/badge/Claude%20Code-Skill-blueviolet)](https://claude.ai/code)
[![Based on](https://img.shields.io/badge/Based%20on-iF%20Design%20Trend%20Report%202026-gold)](https://ifdesign.com)

---

## The Problem

AI tools are making every design look the same.

Figma AI, Midjourney, design templates — they all optimize for the **statistically probable**, not the memorable. The result: websites, brands and interfaces that blend into each other. The iF Design research team calls it the **Age of Average**, and with 10,000+ submissions from 70 countries analyzed for the 2026 report, the data backs it up.

This skill gives Claude Code a permanent design conscience. Every time you work on a website, landing page or brand — it runs a systematic check against the trends that define what will *actually* stand out in 2026 and beyond.

---

## What This Skill Does

When invoked, the skill applies **8 active design principles** derived from the iF Design Trend Report 2026 to your project:

| # | Principle | From |
|---|-----------|------|
| 1 | **Average Check** — flags generic design patterns before they ship | Age of Average |
| 2 | **Intentional Imperfection** — uses roughness, asymmetry and craft as tools | Recoupling Design |
| 3 | **AI as Surrealism** — leverages AI weirdness instead of AI polish | Age of Average |
| 4 | **Curation over Generation** — judgment as the primary design skill | Recoupling Design |
| 5 | **Friction Audit** — questions whether every UX step should be frictionless | Skillization |
| 6 | **Brand Distinctiveness** — moves brand beyond color and logo | Recoupling Design |
| 7 | **Design as Care** — shifts from optimization toward trust and wellbeing | Human Enhancement |
| 8 | **Systems Thinking** — designs flows and journeys, not just screens | All 4 trends |

Plus a **3-column design checklist** you can run on any project before delivery.

---

## The 4 Trend Pairs (TL;DR)

The iF Design Trend Report 2026 identifies four major tensions shaping design right now:

```
Age of Average      ←→  Recoupling Design      (Your most critical one)
Convenience Culture ←→  Skillization
Next Nature         ←→  Human Enhancement
Unfolding Cities    ←→  Urban Villages
```

Innovation lives in the friction between each pair — not by picking a side.

---

## Installation

**1. Download the skill file:**

```bash
curl -O https://raw.githubusercontent.com/dreamland-ai/anti-average-design/main/skill.md
```

**2. Move it to your Claude Code skills directory:**

```bash
# Global (works in all projects)
mv skill.md ~/.claude/skills/if-design-2026.md

# Or project-specific
mv skill.md .claude/skills/if-design-2026.md
```

**3. Invoke it in Claude Code:**

```
/if-design-2026
```

That's it.

---

## Usage

Start any design session with:

```
/if-design-2026

I'm building a landing page for [product/service]. Here's what I have so far: [...]
```

The skill will immediately:
- Run the Average Check on your current direction
- Flag any red-flag patterns (generic SaaS look, vague hero copy, stock photo vibes)
- Suggest specific deviations that create distinctiveness
- Apply the friction audit to your UX flow
- Probe the brand for cultural position beyond logo + color

---

## The Red Flag List

The skill actively watches for these "Age of Average" patterns:

- Sans-serif + gradient hero + rounded cards + minimal icons = generic SaaS look
- Stock photos of diverse people smiling at laptops
- Pastel palette with one "bold" accent color
- Oversized hero text with vague tagline ("Empowering your journey")
- Animations that only fade in — no personality
- Social proof sections with logos floating on white
- Footer with 4 identical gray columns

If your design has 3 or more of these: start over.

---

## Key Insights from the Report

> "AI's very essence is to average out humanity's vast history of ideas and outputs. In doing so, it resets the race of creation. A new contest begins: who can break free, who can stand out?"
>
> — **Naoki Tanaka**, Global CCO, Dentsu Lab

> "What people crave isn't more polish, it's meaning. And meaning lives in culture. The brands that endure will stop shouting from a distance and start showing up where life really happens — inside communities."
>
> — **Christiane Bausback**, Managing Director & Head of Design, N+P Innovation Design

> "Imperfection can move people in ways perfection never will."
>
> — **Naoki Tanaka**, Global CCO, Dentsu Lab

> "Interfaces will become more conversational and contextual, requiring designers to think in systems rather than screens."
>
> — **Niklas Mortensen**, Chief Design Officer, Designit

---

## The One-Sentence Principle

*In a world full of AI-generated average, whoever dares to take a clear position wins — through authenticity, cultural context and deliberate imperfection.*

---

## Who This Is For

- Designers who use Claude Code and want better design decisions baked in
- Web designers tired of landing pages that look like everyone else's
- Brand designers who want to push past "modern and clean"
- Anyone building with AI tools who notices their outputs getting generic

---

## Contributing

Found a pattern that should be in the red flag list? Got a better formulation for one of the principles? PRs welcome.

If this skill improved an actual project, drop a note in Issues. Real-world results are the only metric that matters.

---

## Source

Based on the **iF Design Trend Report 2026** by iF International Forum Design GmbH in collaboration with The Future:Project. The report analyzed 10,000+ submissions from 70 countries for the iF Design Award 2026.

Synthesized and adapted for Claude Code by [**Dreamland AI**](https://github.com/dreamland-ai).

---

## License

MIT — use it, fork it, adapt it. Credit appreciated, not required.
