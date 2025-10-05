<!--
Sync Impact Report for Constitution v1.0.0
==========================================
Version change: N/A → 1.0.0 (initial creation)
Modified principles: None (new constitution)
Added sections: 4 core principles (Code Quality Standards, Testing Standards, User Experience Consistency, Performance Requirements)
Removed sections: None
Templates requiring updates: None (initial creation)
Follow-up TODOs: None - all placeholders resolved
-->

# Regimetry Project Constitution

**Version:** 1.0.0
**Ratified:** 2025-10-05
**Last Amended:** 2025-10-05

## Preamble

This constitution establishes the fundamental principles and governance framework for the Regimetry project—an unsupervised regime detection system for financial time series using advanced transformer embeddings and clustering algorithms. All contributors, maintainers, and automated agents MUST adhere to these principles to ensure consistent, high-quality development and delivery.

## Core Principles

### Principle 1: Code Quality Standards

**Code Quality Excellence**

All code MUST meet professional standards of readability, maintainability, and correctness. Implementation MUST follow established patterns, use appropriate type hints, and include comprehensive documentation.

**Rationale:** High code quality ensures long-term maintainability, reduces technical debt, and enables efficient collaboration across the development team. In financial ML applications, code quality directly impacts system reliability and trustworthiness.

**Requirements:**
- MUST use Black formatter with 88-character line limits
- MUST implement comprehensive type hints (PEP 484) for all public interfaces
- MUST maintain clear separation of concerns and modular architecture
- MUST follow PEP 8 style guidelines
- MUST provide Google-style docstrings for all public functions and classes
- MUST use meaningful variable names that reflect domain concepts (e.g., `regime_labels`, `embedding_vectors`)
- SHOULD refactor code when cyclomatic complexity exceeds 10

### Principle 2: Testing Standards

**Comprehensive Testing Coverage**

All features MUST be thoroughly tested with automated unit tests, integration tests, and validation of core functionality. Testing MUST be part of the development workflow, not an afterthought.

**Rationale:** Rigorous testing prevents regressions, validates correctness, and provides confidence in system behavior across different scenarios. For financial applications, testing is critical to ensure accuracy and reliability of regime detection.

**Requirements:**
- MUST maintain ≥80% code coverage across all modules
- MUST implement property-based testing for critical algorithms (clustering, embeddings)
- MUST create integration tests for complete pipeline workflows
- MUST validate numerical accuracy for ML components (tolerance thresholds documented)
- MUST run tests in CI/CD pipeline before any merge to main branch
- MUST test edge cases: empty datasets, single-regime data, extreme values
- SHOULD use fixtures for reproducible test data
- SHOULD implement performance regression tests for core algorithms

### Principle 3: User Experience Consistency

**Consistent User Experience**

All interfaces, APIs, and outputs MUST provide consistent, predictable behavior that meets user expectations and maintains backwards compatibility where possible.

**Rationale:** Consistent user experience builds trust, reduces learning overhead, and enables reliable integration with external trading systems. Financial users require predictable, stable interfaces for production deployment.

**Requirements:**
- MUST maintain stable public APIs with semantic versioning (MAJOR.MINOR.PATCH)
- MUST provide consistent error messages with actionable guidance
- MUST use structured logging formats (JSON) for operational monitoring
- MUST ensure dashboard interfaces follow established design patterns
- MUST validate output formats across different execution environments (Windows/Linux)
- MUST document all breaking changes with migration paths
- MUST provide deprecation warnings at least one minor version before removal
- SHOULD maintain CLI command consistency across versions
- SHOULD provide clear progress indicators for long-running operations

### Principle 4: Performance Requirements

**Performance Excellence**

The system MUST deliver efficient processing capabilities while maintaining accuracy and reliability under various load conditions. Performance is not optional—it is a core feature.

**Rationale:** Performance is critical for financial applications where timely processing directly impacts trading decisions and system usability. Slow regime detection reduces practical utility.

**Requirements:**
- MUST process 1M+ data points in <30 seconds for core algorithms (embedding + clustering)
- MUST maintain memory efficiency for large datasets (streaming where possible)
- MUST optimize computational bottlenecks in ML pipelines
- MUST monitor and report performance metrics (execution time, memory usage)
- MUST establish performance regression testing in CI/CD
- MUST document computational complexity (Big-O notation) for core algorithms
- SHOULD use vectorized operations (NumPy/TensorFlow) over Python loops
- SHOULD implement caching for expensive computations where appropriate
- SHOULD profile code before optimization to identify actual bottlenecks

## Governance

### Amendment Process

This constitution may be amended through the following process:

1. **Proposal**: Any maintainer may propose amendments by creating a pull request with detailed rationale
2. **Review**: Amendments MUST be reviewed by at least two maintainers
3. **Discussion**: Allow minimum 48 hours for community feedback
4. **Approval**: Amendments require majority approval from active maintainers
5. **Implementation**: Approved amendments take effect immediately upon merge
6. **Documentation**: All amendments MUST be documented with rationale and impact analysis

### Versioning Policy

Constitution versions follow semantic versioning:

- **MAJOR (X.0.0)**: Removal or redefinition of core principles, significant governance changes
- **MINOR (0.X.0)**: Addition of new principles or substantial expansion of existing guidance
- **PATCH (0.0.X)**: Clarifications, corrections, or minor refinements to existing principles

### Compliance Review

All code changes MUST demonstrate compliance with these principles:

- **Automated Checks**: Code quality tools (Black, mypy, pytest) enforce technical standards
- **Manual Review**: Maintainers verify principle compliance during code review
- **Continuous Monitoring**: Regular audits ensure ongoing adherence to standards
- **Documentation Updates**: All changes MUST update relevant documentation
- **Constitution Check**: Reviewers MUST explicitly confirm principle compliance in PR reviews

### Enforcement

Violations of these principles MUST be addressed through:

1. **Immediate Correction**: Technical violations (formatting, testing) fixed automatically via pre-commit hooks or immediately upon detection
2. **Code Review Feedback**: Principle violations discussed and resolved during review before merge
3. **Architecture Review**: Significant architectural changes MUST be reviewed against all principles
4. **Escalation**: Repeated violations may require maintainer intervention and additional training

## Implementation Guidelines

### Development Workflow

1. **Planning**: All work MUST align with constitution principles before implementation begins
2. **Implementation**: Code MUST meet quality and testing standards during development
3. **Review**: Changes verified against all applicable principles before merge
4. **Integration**: Only compliant code merged to main branches
5. **Monitoring**: Continuous validation of principle adherence post-merge

### Tool Integration

- **Code Quality**: Black, isort, mypy enforced via pre-commit hooks
- **Testing**: pytest with coverage reporting integrated into CI/CD
- **Documentation**: Automated API documentation generation (Sphinx)
- **Performance**: Benchmarking tools for performance validation (pytest-benchmark)
- **Security**: Automated vulnerability scanning (pip-audit, safety) and dependency checks

### Exception Handling

In rare cases where principle compliance is not feasible:

1. Document the exception with detailed justification
2. Obtain explicit approval from two maintainers
3. Create a technical debt issue to address the exception
4. Add a `# TODO: Constitution exception` comment in code

---

*This constitution serves as the foundation for all development activities in the Regimetry project. All contributors are expected to understand and uphold these principles to ensure the project's long-term success, maintainability, and reliability in production financial environments.*
