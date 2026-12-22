# Working with AI

Every repo has an `AGENTS.md` that AI assistants such as Claude Code read before they start. You can ask it to analyse, propose options and make the change, or just to show you where to make it.

## How a conversation usually goes

```mermaid
sequenceDiagram
    participant Y as You
    participant A as AI
    Y->>A: Say what you want (context, how to verify)
    A->>Y: Analysis, options, a recommendation
    A->>Y: Which existing features are affected
    A->>Y: Decides: simple or hard
    alt Simple
        A->>Y: File location, before/after, verify commands (no edit)
        Y->>A: You edit, then ask for a review
    else Hard
        A->>Y: Implements it
    end
    A->>Y: Checks its own work, updates docs
```

## How to ask

A good request covers four things:

1. **What** you want: the result, not the steps
2. **Where**: which screen, file or repo
3. **Done when**: visible on the PC mock? needs a Pi? which test must pass?
4. **Constraints**: for example, do not touch the protocol, no new libraries

### Examples

!!! example "Small change (the AI gives you the location, it does not edit)"
    > On the Home page, swap the first and second quick-launch tiles.

    The AI tells you which lines of which file to change, the code before and after, how to check with `scripts/dev.sh` or `scripts/shot.sh`, and which doc line to update. After you edit, say "please review".

!!! example "New feature (analysis first)"
    > I want a "screen mirroring toggle" button on the PC page. Read the docs and the protocol first, give me options and a recommendation, then start.

    The AI lists the schema, backend, mock, ViewModel and View changes, says which existing features are affected.

!!! example "Debugging (give the symptom, not a conclusion)"
    > After the first Wi-Fi connection succeeds, touch stops working in the settings screen and only the pull-down menu still works. riserbot-os on a Pi 3A+. Rule out causes first and propose hypotheses; do not edit files yet.

    The AI says what it ruled out and why, then lists the steps you need to try on the hardware.

## Phrases that work

| You say | What happens |
|---|---|
| "Give me options and a recommendation first" | Analysis only, no edits |
| "Just do this one" | Skips triage; the AI does it |
| "I'll do this one, give me the location" | For a simple item, the AI walks you through it |
| "Please review" | Checks your change against the rules and style |
| "Stop for now and write the problem down" | Commits progress and records the problem in the docs |

## Before it says "done", have it confirm

You can also just ask:

- Was this verified on the **PC mock** or on a **Pi**? Are the unverified parts listed?
- Is a "stored but not yet effective" setting being called finished?
- Were the matching docs and file-header flowcharts updated? Were new strings translated and `gen-i18n.js` run?
- Were any settings, tokens or passwords put into code or a commit?
- Were the licences of any new library, font or asset checked?

!!! warning "The AI can be wrong"
    - It cannot touch your hardware; verify hardware behaviour yourself.
    - A commit title or the AI saying "done" is not verification.
    - Do not paste tokens, passwords or LAN addresses into the chat.
    - When specs disagree, `riserbot-contracts` and this site win.

## Editing these docs with AI

Docs change in the same change as the code. When you ask an AI to edit docs, name the page, say whether it was verified, and ask it to link to the spec instead of copying it.
