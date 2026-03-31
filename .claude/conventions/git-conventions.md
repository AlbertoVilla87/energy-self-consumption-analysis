# Git Conventions

This document defines the git workflow conventions for this project, including branch naming, commit messages, and pull request descriptions.

## Branch Naming Convention

Development branches must always adhere to the following structure:

```
[product_name]/[action_type]/[item_id]/[your_branch_name]
```

**Components:**
1. **product_name**: Usually corresponds to one of the folders on the root of the project
2. **action_type**: One of:
   - `ft` (feature)
   - `fx` (bugfix)
   - `rf` (refactor)
   - `rs` (research)
3. **item_id**: Azure DevOps work item ID (e.g., `983929`)
4. **your_branch_name**: A descriptive name that helps understand the scope of changes

**Examples:**
- `coverage_check/ft/983929/add-metrics-export`
- `engine/fx/984123/fix-authentication-bug`
- `shared/rf/985456/refactor-logging`

## Commit Message Format

Commit messages follow this structure:

```
[emoji] [action] #[item_id]: brief description

Optional: Second sentence highlighting first major change area.
Optional: Third sentence highlighting second major change area.
```

### Components

1. **Emoji**: Used to automatically increment version number based on SemVer rules
2. **Action**: Single-word verb in present tense (e.g., "Fixes", "Adds", "Updates", "Refactors")
3. **Item ID**: Azure DevOps work item ID with `#` prefix (e.g., `#983929`)
4. **Brief description**: Concise message in English explaining what was done
5. **Additional highlights**: For commits with many changes, use 2-3 sentences to summarize key change areas

### Version Increment Rules

| Increment | Emojis | Description |
|-----------|--------|-------------|
| **Major** | 💥 | Introduce breaking changes |
| **Minor** | ✨ Introduce new features<br/>🏗️ Make architectural changes<br/>♻️ Refactor code<br/>⚡️ Improve performance<br/>👽️ Update code due to external API changes | Feature additions and improvements |
| **Patch** | 🚑️ Critical hotfix<br/>🔒️ Fix security issues<br/>🐛 Fix a bug<br/>🥅 Catch errors<br/>🔐 Add or update secrets<br/>📌 Pin dependencies to specific versions<br/>🔧 Add or update configuration files<br/>🌐 Internationalization and localization<br/>💬 Add or update text and literals<br/>📝 Add or update documentation | Bug fixes and minor updates |

### Commit Message Examples

**Simple changes (single line):**
- `🐛 Fixes #983929: Docker registry authentication using managed identity`
- `🔧 Updates #983929: Pipeline configuration to use environment placeholders`

**Complex changes (multiple highlights):**
```
✨ Adds #983929: KeyVault secret retrieval optimization for webapp deployment

Implements caching mechanism to reduce API calls by 60%.
Adds retry logic and improved error handling for transient failures.
```

```
♻️ Refactors #983929: Consolidates KeyVault variable handling in deployment pipeline

Moves duplicate logic into shared utility functions across three modules.
Improves error messages and adds comprehensive logging for debugging.
```

## Pull Request Description Layout

| Section | Required? | What to fill in | Example |
|---------|-----------|-----------------|---------|
| **PR Title** | **Required** | Short, imperative sentence that finishes "This PR includes…" | `Removed duplicates` |
| **Problem / Motivation** | **Required** | 2-3 sentences on *why* this change is needed; include any user pain or bug reference | "Payments occasionally fail due to transient 5xx errors, causing lost orders…" |
| **Risk / Impact** | **Required** | Describe runtime risks, migrations, or rollout quirks | "Touches payment flow—high blast radius. Roll out behind `retry_v2` feature flag." |
| **Solution / Changes** | **Required** | Bullet list of what was added, changed, or removed. Scope to this PR only | • Introduce exponential back-off<br>• Refactor `PaymentClient` constructor<br>• Add fail-safe metrics |
| **Out-of-Scope** | Optional | Call out related work *not* tackled here. Signals focus and future follow-ups | "Does **not** cover PayPal gateway—will follow in PAY-124." |
| **How to Test / Reproduce** | Optional | Step-by-step manual instructions or command line. Mention how to run automated tests | 1. `make test` → all green<br>2. Run `scripts/retry_demo.sh` and observe 3 retries in logs |
| **Screenshots / Logs** | Optional | Visual diff, GIF, or log snippet that proves the fix/feature works | |

### PR Description Guidelines

- Keep sections succinct and easy to read
- Provide detailed explanations only for critical or complex parts
- Focus on the "what" and "why", not extensive technical "how" details
- Use bullet points for clarity
- Include specific examples where helpful
