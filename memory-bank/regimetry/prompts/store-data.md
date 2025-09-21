# @Store Data

**Purpose:** Save current development state and decisions to memory bank

**Usage:** `@Store Data`

**Workflow:**
1. Identify what needs to be stored (debug state, decisions, progress, etc.)
2. Use "update memory bank" command in agent chat
3. Update relevant memory bank files:
   - `activeContext.md` - Current priorities and decisions
   - `progress.md` - Achievements and status updates
   - `projectbrief.md` - If fundamental changes occurred

**Examples:**
- "Use @Store Data to save current HDBSCAN clustering results and performance metrics"
- "Use @Store Data to document the new AST-GREP search patterns implemented"
- "Use @Store Data to save current embedding quality analysis findings"

**Best Practices:**
- Store after significant milestones or decisions
- Include specific details about what was accomplished
- Reference related files and configurations
- Update both technical details and rationale

**Related Files:**
- `activeContext.md` - Document current focus and decisions
- `progress.md` - Record achievements and metrics
- `.clinerules` - Update if new patterns discovered
