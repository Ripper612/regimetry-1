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
- **Description**: High Volatility Mixed Trend with Momentum
- **Sample Size**: 194
- **Key Features**:
  - ATR: 0.0066
  - Volume: 29823.5155
  - Predictions: 0.9381

### Regime 1
- **Description**: High Volatility Mixed Trend with Momentum High Volume
- **Sample Size**: 111
- **Key Features**:
  - ATR: 0.0095
  - Volume: 190250.1892
  - Predictions: 0.9189

### Regime 2
- **Description**: Moderate Volatility Mixed Trend with Momentum
- **Sample Size**: 174
- **Key Features**:
  - ATR: 0.0051
  - Volume: 23266.2299
  - Predictions: 0.9483

### Regime 3
- **Description**: High Volatility Mixed Trend with Momentum High Volume
- **Sample Size**: 125
- **Key Features**:
  - ATR: 0.0083
  - Volume: 55063.2160
  - Predictions: 0.9760

### Regime 4
- **Description**: High Volatility Mixed Trend with Momentum High Volume
- **Sample Size**: 284
- **Key Features**:
  - ATR: 0.0099
  - Volume: 140352.8204
  - Predictions: 0.9718

### Regime 5
- **Description**: High Volatility Mixed Trend with Momentum High Volume
- **Sample Size**: 210
- **Key Features**:
  - ATR: 0.0099
  - Volume: 120568.6429
  - Predictions: 0.9810

### Regime 6
- **Description**: High Volatility Mixed Trend with Bull Momentum High Volume
- **Sample Size**: 170
- **Key Features**:
  - ATR: 0.0061
  - Volume: 77626.9176
  - Predictions: 0.9059

### Regime 7
- **Description**: High Volatility Mixed Trend with Momentum High Volume
- **Sample Size**: 141
- **Key Features**:
  - ATR: 0.0064
  - Volume: 110868.7801
  - Predictions: 0.9149

### Regime 8
- **Description**: High Volatility Mixed Trend with Momentum High Volume
- **Sample Size**: 181
- **Key Features**:
  - ATR: 0.0071
  - Volume: 91511.4144
  - Predictions: 1.0276

### Regime 9
- **Description**: High Volatility Mixed Trend with Momentum High Volume
- **Sample Size**: 259
- **Key Features**:
  - ATR: 0.0066
  - Volume: 79986.3552
  - Predictions: 0.9961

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
  - Range: [0.1662, 0.3696]
  - Mean: 0.2744

## 🔄 Tuning Comparisons
- **Previous Experiment**: run_20250909_191042

## 📁 Output Artifacts
- **Summary**:
  - Total Files: 32
  - Total Size: 36.6 MB
  - Visualizations: 19
  - Data Files: 6
  - Reports: 7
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
*Report generated on 2025-09-21 15:59:31*
*Regimetry Pipeline Executive Summary*