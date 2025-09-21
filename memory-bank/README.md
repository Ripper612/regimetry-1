# Regimetry Memory Bank

This memory bank serves as the central knowledge repository for the Regimetry project, enabling consistent development across sessions and team members.

## Purpose

The Memory Bank system provides:

- **Session Continuity**: Maintain context across development sessions
- **Knowledge Preservation**: Document decisions, patterns, and learnings
- **Team Coordination**: Enable seamless collaboration between developers
- **Quality Assurance**: Ensure consistent standards and practices

## Structure

### Core Files (Always Read First)

1. **`projectbrief.md`** - Core requirements, goals, and success criteria
2. **`productContext.md`** - Problem statement, solution overview, competitive advantages
3. **`systemPatterns.md`** - Architecture patterns, design decisions, data flows
4. **`techContext.md`** - Technical stack, development environment, deployment considerations
5. **`activeContext.md`** - Current focus areas, active tasks, recent decisions
6. **`progress.md`** - Status tracking, roadmap, achievements, and metrics

### Supporting Files

7. **`.clinerules`** - Project-specific rules, preferences, and guidelines
8. **`custom-instructions.md`** - Instructions for AI assistants and developers

## Usage Guidelines

### For AI Assistants

1. **Always read ALL memory bank files** before any task
2. **Follow .clinerules** for project-specific guidance
3. **Update memory bank** after significant changes
4. **Reference context** in all responses and decisions

### For Human Developers

1. **Review memory bank** before major changes
2. **Document decisions** in appropriate files
3. **Update progress** regularly
4. **Maintain consistency** with established patterns

## Key Workflows

### Pre-Task Validation

```
Read ALL Files → Understand Context → Check Rules → Validate Approach
```

### Development Process

```
Plan → Implement → Test → Document → Update Memory Bank
```

### Quality Assurance

```
Code Review → Memory Bank Update → Pattern Validation → Documentation
```

## File Relationships

```
projectbrief.md
    ↓
productContext.md → activeContext.md → progress.md
    ↓              ↗
systemPatterns.md
    ↓
techContext.md
```

## Maintenance

### Regular Updates

- **Daily**: Update activeContext.md for current work
- **Weekly**: Update progress.md with achievements
- **Monthly**: Review and update all files for accuracy

### Quality Checks

- Validate information currency
- Ensure decision documentation
- Check pattern consistency
- Maintain file relationships

## Integration

### MCP Server

This memory bank is integrated with the Memory Bank MCP server for seamless access:

- **Server**: `allpepper-memory-bank`
- **Root**: `C:\cursor\cursor-regimetry\memory-bank`
- **Auto-approve**: Read, write, update, and list operations

### Development Tools

- **Access**: Via MCP tools in Cursor IDE
- **Updates**: Automatic documentation of changes
- **Validation**: Continuous consistency checking

## Best Practices

### Documentation

- **Clear and Concise**: Use bullet points and structured formats
- **Actionable**: Include specific decisions and rationales
- **Current**: Regularly update with new information
- **Comprehensive**: Cover all aspects of decisions and changes

### Decision Recording

- **Context**: Include why decisions were made
- **Alternatives**: Document options considered
- **Impact**: Note effects on project and team
- **Lessons**: Record insights for future reference

### Pattern Maintenance

- **Consistency**: Follow established architectural patterns
- **Evolution**: Update patterns based on new learnings
- **Documentation**: Record pattern changes and rationales
- **Validation**: Ensure patterns serve project goals

## Troubleshooting

### Common Issues

- **Outdated Information**: Regular review and updates
- **Missing Context**: Complete file reading before tasks
- **Inconsistent Patterns**: Pattern validation and alignment
- **Communication Gaps**: Clear documentation and updates

### Resolution Steps

1. **Identify Issue**: Determine specific problem area
2. **Review Memory Bank**: Check relevant files for guidance
3. **Update Documentation**: Record findings and solutions
4. **Validate Changes**: Ensure consistency and completeness

---

## Quick Reference

**Essential Files**: projectbrief.md, productContext.md, systemPatterns.md, techContext.md, activeContext.md, progress.md, .clinerules

**Key Commands**: "follow your custom instructions", "initialize memory bank", "update memory bank"

**Maintenance**: Read all files before tasks, update after changes, validate regularly

This memory bank ensures consistent, high-quality development and seamless collaboration on the Regimetry project.
