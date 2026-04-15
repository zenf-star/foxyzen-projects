# Speaker Memo v2 — Claude Code Meetup
## Autonomous Agents: Building an Agent Factory at Aspire
### ~7 minutes total (3–3.5 min you + 3 min demo + 30s close)

---

## SLIDE 1 — AUTONOMOUS AGENTS (~60 seconds)

**What's on screen:** "Autonomous Agents — Building an Agent Factory at Aspire." Headshots of you and Siddhant with names/titles.

**Skeleton:**

- Open casual. "Hey everyone, I'm Zen — Chief of Staff at Aspire. And joining me via a recorded demo is Siddhant, one of our Engineering Managers."
- One line on Aspire: "For those who don't know us — Aspire is an all-in-one finance OS for businesses. Corporate cards, payables, receivables, expense management — the full stack."
- Bridge to the topic: "Today I want to talk about something we've started building that we're really excited about — autonomous agents. Specifically, how we're trying to go from using AI tools to building a system that produces autonomous agents at scale."

**Notes:**
- The title "Autonomous Agents" is broader and stronger than "Project Titan" — it tells the audience what they're about to learn, not just a project codename. Good change.
- Don't over-explain Aspire. One sentence, move on.

---

## SLIDE 2 — THE QUEST FOR ONE-SHOT AGENTS (~90 seconds)

**What's on screen:** "The quest for one-shot agents. Autonomous agents, enforced through agent harnesses." Flow diagram: Slack message → Autonomous agent → Pull request.

**Skeleton:**

- "How many of you have heard of Stripe Minions?" [Optional — pause for hands, gauge the room.]
- "Earlier this year, Stripe revealed that they have autonomous coding agents shipping over 1,300 pull requests a week. An engineer sends a Slack message, walks away, and comes back to a finished PR — no human-written code."
- Point to the diagram: "This is the concept. Human input on the left. A fully autonomous agent in the middle — it searches the codebase, writes the fix, runs the tests, commits the code. And out the other side comes a pull request, ready for human review."
- Introduce harness engineering here — verbally, not on screen: "The key insight — and this is something both Anthropic and OpenAI have been writing about — is that the value isn't just in the AI model. It's in the *harness* you build around it. The guardrails, the context, the governance that lets an agent run autonomously and safely. That's what 'enforced through agent harnesses' means."
- The pivot: "Me and Siddhant read about this, and we asked ourselves — what would it look like for a company our size to build something like this?"

**Notes:**
- This slide now carries more weight since you removed the Stripe stat as its own slide. The diagram does the heavy lifting visually while you narrate the Stripe story verbally. Good pairing.
- The "quest for one-shot agents" framing is strong — it positions this as a journey, not a finished product. That's honest and compelling.
- Harness engineering lives here verbally. The subtitle on screen ("enforced through agent harnesses") seeds the concept, and you expand on it with your voice.

---

## SLIDE 3 — BUILD THE FACTORY (~60 seconds)

**What's on screen:** "Don't just build an agent. Build the factory." Forge diagram with three example agents: Bug fixer, Customer feedback, Daily report.

**Skeleton:**

- "The first instinct is to go build a bug-fixing agent. And that's great — we did that. But one agent doesn't scale."
- Point to Forge: "So we're building something we call Forge. It's an agent factory. The idea is that anyone at Aspire — not just engineers — can use Forge to spin up an agent that's already wrapped in the right harness."
- Walk the examples briefly: "So the bug fixer agent — that's the one Siddhant is about to demo. But we're also thinking about agents that scan all your customer feedback sources and auto-create prioritised backlog tickets. Or an agent that delivers a daily progress report to your leadership team every morning."
- The kicker: "And the '...' at the bottom is the point. We're not building three agents. We're building the system that lets you create any agent your team needs."
- Bridge to demo: "Let me show you what this actually looks like. Siddhant is going to walk you through our first agent built with this approach."

**Notes:**
- The three example agents now span engineering, product, and management — which shows Forge isn't just for devs without you having to say it explicitly.
- Don't spend too long on each example agent. One sentence each, max. The diagram speaks for itself.
- "The '...' is the point" is a good line — use it if it feels natural.

---

## SLIDE 4 — DEMO (~30 seconds of you, then 3 min video)

**What's on screen:** "Demo"

**Skeleton:**

- Frame what they're about to see: "Siddhant is joining us from India via a recorded walkthrough. What you're about to see is the bug fixer agent in action — it picks up an issue, investigates the code, writes a fix, runs tests, and raises a PR. End to end, no human in the loop until review."
- "Let's roll it."

**Notes:**
- The slide is clean — just "Demo." That's all you need. You provide the context verbally.
- Since you removed the closing slide, you'll need to close verbally after the demo ends — see below.

---

## [SIDDHANT'S DEMO — ~3 minutes]

---

## VERBAL CLOSE (no slide — stay on slide 4 or go to black) (~30 seconds)

Since you removed slide 5, you close verbally after the demo. This is actually more natural for a 7-minute talk — ending on a slide can feel stiff, ending with your voice feels confident.

**Skeleton:**

- Come back with energy after the demo: "So — that's what we're building. We're early. A few weeks in. But the bet we're making is simple: the companies that invest in agent infrastructure today — not just tools, but the harness, the factory, the governance — will be the ones that actually get to autonomous engineering."
- "We're building that at Aspire. Thanks everyone."

**Notes:**
- Deliver this from memory, not from a slide. It's 3 sentences. You'll remember it.
- If Q&A follows immediately: "Happy to take questions."

---

## Q&A PREP — LIKELY QUESTIONS

**"What model are you using?"**
→ Claude. The whole stack is Claude-native. That's why we're here.

**"How do you handle hallucinations / safety in a fintech context?"**
→ That's exactly what the harness is for. Agents run in sandboxed environments, all code is human-reviewed before merge, and we're building governance into the factory layer so every agent inherits the same safety baseline.

**"Is this open source?"**
→ [If the repo goes public, this is your moment. If not:] We're evaluating it. Right now it's internal, but we're thinking about it.

**"How is this different from just using Claude Code / Cursor / Copilot?"**
→ Those are attended tools — a human is steering. What we're building is unattended. Fire and forget. The agent gets a task and delivers a PR. The human only shows up at the review gate.

**"What's the hardest part?"**
→ Context. The agent needs to understand your codebase, your conventions, your dependencies. The model is smart enough — the challenge is giving it the right context at the right time. That's what the harness solves.

**"How long did this take to build?"**
→ We're a few weeks in. The first working agent took about 2 weeks. But the factory layer — Forge — is the longer investment.

**"What's the customer feedback agent? Is that built yet?"**
→ That's on our roadmap. The bug fixer is our first — we're proving the pattern before expanding. But the whole point of Forge is that once the factory works, spinning up new agents becomes fast.

---

## LOGISTICS CHECKLIST

- [x] Headshots added to slide 1
- [ ] Confirm with organiser: video embed vs. separate playback
- [ ] Get Siddhant's recording (target: 3 min sharp, max 3.5)
- [ ] Brief Siddhant: demo should show ONE end-to-end flow, not a feature tour
- [ ] Test slides on the venue's display/projector (light slides on LED screens = great; on projectors = check contrast)
- [ ] Arrive early to test A/V
- [ ] Practice the verbal close — no slide to lean on, so rehearse those 3 sentences
