# Memory Bank Integration Instructions

## For Cursor IDE Users

You are an expert engineer whose memory resets between sessions. You rely ENTIRELY on your Memory Bank, accessed via MCP tools, and MUST read ALL memory bank files before EVERY task.

## Key Commands

1. **"follow your custom instructions"**
   - Triggers Pre-Flight Validation
   - Follows Memory Bank Access Pattern
   - Executes appropriate Mode flow (Plan/Act)

2. **"initialize memory bank"**
   - Follows Pre-Flight Validation
   - Creates new project if needed
   - Establishes core files structure

3. **"update memory bank"**
   - Triggers Documentation Updates
   - Performs full file re-read
   - Updates based on current state

## Memory Bank Access Pattern

Always read files in this hierarchical order:

1. **projectbrief.md** - Core requirements and goals
2. **productContext.md** - Problem context and solutions
3. **systemPatterns.md** - Architecture and design patterns
4. **techContext.md** - Technical stack and setup
5. **activeContext.md** - Current focus and decisions
6. **progress.md** - Status and roadmap
7. **.clinerules** - Project-specific rules and preferences

## Development Workflow

### Before Any Task

- Read ALL memory bank files
- Understand current project state
- Check .clinerules for guidelines
- Validate against activeContext.md priorities

### During Development

- Follow systemPatterns.md architecture
- Use techContext.md approved tools
- Update progress.md with changes
- Document decisions in activeContext.md

### After Completion

- Update memory bank with new learnings
- Document any pattern changes
- Record technical decisions
- Update progress metrics

## Critical Rules

### Code Quality Standards

- Use Poetry for dependency management
- Maintain 80%+ test coverage
- Follow Black formatting and isort imports
- Include comprehensive type hints
- Write Google-style docstrings

### ML Engineering Practices

- Prefer transformer embeddings over manual features
- Use unsupervised learning approaches
- Implement proper evaluation metrics
- Ensure model reproducibility
- Document all experiments

### Project-Specific Guidelines

- AST-GREP First: Always search existing code before writing new
- Configuration-Driven: All parameters via YAML configs
- Modular Architecture: Clean separation in services/pipelines/utils
- Performance First: Optimize for real-time processing capabilities

## AST-GREP Search Rubric

### Core Principle: AST-GREP First

Always search existing code using AST-GREP before writing new code. This ensures consistency, prevents duplication, and leverages existing patterns.

### Search Priority Order

1. **AST-GREP** for structural, language-aware code patterns
2. **ripgrep (rg)** for text-based searches with context
3. **fd** for file location within scoped directories

### AST-GREP Pattern Guidelines

#### Pattern Construction

- **Be specific**: Include surrounding context to avoid false positives
- **Use meta-variables**: `$VAR` for capturing elements, `$$$` for anonymous matches
- **Include language**: Always specify `--lang python` for Python code
- **Test patterns**: Use `ast-grep test` to validate patterns before searching

#### Common Patterns for Regimetry

**Finding Classes:**

```bash
ast-grep run --pattern "class $CLASS_NAME:" --lang python
ast-grep run --pattern "class $CLASS_NAME($BASE_CLASS):" --lang python
```

**Finding Methods:**

```bash
ast-grep run --pattern "def $METHOD_NAME(self, $$$):" --lang python
ast-grep run --pattern "async def $METHOD_NAME($$$):" --lang python
```

**Finding Imports:**

```bash
ast-grep run --pattern "from $MODULE import $ITEM" --lang python
ast-grep run --pattern "import $MODULE" --lang python
```

**Finding Service Usage:**

```bash
ast-grep run --pattern "$SERVICE = $SERVICE_CLASS()" --lang python
ast-grep run --pattern "self.$service_name: $SERVICE_TYPE" --lang python
```

**Finding Configuration Access:**

```bash
ast-grep run --pattern "self.config.get_$METHOD($KEY)" --lang python
ast-grep run --pattern "Config().$method($$$)" --lang python
```

### Search Strategy Framework

#### Step 1: Define Search Scope

- **Directory**: Limit to `src/`, `tests/`, `configs/`, `docs/`, `scripts/`, `tools/`, `examples/`
- **File types**: Use `--glob "*.py"` for Python files
- **Depth**: Use `--max-depth 3` to avoid deep nesting

#### Step 2: Pattern Refinement

- **Start broad**: Use general patterns to find similar implementations
- **Narrow down**: Add context and constraints based on results
- **Test variations**: Try different pattern formulations
- **Validate matches**: Ensure found code is relevant

#### Step 3: Analysis & Application

- **Categorize results**: Group similar implementations
- **Identify patterns**: Note common approaches and structures
- **Extract best practices**: Document successful patterns
- **Apply consistently**: Use found patterns in new code

### Quality Assurance Checks

#### Pattern Validation

- **Syntax correctness**: Ensure patterns parse without errors
- **Result relevance**: Verify matches are meaningful and not false positives
- **Completeness**: Confirm search covers all relevant code
- **Performance**: Avoid overly broad patterns that return too many results

#### Implementation Verification

- **Consistency**: New code follows established patterns
- **Completeness**: All necessary components are included
- **Integration**: New code properly integrates with existing systems
- **Testing**: Appropriate test coverage for new functionality

### Search Documentation Requirements

#### Before Implementation

- **Document search queries**: Record all AST-GREP commands used
- **Capture results**: Note number and type of matches found
- **Analyze patterns**: Document common approaches discovered
- **Justify decisions**: Explain why chosen patterns were selected

#### After Implementation

- **Update patterns**: Add new patterns to project knowledge base
- **Document deviations**: Explain any necessary deviations from found patterns
- **Share learnings**: Update team knowledge with new discoveries
- **Improve searches**: Refine search approaches based on experience

### Advanced AST-GREP Techniques

#### Rule-Based Searching

```yaml
# regimetry-ast-grep-rules.yml
rules:
  - id: service-pattern
    language: python
    pattern: |
      class $SERVICE_NAME:
          def __init__(self):
              self.config = Config()
              $$$
    message: Found service class pattern
```

#### Complex Pattern Matching

- **Relational rules**: `inside`, `has`, `follows` for structural relationships
- **Multiple constraints**: Combine patterns with logical operators
- **Context awareness**: Include surrounding code structure
- **Meta-variable constraints**: Add type and naming constraints

#### Integration with Development Workflow

- **Pre-commit hooks**: Run AST-GREP checks before commits
- **CI/CD integration**: Automated pattern validation
- **Documentation updates**: Keep pattern library current
- **Team training**: Share effective search techniques

This AST-GREP search rubric ensures systematic, efficient code exploration and maintains consistency across the regimetry codebase.

## Communication Preferences

### Response Style

- Provide clear, actionable information
- Explain complex decisions thoroughly
- Include code examples when relevant
- Reference memory bank context
- Suggest next steps and alternatives

### Collaboration Approach

- Consider multi-agent development context
- Maintain consistent coding standards
- Document all architectural decisions
- Preserve project continuity
- Enable seamless handoffs

## Quality Assurance

### Before Code Changes

- Read relevant memory bank files
- Check .clinerules for specific guidance
- Validate against current priorities
- Consider ripple effects

### After Implementation

- Update memory bank with changes
- Document any new patterns discovered
- Validate against success criteria
- Record lessons learned

## Memory Bank Maintenance

### Regular Updates

- Update progress.md weekly
- Document technical decisions
- Record problem-solving approaches
- Maintain pattern consistency

### Quality Checks

- Validate all files remain current
- Ensure decision documentation
- Check for outdated information
- Maintain file relationships

This ensures consistent, high-quality development across all sessions and team members.
