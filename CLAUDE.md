# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

### Installation and Setup
```bash
# Install dependencies using Poetry (recommended)
poetry install

# Activate Poetry environment (optional - poetry run handles this automatically)
poetry shell

# Alternative: pip install from pyproject.toml
pip install -e .

# For manual virtual environment setup (as used in scripts/explore_configs.sh):
source .venv/bin/activate
export PYTHONPATH=$(pwd)/src
```

### Core Pipeline Commands
```bash
# Data ingestion - parse and clean input data
python launch_host.py ingest --signal-input-path examples/EUR_USD_processed_signals.csv

# Generate embeddings - create transformer embeddings from windowed data
python launch_host.py embed --signal-input-path examples/EUR_USD_processed_signals.csv --window-size 30 --stride 1

# Cluster regimes - apply spectral clustering to embeddings and generate visualizations
python launch_host.py cluster --embedding-path embeddings/EUR_USD_embeddings.npy --regime-data-path data/processed/regime_input.csv --output-dir reports/EUR_USD --window-size 30 --n-clusters 3

# Analyze regime structure - compute transition matrices and regime characteristics
python launch_host.py interpret --input-path artifacts/reports/EUR_USD/cluster_assignments.csv --output-dir artifacts/reports/EUR_USD/

# Full pipeline analysis - runs embed + cluster in one command
python launch_host.py analyze --instrument EUR_USD --window-size 5 --n-clusters 12 --create-dir --force --clean
```

### Interactive Dashboard
```bash
# Launch Dash web application for visualization
poetry run python -m dash_app.app
# Access at http://localhost:8050
```

### Configuration Exploration and Batch Analysis
```bash
# Run systematic parameter sweep across different configurations
./scripts/explore_configs.sh EUR_USD configs/EUR_USD_base.yaml

# The script runs multiple combinations of:
# - window sizes, encoding methods (sinusoidal/learnable)
# - encoding styles (interleaved/stacked), embedding dimensions
# - cluster counts for comprehensive analysis
```

### Jupyter Notebooks
```bash
# Explore analysis notebooks in notebook/notebooks/
# Key notebooks:
# - 01_ingest.ipynb - Data ingestion exploration
# - 02_data_exploration.ipynb - Dataset analysis
# - 03_positional_encoding.ipynb - Encoding comparison
# - 04_transformer_embedding_extraction.ipynb - Embedding generation
# - 05_clustering_and_visualization.ipynb - Regime clustering
# - 10_regime_forensics.ipynb - Regime analysis
# - 15-22_*.ipynb - Advanced modeling and prediction
```

### Testing
Note: No specific test commands found in the repository. Check for pytest configuration or test files if testing is needed.

## Architecture Overview

### Core Concept
`regimetry` is an unsupervised financial market regime detection system that identifies recurring behavioral patterns in time series data using transformer-based embeddings and spectral clustering.

### Pipeline Flow
1. **Data Ingestion** (`IngestionPipeline`) - Loads and preprocesses financial time series data
2. **Embedding Generation** (`EmbeddingPipeline`) - Creates contextualized embeddings using:
   - Rolling windows (default 30 bars, stride 1)
   - Transformer encoder with positional encoding (sinusoidal or learnable)
   - Self-attention mechanisms to capture temporal dependencies
3. **Regime Clustering** (`RegimeClusteringPipeline`) - Groups similar market behaviors:
   - Spectral clustering on standardized embeddings
   - t-SNE and UMAP for dimensionality reduction and visualization
   - Cluster label alignment with original time series
4. **Regime Analysis** (`RegimeInterpretabilityPipeline`) - Analyzes regime structure:
   - Markov transition matrices
   - Regime stickiness and entropy metrics
   - Predictive transition modeling

### Key Components

#### Models
- `PositionalEncoding` - Implements sinusoidal and learnable positional encodings
- `ModelEmbeddingService` - Builds transformer encoder with multi-head attention
- `RollingWindowGenerator` - Creates overlapping time windows from data

#### Services
- `DataIngestionService` - Handles data loading and preprocessing
- `DataTransformationService` - Feature normalization and scaling
- `RegimeAssignmentService` - Maps cluster labels to time series with Hungarian algorithm alignment
- `ClusteringReportService` - Generates visualizations (matplotlib/plotly)
- `PDFReportService` - Creates comprehensive analysis reports

#### Configuration
- YAML-based configuration system with CLI overrides
- Deterministic mode support for reproducible results
- Dynamic config loading with instrument-specific base configs

### Data Flow
Input CSV → Rolling Windows → Transformer Embeddings → Spectral Clustering → Regime Labels → Visualizations/Reports

### Key Directories
- `src/regimetry/` - Main source code organized by component type
- `configs/` - YAML configuration files
- `artifacts/` - Generated outputs (embeddings, reports, logs)
- `examples/` - Sample datasets (EUR_USD_processed_signals.csv)
- `docs/` - Detailed documentation for specific components

### Dependencies
- TensorFlow 2.19+ for transformer models
- scikit-learn for clustering and preprocessing  
- UMAP and t-SNE for dimensionality reduction
- Plotly and matplotlib for visualizations
- Dash for interactive web interface
- Poetry for dependency management

### Regime Detection Characteristics
- Natural lag due to rolling window approach (window_size - 1 bars)
- Cluster labels aligned using Hungarian algorithm for consistency across runs
- Support for both deterministic (reproducible) and stochastic modes
- Configurable window sizes, encoding methods, and clustering parameters

### Development Workflows
- **Configuration-driven development**: Use YAML configs in `configs/` directory for consistent parameter management
- **Batch experimentation**: Use `scripts/explore_configs.sh` for systematic parameter sweeps
- **Interactive analysis**: Jupyter notebooks in `notebook/notebooks/` for exploratory data analysis
- **Reproducible results**: Enable `deterministic: true` in config files for consistent outputs across runs
- **Output organization**: Results automatically organized by instrument/window_size/encoding/clusters in `artifacts/`