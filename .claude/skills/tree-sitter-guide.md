---
name: tree-sitter-guide
description: Comprehensive guide for using tree-sitter MCP tools to analyze, navigate, and understand codebases through structural code analysis
---

# Tree-sitter MCP Tools Guide

This skill provides a comprehensive overview of the tree-sitter MCP tools available in Claude Code. These tools allow you to analyze, navigate, and understand codebases more effectively through structural code analysis.

## Overview of Tree-sitter

Tree-sitter is a parser generator tool and an incremental parsing library that builds concrete syntax trees for source code. It helps with:

- Fast and accurate code analysis
- Structural code understanding
- Code navigation
- Semantic highlighting
- Refactoring support
- Cross-language support

## Available Tools

The MCP server provides the following tree-sitter tools:

### Project Management

| Tool | Description |
|------|-------------|
| `mcp__tree-sitter__configure` | Configure the tree-sitter server |
| `mcp__tree-sitter__register_project_tool` | Register a project directory for analysis |
| `mcp__tree-sitter__list_projects_tool` | List all registered projects |
| `mcp__tree-sitter__remove_project_tool` | Remove a registered project |
| `mcp__tree-sitter__clear_cache` | Clear the parse tree cache |

### Code Exploration

| Tool | Description |
|------|-------------|
| `mcp__tree-sitter__list_languages` | List available language parsers |
| `mcp__tree-sitter__check_language_available` | Check if a specific language is supported |
| `mcp__tree-sitter__list_files` | List files in a project with filtering options |
| `mcp__tree-sitter__get_file` | Get the content of a specific file |
| `mcp__tree-sitter__get_file_metadata` | Get metadata for a file |

### Code Analysis

| Tool | Description |
|------|-------------|
| `mcp__tree-sitter__get_ast` | Get the abstract syntax tree for a file |
| `mcp__tree-sitter__get_node_at_position` | Find the AST node at a specific position |
| `mcp__tree-sitter__find_text` | Search for text patterns in project files |
| `mcp__tree-sitter__run_query` | Run a tree-sitter query on project files |
| `mcp__tree-sitter__get_symbols` | Extract symbols from a file |
| `mcp__tree-sitter__analyze_project` | Analyze the overall project structure |
| `mcp__tree-sitter__get_dependencies` | Find dependencies of a file |
| `mcp__tree-sitter__analyze_complexity` | Analyze code complexity metrics |
| `mcp__tree-sitter__find_similar_code` | Find code similar to a provided snippet |
| `mcp__tree-sitter__find_usage` | Find usages of a symbol |

### Query Management

| Tool | Description |
|------|-------------|
| `mcp__tree-sitter__get_query_template_tool` | Get a predefined query template |
| `mcp__tree-sitter__list_query_templates_tool` | List available query templates |
| `mcp__tree-sitter__build_query` | Build a query from templates or patterns |
| `mcp__tree-sitter__adapt_query` | Adapt a query from one language to another |
| `mcp__tree-sitter__get_node_types` | Get descriptions of common node types |
| `mcp__tree-sitter__diagnose_config` | Diagnose issues with configuration loading |

## Getting Started

### Step 1: Register a Project

Before you can analyze code, you need to register a project with tree-sitter:

```python
# Register a project
mcp__tree-sitter__register_project_tool(
    path="/path/to/project",  # Absolute path to project directory
    name="project_name",      # Optional custom name
    description="Description" # Optional description
)
```

Example:
```python
mcp__tree-sitter__register_project_tool(
    path="/Users/username/projects/my-project",
    name="MyProject",
    description="My awesome project"
)
```

**Note**: You probably already registered the project before. But if you get an error for it not being registered, remember you need to register it first.

### Step 2: Explore Available Languages

Check which languages are supported by tree-sitter:

```python
mcp__tree-sitter__list_languages()
```

Output will include languages like Python, JavaScript, TypeScript, C++, etc.

### Step 3: List Project Files

List files in your registered project:

```python
mcp__tree-sitter__list_files(
    project="MyProject",
    pattern="**/*.py",  # Optional glob pattern
    max_depth=5,        # Optional max directory depth
    extensions=["py"]   # Optional list of file extensions
)
```

## Common Use Cases

### 1. Project Structure Analysis

To get an overview of the project structure:

