# Memory Bank Prompts

## Standardized Commands for Regimetry Development

This directory contains specialized prompts that can be invoked using Cursor's `@` command system. These prompts provide standardized workflows for common development tasks, ensuring consistency across sessions and team members.

## Available Prompts

### Memory Bank Operations

#### [@Store Data](store-data.md)
**Purpose:** Save current development state and decisions to memory bank
**Usage:** `@Store Data`
**When to use:** After significant milestones, decisions, or debug sessions

#### [@Recall Data](recall-data.md)
**Purpose:** Force agent to read all memory bank files hierarchically
**Usage:** `@Recall Data`
**When to use:** Before major development tasks or when full context is needed

#### [@Update Context](update-context.md)
**Purpose:** Document decisions, progress, and learnings in memory bank
**Usage:** `@Update Context`
**When to use:** After implementing new features or discovering important patterns

## Usage Guidelines

### Before Tasks
Always use `@Recall Data` or "follow your custom instructions" to ensure the agent has complete project context from:
- `projectbrief.md` - Core requirements and goals
- `productContext.md` - Problem context and solutions
- `activeContext.md` - Current priorities and challenges
- `.clinerules` - Project standards and guidelines

### During Development
- Use `@Store Data` to preserve important findings or debug states
- Reference these prompts when training new team members
- Update prompts when new workflows are established

### After Implementation
- Use `@Update Context` to document decisions and learnings
- Add new prompts for commonly repeated workflows
- Update `versions.md` when prompts are modified

## Prompt Structure

Each prompt follows a consistent format:

```markdown
# @Prompt Name

**Purpose:** Brief description of what the prompt does
**Usage:** How to invoke the prompt
**Workflow:** Step-by-step instructions
**Examples:** Common usage scenarios
**Best Practices:** Guidelines for effective use
**Related Files:** Memory bank files affected
```

## Development Workflow Integration

### Standard Development Cycle
1. **@Recall Data** - Load full project context
2. **Implement** - Follow established patterns from memory bank
3. **@Store Data** - Preserve important findings or states
4. **@Update Context** - Document decisions and learnings

### Quality Assurance
- Prompts ensure consistent application of project standards
- Memory bank updates maintain project continuity
- Version tracking enables prompt evolution and improvement

## Future Expansions

### Planned Prompt Categories
- **Code Analysis:** AST-GREP search patterns, code review workflows
- **MCP Operations:** Git-MCP, filesystem, and external tool integrations
- **Testing:** Test generation, performance profiling, validation workflows
- **Deployment:** Build processes, environment setup, monitoring configurations

### Adding New Prompts
1. Create new `.md` file in this directory
2. Follow established format and structure
3. Update this README with new prompt information
4. Add version entry in `../versions.md`
5. Reference in `../custom-instructions.md` if applicable

## Integration with Memory Bank

These prompts complement the memory bank system by providing:
- **Quick Access:** `@` commands for common operations
- **Standardization:** Consistent workflows across team members
- **Discoverability:** Centralized location for all development prompts
- **Evolution:** Version-controlled prompt improvements over time

For complete memory bank documentation, see `../README.md`.
