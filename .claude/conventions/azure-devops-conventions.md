# Azure DevOps Conventions

This document defines the conventions for working with Azure DevOps work items in this project.

## Language Requirements

**All work item text, including titles, must be written in British English regardless of conversation language.**

This ensures consistency across all project documentation and work items.

## Default Field Values

Unless explicitly stated otherwise, all work items must be created with:

- **Area Path**: `GenAI-CoverageCheck\Development`
- **Iteration Path**: `GenAI-CoverageCheck` (the backlog)

These defaults ensure work items are properly categorized and not automatically placed in specific sprints until ready.

## Sprint sizing
We work under an agile paradigm. Whenever this document talks about sprints, we should know a sprint is comprised of two weeks, for sizing purposes. 

## Work Item Hierarchy

The project follows this work item structure:

```
Epics
  └── Features
        ├── User Stories
        ├── Technical User Stories
        └── Bugs
```

### Work Item Types

**Epic:**
- High-level initiatives that contain multiple features
- Strategic goals that span multiple sprints or releases

**Feature:**
- Contains User Stories, Technical User Stories, and Bugs
- Represents a significant piece of functionality
- Delivers measurable business value

**User Story:**
- Delivers features defined by business requirements
- Must be tested by QA Team
- User-facing functionality
- Follows acceptance criteria format

**Technical User Story:**
- Delivers features defined by the technical team
- No visible result for business users
- QA team does not test these
- Use for: infrastructure, refactoring, documentation, technical preparation tasks

**Bug:**
- Defines a detected bug to be solved
- May or may not require QA testing
- Can be standalone or linked to parent Features

## Title Format for Work Items

### User Stories and Technical User Stories

Include indicators in the format: `[BU][FEATURE][INDEX]` where:

- **BU**: Business Unit acronym (omit if global impact)
- **FEATURE**: Feature acronym
- **INDEX**: Sequential number starting from [1] within each feature (required)

**Examples:**
- `[ES][AUTH][1] Implement JWT token validation`
- `[AUTH][2] Add password reset functionality`
- `[EXPORT][1] Create CSV export endpoint`

**Guidelines:**
- For existing features: Read current work item titles to match the established format and continue numbering
- For new features: Create appropriate, clear acronyms
- Keep acronyms short (2-5 letters)
- Use consistent acronyms across related work items

### Bugs

**Format**: Descriptive title without index number

**Examples:**
- `[ES][AUTH] Login fails with special characters in password`
- `[EXPORT] CSV export produces malformed UTF-8`

## Work Item Sizing

**User Stories and Technical User Stories should:**
- Have small scope to allow multiple completions per developer per sprint
- Focus on single deliverable outcome
- Leave implementation sub-tasks to developer discretion
- Be completable within a few days

**Avoid:**
- Stories that take entire sprint to complete
- Stories that bundle multiple unrelated features
- Stories with extensive sub-task breakdowns

## Field Structure Requirements

### Title
Clear, concise description with appropriate indicators

### Description
- Clear purpose and context in British English
- Use Azure DevOps HTML formatting (see azure-devops-formatting skill for details)
- Include OBJECTIVES and DELIVERABLES sections
- Provide sufficient context for implementation

### Acceptance Criteria
- Use the dedicated "Acceptance Criteria" field (Microsoft.VSTS.Common.AcceptanceCriteria)
- Must be testable and verifiable
- Cover functional and non-functional aspects
- Use HTML formatting with `<ul><li>` tags
- Each criterion should be specific and measurable

## Batch Operations with Python Scripts

You must read the `.claude/conventions/mcp-batch-operations.md` before starting to work.

### Reusable Scripts Catalog

This section lists reusable batch scripts stored in `.claude/mcp_scripts/azure-devops/`. Each script accepts command-line arguments for flexibility.

**Currently available scripts:**
- None yet. Create scripts following the guidelines above when highly reusable patterns emerge.
