---
description: Generate a commit message AND a PR description based on staged changes
---

Use the Task tool to launch the git-commit-generator agent to analyze the current git changes and generate both a commit message and a PR description following the project's git conventions.

The agent will:
1. Check the current branch and verify it's not `dev`
2. Validate branch naming convention
3. Analyze staged changes (or stage all changes if none are staged)
4. Review recent commit history for context
5. Generate a commit message with appropriate emoji and format
6. Generate a complete PR description with all required sections

Pass the following prompt to the git-commit-generator agent:

"Generate a commit message for the current changes AND a PR description. Follow the git conventions defined in conventions/git-conventions.md. The PR description should include all required sections: PR Title, Problem/Motivation, Risk/Impact, Solution/Changes, and optional sections as appropriate."

**CRITICAL**: After the agent completes, you MUST present the output to the user EXACTLY as the agent provided it, preserving all markdown formatting, code blocks, and structure. DO NOT reformat, rephrase, or modify the agent's output in any way. Simply copy and paste the entire response from the agent directly to the user.