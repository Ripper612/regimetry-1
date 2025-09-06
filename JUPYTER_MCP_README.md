# 🔗 Jupyter MCP Server Integration

This document explains how to use the **Jupyter MCP Server** with the regimetry financial analysis project.

## 📋 Overview

The Jupyter MCP Server provides a **Model Context Protocol** interface to Jupyter notebooks, allowing AI assistants and other MCP-compatible tools to interact with Jupyter environments programmatically.

## ✅ What's Available

### ✅ **MCP Server Components**
- ✅ `jupyter-mcp-server` package installed
- ✅ Full Jupyter server environment (`jupyter-server`, `notebook`, `jupyterlab`)
- ✅ MCP configuration files
- ✅ Startup scripts for Windows and Linux

### ✅ **MCP Server Features**
- ✅ **Code Execution**: Execute Python code in Jupyter kernels
- ✅ **Notebook Manipulation**: Create, modify, and manage notebooks
- ✅ **Kernel Management**: Start, stop, and manage Jupyter kernels
- ✅ **File Operations**: Read/write files in the Jupyter environment
- ✅ **Document Connection**: Connect to specific notebooks and documents

## 🚀 Quick Start

### **Method 1: Using the Startup Script (Recommended)**

**Windows:**
```bash
# Run the Windows batch file
start_jupyter_mcp.bat
```

**Linux/Mac:**
```bash
# Make script executable and run
chmod +x start_jupyter_mcp.sh
./start_jupyter_mcp.sh
```

### **Method 2: Manual Startup**

1. **Activate virtual environment:**
```bash
source regimetry_env/Scripts/activate  # Windows
# or
source regimetry_env/bin/activate     # Linux/Mac
```

2. **Start Jupyter server:**
```bash
jupyter server --port=8888 --no-browser
```

3. **Start MCP server (in another terminal):**
```bash
jupyter mcp-server start \
  --transport=stdio \
  --provider=jupyter \
  --runtime-url=http://localhost:8888 \
  --document-url=http://localhost:8888 \
  --document-id=notebook/notebooks/01_ingest.ipynb \
  --start-new-runtime=true
```

## 🔧 MCP Server Commands

### **Available Commands:**

```bash
# Start MCP server
jupyter mcp-server start [OPTIONS]

# Connect to existing MCP server
jupyter mcp-server connect [OPTIONS]

# Stop MCP server
jupyter mcp-server stop
```

### **Key Options:**

| Option | Description | Example |
|--------|-------------|---------|
| `--transport` | Communication method | `stdio`, `streamable-http` |
| `--provider` | Backend provider | `jupyter`, `datalayer` |
| `--runtime-url` | Jupyter server URL | `http://localhost:8888` |
| `--document-id` | Notebook path | `notebook/notebooks/01_ingest.ipynb` |
| `--start-new-runtime` | Auto-start kernel | `true`/`false` |
| `--port` | HTTP port (for streamable-http) | `4040` |

## 📊 Use Cases

### **1. Automated Data Analysis**
```bash
# MCP server can execute data analysis pipelines
jupyter mcp-server start --document-id=notebook/notebooks/02_data_exploration.ipynb
```

### **2. Interactive Code Execution**
```bash
# Execute Python code blocks programmatically
jupyter mcp-server start --transport=stdio
```

### **3. Notebook Management**
```bash
# Create, modify, and manage notebooks via MCP
jupyter mcp-server start --document-id=path/to/notebook.ipynb
```

### **4. Financial Modeling**
```bash
# Run regime detection and analysis
jupyter mcp-server start --document-id=notebook/notebooks/05_clustering_and_visualization.ipynb
```

## 🔗 MCP Client Integration

### **Available MCP Clients:**
- **Claude Desktop** - Native MCP support
- **Cursor** - MCP-compatible
- **Custom MCP clients** - Any MCP-compatible application

### **Client Configuration Example:**
```json
{
  "mcpServers": {
    "regimetry-jupyter": {
      "command": "jupyter",
      "args": ["mcp-server", "start", "--transport=stdio"],
      "env": {
        "VIRTUAL_ENV": "/path/to/regimetry_env",
        "PATH": "/path/to/regimetry_env/bin:$PATH"
      }
    }
  }
}
```

## 📁 Project Files

### **Configuration Files:**
- `jupyter_mcp_config.json` - MCP server configuration
- `start_jupyter_mcp.bat` - Windows startup script
- `start_jupyter_mcp.sh` - Linux/Mac startup script

### **Jupyter Notebooks (MCP-ready):**
- `notebook/notebooks/01_ingest.ipynb` - Data ingestion pipeline
- `notebook/notebooks/02_data_exploration.ipynb` - Data exploration
- `notebook/notebooks/03_positional_encoding.ipynb` - Model components
- `notebook/notebooks/04_tranformer_embedding_extraction.ipynb` - Embeddings
- `notebook/notebooks/05_clustering_and_visualization.ipynb` - Regime detection

## 🎯 MCP Capabilities

### **Code Execution:**
- Execute Python code in isolated kernels
- Access to all installed packages (pandas, tensorflow, etc.)
- Real-time execution results and outputs

### **Notebook Operations:**
- Create new notebooks programmatically
- Modify existing notebook cells
- Execute entire notebooks or individual cells
- Export notebooks in various formats

### **File System Access:**
- Read/write files in the project directory
- Access to data files and artifacts
- Manage project configuration files

### **Kernel Management:**
- Start/stop Jupyter kernels
- Switch between different Python environments
- Monitor kernel status and resource usage

## 🚨 Troubleshooting

### **Common Issues:**

1. **Port already in use:**
```bash
# Kill existing Jupyter processes
jupyter server stop 8888
# or
pkill -f jupyter
```

2. **Permission issues:**
```bash
# Ensure proper permissions
chmod +x start_jupyter_mcp.sh
```

3. **Virtual environment not activated:**
```bash
# Always activate before starting
source regimetry_env/Scripts/activate
```

### **Debug Mode:**
```bash
# Start with verbose logging
jupyter mcp-server start --transport=stdio --log-level=DEBUG
```

## 📈 Performance Tips

- **Use stdio transport** for local development (lowest latency)
- **Use streamable-http** for remote access or web interfaces
- **Start kernels on-demand** to conserve resources
- **Monitor memory usage** with long-running sessions

## 🔗 Related Links

- [Model Context Protocol Specification](https://modelcontextprotocol.io/)
- [Jupyter MCP Server Documentation](https://github.com/jupyterlab/jupyter-mcp-server)
- [Jupyter Server Documentation](https://jupyter-server.readthedocs.io/)

---

**🎉 Your Jupyter MCP Server is ready for regimetry financial analysis!**

The MCP server provides a powerful interface for automated financial data analysis, interactive exploration, and programmatic notebook management. 🚀
