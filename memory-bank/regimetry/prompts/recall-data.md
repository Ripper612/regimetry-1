# @Recall Data

**Purpose:** Force agent to read all memory bank files hierarchically for full context

**Usage:** `@Recall Data`

**Workflow:**
1. Use "follow your custom instructions" command to trigger pre-flight validation
2. Agent reads files in hierarchical order:
   - `projectbrief.md` - Core requirements and goals
   - `productContext.md` - Problem context and solutions
   - `systemPatterns.md` - Architecture and design patterns
   - `techContext.md` - Technical stack and setup
   - `activeContext.md` - Current focus and decisions
   - `progress.md` - Status and roadmap
   - `.clinerules` - Project-specific rules and preferences

**Examples:**
- "Use @Recall Data for comprehensive context on regime detection implementation"
- "Use @Recall Data before implementing new clustering algorithms"
- "Use @Recall Data to understand current project priorities and constraints"

**Best Practices:**
- Use before major development tasks or decisions
- Ensures agent has complete project understanding
- Follows established memory bank access patterns
- Validates against current development standards

**Context Provided:**
- Project goals and success criteria
- Current technical architecture and patterns
- Active development priorities and challenges
- Quality standards and coding guidelines
- Recent achievements and roadmap status
