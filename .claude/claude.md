# Claude Configuration Guidelines

This document provides guidelines for working with the `.claude/` directory structure and its contents.

## Directory Structure

```
.claude/
├── agents/           # Agent definitions (subagent prompts and configurations)
├── conventions/      # Project-specific conventions (context for specific agents)
├── skills/           # Reusable skills (available to all agents globally)
├── mcp_scripts/      # Reusable MCP batch operation scripts
└── claude.md         # This file
```

## Conventions vs Skills

**Key Difference:** Conventions are **opt-in context** for specific agents, while skills are **globally available** to all agents.

### Conventions (`.claude/conventions/`)

**What makes conventions different:**
- **Not automatically loaded** - Agents must be explicitly instructed to read them (in agent description)
- **Context-specific** - Rules that only apply to certain domains or agents
- **Reduce noise** - Keep irrelevant context away from agents that don't need it
- **Domain-focused** - Tied to specific technologies, workflows, or patterns

**When to use conventions:**
- Rules specific to a domain (Azure DevOps, Git workflows, Code style)
- Guidelines that only certain agents should follow
- Patterns that would add noise if available globally to all agents

**Example:** `conventions/azure-devops-conventions.md`
- Only Azure DevOps agents are instructed to read it
- Contains work item conventions, batch operations guidance
- Not relevant to agents working on code implementation or other tasks

### Decision Guide

**Ask yourself:** "Should all agents have access to this information?"
- **Yes** → Create a skill in `.claude/skills/`
- **No** → Create a convention in `.claude/conventions/` and reference it in specific agent descriptions

**Example decisions:**
- Azure DevOps HTML formatting → Convention (only work item creator agent needs this)
- Azure DevOps batch operations with MCP scripts → Convention (only DevOps agents need this)
- Script execution patterns → Skill (any agent might execute scripts)

## MCP Scripts Directory

### Purpose

Store **highly reusable** Python scripts for batch MCP operations that reduce tool call overhead.

### Location and Structure

```
.claude/mcp_scripts/
├── azure-devops/     # Azure DevOps batch operation scripts
│   └── (scripts here)
└── README.md         # Guidelines for scripts
```

### When to Add Scripts

**Only create scripts for highly reusable patterns:**
- Pattern is used frequently across different contexts
- Script accepts flexible parameters via command-line arguments
- Provides significant value over inline script generation

**Default behavior:** Generate and execute scripts inline (on-the-fly) using `python -c "script_content"`

**Create permanent scripts only when:**
1. The pattern is highly reusable across different contexts
2. The script accepts parameterized arguments for flexibility
3. You can provide a concise description of the pattern it solves

### Script Requirements

All scripts must:
1. Accept command-line arguments using `argparse`
2. Provide comprehensive `--help` documentation
3. Include error handling and clear output
4. Be executable (`chmod +x script.py`)
5. Have a shebang line (`#!/usr/bin/env python3`)
6. Have a concise catalog entry in the relevant convention file

### Example Script Structure

```python
#!/usr/bin/env python3
"""
Brief description of what this script does.
"""

import argparse
import asyncio
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

def parse_args():
    parser = argparse.ArgumentParser(
        description="Brief description of the script"
    )
    parser.add_argument(
        "--arg1",
        required=True,
        help="Description of argument 1"
    )
    parser.add_argument(
        "--arg2",
        default="default_value",
        help="Description of argument 2"
    )
    return parser.parse_args()

async def main():
    args = parse_args()

    # MCP server configuration
    server_params = StdioServerParameters(
        command="npx",
        args=["-y", "@azure-devops/mcp@1.2.1", "organization"],
        env={"AZURE_DEVOPS_PROJECT": "ProjectName"}
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            # Your batch operations here
            results = []

            # ... implementation ...

            # Output summary
            print(json.dumps(results, indent=2))
            return results

if __name__ == "__main__":
    asyncio.run(main())
```

### Adding a New Script

