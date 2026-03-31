---
description: Generate a well-formatted git commit message based on staged changes
---

Use the Task tool to launch the git-commit-generator agent to analyze the current git changes and generate a commit message following the project's git conventions.

The agent will:
1. Check the current branch and verify it's not `dev`
2. Validate branch naming convention
3. Analyze staged changes (or stage all changes if none are staged)
4. Review recent commit history for context
5. Generate a commit message with appropriate emoji and format

Pass the following prompt to the git-commit-generator agent:

"Generate a commit message for the current changes. Follow the git conventions defined in conventions/git-conventions.md. Do NOT generate a PR description - only provide the commit message."

**CRITICAL**: After the agent completes, you MUST present the output to the user EXACTLY as the agent provided it, preserving all markdown formatting, code blocks, and structure. DO NOT reformat, rephrase, or modify the agent's output in any way. Simply copy and paste the entire response from the agent directly to the user.