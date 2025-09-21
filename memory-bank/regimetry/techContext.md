# Technical Context

## Tech Stack Overview

### Core Technologies

- **Python 3.11+**: Primary development language
- **PyTorch 2.1+**: Deep learning framework for transformers
- **Poetry**: Dependency management and packaging
- **NumPy/Pandas**: Data manipulation and analysis
- **scikit-learn**: Traditional ML algorithms
- **UMAP/t-SNE**: Dimensionality reduction for visualization

### ML Components

- **Transformers**: HuggingFace transformers for embeddings
- **Clustering**: Spectral clustering, HDBSCAN, K-means
- **Dimensionality Reduction**: UMAP, t-SNE, PCA
- **Evaluation**: Custom metrics for regime detection quality

### Infrastructure

- **Poetry**: Virtual environment and dependency management
- **pytest**: Testing framework
- **Black/isort**: Code formatting
- **pre-commit**: Git hooks for quality assurance
- **MCP Ecosystem**: Model Context Protocol server integration
- **Memory Bank**: Session continuity system for AI agents

## Development Environment

### Local Setup

```bash
# Clone repository
git clone <repository-url>
cd cursor-regimetry

# Install dependencies
poetry install

# Activate environment
poetry shell

# Run tests
poetry run pytest

# Run pipeline
poetry run python launch_host.py analyze
```

### IDE Configuration

- **Cursor IDE**: Primary development environment
- **MCP Servers**: ast-grep, memory-bank, filesystem
- **Extensions**: Python, Markdown, Git integration

## Data Pipeline Architecture

### Input Processing

- **Raw Data**: CSV files with OHLCV data
- **Preprocessing**: Technical indicators, normalization
- **Windowing**: Sliding windows for temporal context

### ML Pipeline

- **Embedding**: Transformer-based feature extraction
- **Clustering**: Unsupervised regime identification
- **Post-processing**: Results interpretation and validation

### Output Formats

- **Artifacts**: Model outputs, embeddings, visualizations
- **Reports**: PDF reports with analysis and plots
- **API**: RESTful endpoints for integration

## Quality Assurance

### Testing Strategy

- **Unit Tests**: Individual component testing
- **Integration Tests**: Pipeline end-to-end testing
- **Performance Tests**: Benchmarking and profiling

### Code Quality

- **Linting**: Black, isort, flake8
- **Type Hints**: Full type annotation coverage
- **Documentation**: Google-style docstrings

## Deployment Considerations

### Production Requirements

- **Docker**: Containerized deployment
- **GPU Support**: CUDA-enabled environments
- **Monitoring**: Logging and metrics collection
- **API**: RESTful service endpoints

### Scaling Considerations

- **Batch Processing**: Large dataset handling
- **Real-time Processing**: Streaming data support
- **Distributed Computing**: Multi-GPU/multi-node support

## Integration Points

### External Systems

- **Data Sources**: Financial data providers
- **Trading Systems**: Integration APIs
- **Monitoring**: Logging and alerting systems

### Internal Components

- **Dashboard**: Dash-based visualization
- **API**: FastAPI-based REST service
- **CLI**: Command-line interface for operations