1. Create the script in the appropriate subdirectory (e.g., `azure-devops/`)
2. Implement following the requirements above
3. Make it executable: `chmod +x script_name.py`
4. Test thoroughly with different parameters
5. Add a concise catalog entry in the relevant convention file
   - For Azure DevOps: `conventions/azure-devops-conventions.md`
   - Format: `- script_name.py - Brief 1-line description of pattern solved`

### Usage

```bash
# View help
.claude/mcp_scripts/azure-devops/script_name.py --help

# Execute with arguments
.claude/mcp_scripts/azure-devops/script_name.py --arg1 value1 --arg2 value2
```

### Catalog Maintenance

Each convention file maintains a **concise catalog** of available scripts:
- Keep entries to 1-2 lines per script
- Focus on what pattern it solves, not how
- Users read the script itself for detailed usage

**Example catalog entry:**
```markdown
### Reusable Scripts Catalog

**Currently available scripts:**
- `bulk_update_field.py` - Update specific field across multiple work items by ID list
- `create_sprint_hierarchy.py` - Create feature + stories + tasks from JSON specification
```

## Agent Configuration

### Agent Definitions (`.claude/agents/`)

Each agent has:
- **Description:** When to use this agent proactively
- **Tools:** Available tools for the agent
- **Model:** Model selection (inherit, haiku, sonnet, opus)
- **Prompt:** Agent's system prompt and behavior guidelines

### Referencing Conventions in Agents

Agents should explicitly reference conventions they need:

```markdown
## Project Conventions

**IMPORTANT: Read conventions before starting work**

**For Azure DevOps conventions**: Read `conventions/azure-devops-conventions.md` for:
- British English requirements
- Work item hierarchy and types
- **Batch operations with Python scripts**
```

## Best Practices

### When Working in `.claude/`

1. **Understand the structure** - Know whether you're creating a convention, skill, agent, or script
2. **Follow naming conventions** - Use clear, descriptive names
3. **Keep it concise** - Especially for conventions and script catalogs
4. **Update cross-references** - If you add a convention, reference it in relevant agents
5. **Test agents** - Ensure agents can actually read and use the conventions you create

### Maintenance

- Keep conventions up to date as project patterns evolve
- Remove obsolete scripts and update catalogs
- Review agent configurations when conventions change
- Ensure cross-references remain valid

## Philosophy

The `.claude/` directory structure separates:
- **Global knowledge** (skills) from **contextual knowledge** (conventions)
- **Agent behavior** (agents) from **reusable utilities** (scripts)
- **Always-available** from **opt-in** information

This reduces cognitive load and token usage while maintaining flexibility and reusability.

<!-- CODEGRAPH_START -->
## CodeGraph

CodeGraph builds a semantic knowledge graph of codebases for faster, smarter code exploration.

### If `.codegraph/` exists in the project

**Use codegraph tools for faster exploration.** These tools provide instant lookups via the code graph instead of scanning files:

| Tool | Use For |
|------|---------|
| `codegraph_search` | Find symbols by name (functions, classes, types) |
| `codegraph_context` | Get relevant code context for a task |
| `codegraph_callers` | Find what calls a function |
| `codegraph_callees` | Find what a function calls |
| `codegraph_impact` | See what's affected by changing a symbol |
| `codegraph_node` | Get details + source code for a symbol |

**When spawning Explore agents in a codegraph-enabled project:**

Tell the Explore agent to use codegraph tools for faster exploration.

**For quick lookups in the main session:**
- Use `codegraph_search` instead of grep for finding symbols
- Use `codegraph_callers`/`codegraph_callees` to trace code flow
- Use `codegraph_impact` before making changes to see what's affected

### If `.codegraph/` does NOT exist

At the start of a session, ask the user if they'd like to initialize CodeGraph:

"I notice this project doesn't have CodeGraph initialized. Would you like me to run `codegraph init -i` to build a code knowledge graph?"
<!-- CODEGRAPH_END -->
