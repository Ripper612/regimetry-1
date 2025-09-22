# 📊 Regimetry Pipeline Executive Summary
============================================================

## 🎯 Pipeline Configuration
- **Instrument**: EUR_USD
- **Window Size**: 30
- **Number of Regimes**: 10
- **Encoding**: sinusoidal (interleaved)
- **Timestamp**: 2025-09-09T19:13:36.212373

## 📈 Key Results
- **Total Data Points**: 1,849
- **Identified Regimes**: 10
- **Most Common Regime**: 4 (284 points)
- **Least Common Regime**: 1 (111 points)

## 📊 Regime Distribution
- **Regime 0**: 10.49% (194 points)
- **Regime 1**: 6.0% (111 points)
- **Regime 2**: 9.41% (174 points)
- **Regime 3**: 6.76% (125 points)
- **Regime 4**: 15.36% (284 points)
- **Regime 5**: 11.36% (210 points)
- **Regime 6**: 9.19% (170 points)
- **Regime 7**: 7.63% (141 points)
- **Regime 8**: 9.79% (181 points)
- **Regime 9**: 14.01% (259 points)

## 🏷️ Regime Characteristics
### Regime 0
- **Description**: High Volatility Bullish Bearish with Bull Momentum High Volume
- **Sample Size**: 295
- **Key Features**:
  - ATR: 0.0064
  - Volume: 80170.2475
  - Predictions: 0.9864

### Regime 1
- **Description**: High Volatility Bullish Bearish with Bull Momentum High Volume
- **Sample Size**: 201
- **Key Features**:
  - ATR: 0.0084
  - Volume: 162435.9701
  - Predictions: 0.9055

### Regime 2
- **Description**: Moderate Volatility Bullish Bearish with Bull Momentum
- **Sample Size**: 298
- **Key Features**:
  - ATR: 0.0054
  - Volume: 21500.8523
  - Predictions: 0.9497

### Regime 3
- **Description**: High Volatility Bullish Bearish with Bull Momentum High Volume
- **Sample Size**: 197
- **Key Features**:
  - ATR: 0.0082
  - Volume: 53740.2741
  - Predictions: 0.9543

### Regime 4
- **Description**: High Volatility Bullish Bearish with Bull Momentum High Volume
- **Sample Size**: 555
- **Key Features**:
  - ATR: 0.0078
  - Volume: 103401.0036
  - Predictions: 0.9802

### Regime 5
- **Description**: High Volatility Bullish Bearish with Bull Momentum High Volume
- **Sample Size**: 303
- **Key Features**:
  - ATR: 0.0099
  - Volume: 126871.2310
  - Predictions: 0.9637

## ⚡ Performance Metrics
- **Data Points**: 1,849
- **Date Range**: N/A
- **Average Volume**: 91468
- **Average ATR**: 0.0076
- **Top Signals**:
  - Expansion_Bear: 614 (33.21%)
  - Expansion_Bull: 585 (31.64%)
  - Trend_Bull: 323 (17.47%)
  - Trend_Bear: 317 (17.14%)
  - Classic_Divergence_Bull: 146 (7.9%)

## 🔍 Data Diagnostics
- **Correlations**:
  - Max: 1.0
  - Average: 0.1456
  - Highly Correlated Pairs (>0.8): 52

## 📊 Uncertainties & Variability
- **Regime Balance 95% CI**:
  - Range: [0.1553, 0.3718]
  - Mean: 0.2759

## 🔄 Tuning Comparisons
- **Previous Experiment**: run_20250909_191042

## 📁 Output Artifacts
- **Summary**:
  - Total Files: 31
  - Total Size: 36.6 MB
  - Visualizations: 19
  - Data Files: 6
  - Reports: 6
- **Key Visualizations**:
  - price_overlay_plot.html (HTML, 5859.0 KB)
  - umap_plot.html (HTML, 4687.9 KB)
  - tsne_plot.html (HTML, 4687.2 KB)
  - timeline_plot.html (HTML, 4680.4 KB)
  - price_overlay_last150_plot.html (HTML, 4679.6 KB)
- **Key Data Files**:
  - regime_assignments.csv (CSV, 878.5 KB)
  - tsne_projection.csv (CSV, 42.3 KB)
  - umap_projection.csv (CSV, 41.9 KB)

## 💡 Recommendations
- ✅ **Balanced Regime Distribution**: Good clustering stability

## 📁 Generated Files
### Visualizations
- t-SNE projection plots (PNG/HTML)
- UMAP projection plots (PNG/HTML)
- Price overlay visualizations
- Timeline regime charts
- Cluster distribution histograms

### Data Files
- regime_assignments.csv
- tsne_projection.csv / umap_projection.csv
- transition_matrix.csv
- cluster_profiles.json

### Reports
- Cluster analysis PDF
- Run metadata JSON
- Analysis prompt templates

---
*Report generated on 2025-09-21 15:58:45*
*Regimetry Pipeline Executive Summary*