```python
mcp__tree-sitter__analyze_project(
    project="MyProject",
    scan_depth=3  # Higher depth provides more detailed analysis but is slower
)
```

This returns information about:
- Language distribution
- Directory structure
- File counts
- Key files
- Entry points
- Build files

### 2. Finding Specific Code

To search for patterns in code:

```python
mcp__tree-sitter__find_text(
    project="MyProject",
    pattern="function main\\(",  # Regular expression
    file_pattern="**/*.c",       # Optional file filter
    max_results=20,              # Max results to return
    case_sensitive=False,        # Case sensitivity
    whole_word=False,            # Match whole words only
    use_regex=True               # Use regex pattern matching
)
```

### 3. Getting Symbols from Files

To extract functions, classes, variables, etc. from a file:

```python
mcp__tree-sitter__get_symbols(
    project="MyProject",
    file_path="src/main.py",
    symbol_types=["functions", "classes"]  # Optional filter by symbol types
)
```

### 4. Running Custom Queries

To execute custom tree-sitter queries:

```python
mcp__tree-sitter__run_query(
    project="MyProject",
    query="(function_definition name: (identifier) @function_name)",
    file_path="src/main.py",  # Optional specific file
    language="python",        # Required if file_path not provided
    max_results=50            # Maximum number of results
)
```

### 5. Finding Code Dependencies

To find imports and dependencies of a file:

```python
mcp__tree-sitter__get_dependencies(
    project="MyProject",
    file_path="src/main.py"
)
```

### 6. Analyzing Code Complexity

To analyze code complexity metrics:

```python
mcp__tree-sitter__analyze_complexity(
    project="MyProject",
    file_path="src/main.py"
)
```

## Effective Search Strategies

### 1. Combine Tools for Better Results

For comprehensive code exploration, use a combination of tools:

1. First, use `list_files` to identify relevant files
2. Then, use `find_text` or `run_query` to locate specific code patterns
3. Finally, use `get_symbols` or `get_ast` for deeper analysis of specific files

### 2. Progressive Query Refinement

When searching for code patterns:

1. Start with broad searches
2. Analyze initial results
3. Refine your query based on what you learn
4. Repeat until you find exactly what you need

### 3. Use Tree-sitter's Structured Queries

Tree-sitter queries are more powerful than text searches because they understand code structure:

```python
# Find all class methods that take a 'self' parameter
query = """
(class_definition
  body: (block
    (function_definition
      parameters: (parameters
        (identifier) @param1 (#eq? @param1 "self"))
      name: (identifier) @method_name)))
"""

mcp__tree-sitter__run_query(
    project="MyProject",
    query=query,
    language="python"
)
```

## Best Practices

1. **Start with project registration**: Always register your project first
2. **Use appropriate scan depth**: Higher depth gives more details but is slower
3. **Combine multiple tools**: Use different tools together for better insights
4. **Cache results when appropriate**: Clear cache if you encounter stale results
5. **Use query templates**: Leverage predefined query templates when available
6. **Prefer structural queries**: Use tree-sitter queries over text searches when possible
7. **Analyze specific files first**: For large codebases, focus on key files before analyzing everything

## Common Errors and Solutions

| Error | Solution |
|-------|----------|
| Language not available | Check supported languages with `list_languages` |
| Project not found | Ensure you've registered the project with `register_project_tool` |
| Query syntax errors | Check the query syntax against language grammar |
| File not found | Verify the file path is relative to the project root |
| Performance issues | Reduce scan depth or use more specific file patterns |

## Sequential Thinking with Tree-sitter

When analyzing a codebase, follow these steps:

1. **Register project**: Set up the project for analysis
2. **Understand structure**: Use `analyze_project` to get an overview
3. **Identify key files**: Find entry points, important modules, etc.
4. **Analyze dependencies**: Understand how components relate to each other
5. **Examine specific components**: Dive deeper into areas of interest
6. **Trace usage patterns**: Follow how key functions or classes are used
7. **Synthesize understanding**: Build a comprehensive mental model of the codebase

## Conclusion

The tree-sitter MCP tools provide powerful capabilities for code analysis and understanding. By leveraging these tools, you can quickly navigate, comprehend, and work with large codebases across multiple programming languages.

Remember that tree-sitter analyzes code structure, not runtime behavior, so it's best used in combination with other analysis approaches for complete understanding of complex systems.