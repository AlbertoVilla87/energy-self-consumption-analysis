# MCP Batch Operations Conventions

This convention provides guidelines for using Python scripts to batch MCP operations, reducing tool call overhead and cost.

## When to Use Batch Operations

**Use Python scripts for batch operations when you need to perform more than 2-3 sequential MCP tool calls.**

**Do NOT use for:**
- Single operations (use direct MCP tools)
- One-time queries or reads
- Operations requiring user confirmation between each step

## Cost Reduction

Batch scripts significantly reduce tool call overhead:
- **Without batch**: 10 operations = 10 tool calls
- **With batch**: 10 operations = 2 tool calls (generate script + execute)
- **Cost reduction**: ~80% for batch operations

## Script Execution Strategy

### Default Behavior: Execute Inline (On-the-Fly)

- Generate the script content in your response
- Execute immediately with `python -c "script_content"`
- Do NOT create temporary files unless absolutely necessary

### When to Create Reusable Scripts

Only create a permanent script file in `.claude/mcp_scripts/<domain>/` when:
1. The pattern is highly reusable across different contexts
2. The script accepts parameterized arguments for flexibility
3. You can provide a concise description of the pattern it solves

### Reusable Script Requirements

- Must accept command-line arguments (use `argparse`)
- Must be well-documented with `--help` support
- Add entry to domain-specific convention's "Reusable Scripts Catalog"
- Keep catalog entries concise (1-2 lines per script)

## Python Script Template

```python
#!/usr/bin/env python3
"""
Batch MCP operations script
Generated for efficient multi-operation execution
"""

import asyncio
import json
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

# MCP Server configuration (customize for your MCP server)
MCP_SERVER_CONFIG = {
    "command": "npx",
    "args": [
        "-y",
        "@example/mcp@1.0.0",
        "organization"
    ],
    "env": {
        "PROJECT": "ProjectName"
    }
}

async def main():
    """Main execution function"""
    server_params = StdioServerParameters(
        command=MCP_SERVER_CONFIG["command"],
        args=MCP_SERVER_CONFIG["args"],
        env=MCP_SERVER_CONFIG["env"]
    )

    async with stdio_client(server_params) as (read, write):
        async with ClientSession(read, write) as session:
            await session.initialize()

            results = []

            # Your batch operations here
            items = [1, 2, 3]  # Example: list of items to process

            for item in items:
                try:
                    result = await session.call_tool(
                        "mcp__tool_name",
                        arguments={
                            "param": item
                        }
                    )
                    results.append({
                        "item": item,
                        "status": "success",
                        "result": result
                    })
                    print(f"✅ Processed item {item}")

                except Exception as e:
                    results.append({
                        "item": item,
                        "status": "error",
                        "error": str(e)
                    })
                    print(f"❌ Failed item {item}: {e}")

            # Output summary
            print("\n" + "="*50)
            print("BATCH OPERATION SUMMARY")
            print("="*50)
            success_count = sum(1 for r in results if r["status"] == "success")
            error_count = sum(1 for r in results if r["status"] == "error")
            print(f"✅ Successful: {success_count}")
            print(f"❌ Failed: {error_count}")
            print(f"📊 Total: {len(results)}")
            print(json.dumps(results, indent=2))

            return results

if __name__ == "__main__":
    asyncio.run(main())
```

## Error Handling Best Practices

1. **Individual Try-Catch**: Wrap each operation to prevent one failure from stopping the batch
2. **Validation**: Check inputs before making API calls
3. **Detailed Reporting**: Provide comprehensive success/failure counts and details
4. **Continue on Error**: Always continue processing remaining items after an error

## Script Execution

```bash
# For inline scripts (default)
python -c "
import asyncio
# ... script content ...
asyncio.run(main())
"

# For reusable scripts
.claude/mcp_scripts/<domain>/script_name.py --arg1 value1 --arg2 value2
```

## Reusable Scripts Management

### Directory Structure

```
.claude/mcp_scripts/
├── <domain-1>/          # e.g., azure-devops/
│   ├── script1.py
│   └── script2.py
├── <domain-2>/
│   └── script.py
```

### Adding a New Reusable Script

1. Create the script in `.claude/mcp_scripts/<domain>/`
2. Implement with `argparse` for arguments
3. Add `--help` documentation
4. Make it executable: `chmod +x script_name.py`
5. Test thoroughly with different parameters
6. Add a concise catalog entry in the domain's convention file (1-2 lines)

### Catalog Entry Format

In the domain-specific convention file (e.g., `azure-devops-conventions.md`):

```markdown
### Reusable Scripts Catalog

**Currently available scripts:**
- `script_name.py` - Brief 1-line description of pattern solved
```

## Domain-Specific Implementation

Each domain (Azure DevOps, GitHub, Jira, etc.) should:
1. Reference this convention in their domain-specific convention file
2. Provide domain-specific MCP server configuration
3. Include domain-specific batch operation patterns
4. Maintain their own reusable scripts catalog
5. List available MCP tools for their domain

## Benefits

- **Reduced Cost**: ~80% reduction in tool calls for batch operations
- **Better Performance**: Faster execution with fewer round trips
- **Cleaner Code**: Reusable patterns for common operations
- **Error Resilience**: Continue processing despite individual failures
- **Detailed Reporting**: Comprehensive success/failure tracking