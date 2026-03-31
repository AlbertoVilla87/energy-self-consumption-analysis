# Azure DevOps HTML Formatting Conventions

This convention provides guidelines for formatting text in Azure DevOps work item fields when creating or editing work items.

## Overview

Azure DevOps work item fields such as **Description** and **Acceptance Criteria** require HTML formatting. While the Azure DevOps interface may show a rich text editor, the underlying storage and API work with HTML.

## Field-Specific Formatting

### Description Field

The Description field typically contains:
- Purpose and context
- Objectives
- Deliverables
- Additional context or background

**Format Structure:**
```html
<div>Main description paragraph explaining the purpose and context.&nbsp; </div>
<div><br> </div>
<h2>OBJECTIVES </h2>
<div><ul>
<li>First objective&nbsp; </li>
<li>Second objective&nbsp; </li>
<li>Third objective </li>
</ul> </div>
<div><br> </div>
<h2>DELIVERABLES </h2>
<div><ul>
<li>First deliverable&nbsp; </li>
<li>Second deliverable </li>
</ul> </div>
```

### Acceptance Criteria Field

The Acceptance Criteria field (Microsoft.VSTS.Common.AcceptanceCriteria) contains testable criteria for work item completion.

**Format Structure:**
```html
<div><ul>
<li>First acceptance criterion&nbsp; </li>
<li>Second acceptance criterion&nbsp; </li>
<li>Third acceptance criterion </li>
</ul> </div>
```

## HTML Elements and Their Usage

### Block Elements

**`<div>` - Division/Paragraph:**
- Use for paragraph content
- Use for wrapping lists
- Use for spacing between sections

**`<h2>` - Section Headers:**
- Use for major section headers (OBJECTIVES, DELIVERABLES, etc.)
- Always include closing tag
- Azure DevOps typically uses `<h2>` for work item section headers

**`<br>` - Line Breaks:**
- Use within `<div>` tags for spacing between sections
- Format: `<div><br> </div>`

### List Elements

**`<ul>` - Unordered Lists:**
- Use for bullet point lists
- Always wrap in `<div>` tag
- Must include closing `</ul>` tag

**`<li>` - List Items:**
- Use for individual bullet points
- Must be inside `<ul>` or `<ol>` tags
- Add `&nbsp;` (non-breaking space) at the end of each item for proper formatting

## Formatting Rules

### Non-Breaking Spaces

**Always add `&nbsp;` at the end of list items:**

```html
<!-- Correct -->
<li>First item&nbsp; </li>
<li>Second item&nbsp; </li>

<!-- Avoid -->
<li>First item</li>
<li>Second item</li>
```

**Why?** Azure DevOps rendering expects trailing spaces for proper list item formatting.

### Tag Spacing

**Include space before closing tag in standalone tags:**

```html
<!-- Correct -->
<div><br> </div>
<h2>SECTION TITLE </h2>

<!-- Avoid -->
<div><br></div>
<h2>SECTION TITLE</h2>
```

### Nesting Structure

**Proper nesting for lists:**

```html
<div><ul>
<li>Item one&nbsp; </li>
<li>Item two </li>
</ul> </div>
```

**Do not:**
```html
<!-- Incorrect - ul not wrapped in div -->
<ul>
<li>Item one</li>
</ul>

<!-- Incorrect - improper nesting -->
<div>
<li>Item one</li>
</div>
```

## Complete Examples

### Example 1: User Story Description

```html
<div>Implement user authentication system with JWT tokens to secure API endpoints and manage user sessions.&nbsp; </div>
<div><br> </div>
<h2>OBJECTIVES </h2>
<div><ul>
<li>Secure all API endpoints with JWT authentication&nbsp; </li>
<li>Implement token refresh mechanism&nbsp; </li>
<li>Add role-based access control&nbsp; </li>
<li>Ensure secure token storage on client side </li>
</ul> </div>
<div><br> </div>
<h2>DELIVERABLES </h2>
<div><ul>
<li>Authentication middleware for Express.js&nbsp; </li>
<li>Token generation and validation service&nbsp; </li>
<li>Refresh token endpoint&nbsp; </li>
<li>Role permission checking utilities&nbsp; </li>
<li>Updated API documentation with auth requirements </li>
</ul> </div>
```

### Example 2: Acceptance Criteria

```html
<div><ul>
<li>User can log in with valid credentials and receive JWT token&nbsp; </li>
<li>Token expires after 1 hour and requires refresh&nbsp; </li>
<li>Invalid or expired tokens return 401 Unauthorized&nbsp; </li>
<li>Protected endpoints reject requests without valid token&nbsp; </li>
<li>User roles are properly enforced (admin, user, guest)&nbsp; </li>
<li>Token refresh mechanism works without requiring re-login&nbsp; </li>
<li>All authentication endpoints return appropriate error messages </li>
</ul> </div>
```

### Example 3: Technical User Story with Complex Content

```html
<div>Refactor the database access layer to use connection pooling and optimize query performance for high-traffic scenarios.&nbsp; </div>
<div><br> </div>
<h2>OBJECTIVES </h2>
<div><ul>
<li>Reduce database connection overhead by implementing connection pooling&nbsp; </li>
<li>Improve query performance through prepared statements&nbsp; </li>
<li>Add connection health monitoring and automatic recovery&nbsp; </li>
<li>Implement query timeout handling </li>
</ul> </div>
<div><br> </div>
<h2>DELIVERABLES </h2>
<div><ul>
<li>Connection pool configuration with appropriate limits&nbsp; </li>
<li>Refactored data access objects using pooled connections&nbsp; </li>
<li>Prepared statement implementations for frequent queries&nbsp; </li>
<li>Health check endpoint for database connectivity&nbsp; </li>
<li>Performance benchmarks comparing before and after </li>
</ul> </div>
```

## Common Mistakes to Avoid

1. **Using Markdown instead of HTML**
   - Azure DevOps fields need HTML, not Markdown
   - `**bold**` won't work - use `<strong>bold</strong>` if needed

2. **Forgetting trailing `&nbsp;` in list items**
   - Results in improper rendering in Azure DevOps UI

3. **Improper tag nesting**
   - Always close tags in reverse order of opening
   - Keep proper parent-child relationships

4. **Missing `<div>` wrappers**
   - Lists should be wrapped in `<div>` tags
   - Paragraphs should be in `<div>` tags

5. **Inconsistent spacing**
   - Use `<div><br> </div>` for consistent spacing between sections

## Quick Reference Templates

**Basic Description Template:**
```html
<div>[Main description]&nbsp; </div>
<div><br> </div>
<h2>OBJECTIVES </h2>
<div><ul>
<li>[Objective 1]&nbsp; </li>
<li>[Objective 2] </li>
</ul> </div>
<div><br> </div>
<h2>DELIVERABLES </h2>
<div><ul>
<li>[Deliverable 1]&nbsp; </li>
<li>[Deliverable 2] </li>
</ul> </div>
```

**Basic Acceptance Criteria Template:**
```html
<div><ul>
<li>[Criterion 1]&nbsp; </li>
<li>[Criterion 2]&nbsp; </li>
<li>[Criterion 3] </li>
</ul> </div>
```