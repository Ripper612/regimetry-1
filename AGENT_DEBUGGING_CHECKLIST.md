# Coding Agent Connection Debugging Checklist

**Date**: 2025-09-06  
**Repo**: cursor-regimetry

## 🔍 How to Diagnose Agent Connection Issues

### 1. **Check Running Processes**
```bash
# Find IDE and agent processes
wmic process where "CommandLine like '%cursor%' or CommandLine like '%code%'" get ProcessId,Name,CommandLine

# Check for Jupyter processes specifically
wmic process where "name='python.exe'" get ProcessId,CommandLine | findstr jupyter

# Check Python kernel interrupt daemons (common with VS Code)
wmic process where "CommandLine like '%kernel_interrupt_daemon%'" get ProcessId,CommandLine
```

### 2. **Port Conflict Detection**
```bash
# Check all listening ports
netstat -ano | findstr LISTENING

# Check specific development ports
netstat -ano | findstr :8888  # Jupyter default
netstat -ano | findstr :8889  # MCP Jupyter (after our fix)
netstat -ano | findstr :8050  # Dash app
```

### 3. **Python Environment Verification**
```bash
# Check Python version
python --version

# Check Jupyter/MCP packages
pip list | grep -i -E "jupyter|notebook|ipykernel|mcp"
```

### 4. **Configuration File Audit**

#### **VS Code/Cursor Settings**:
- `.vscode/launch.json` - Debug configurations
- `.cursor/rules/` - Cursor-specific rules
- `.claude/settings.local.json` - Claude permissions

#### **MCP Configuration**:
- `jupyter_mcp_config.json` - MCP server settings
- `start_jupyter_mcp.bat` - Startup script

### 5. **Log File Locations**

#### **Project Logs**:
- `artifacts/logs/` - Application logs
- Check most recent `.log` files for errors

#### **IDE Logs**:
- **Cursor**: `%APPDATA%\Cursor\logs\`
- **VS Code**: `%APPDATA%\Code\logs\`

### 6. **Common Issues & Solutions**

#### **Issue: Multiple agents can't connect simultaneously**
```bash
# Symptoms: One agent works, others fail to connect
# Cause: Port conflicts or kernel management competition

# Solution: Use dedicated ports per agent
# - Default Jupyter: 8888
# - MCP Jupyter: 8889
# - Other agents: 8890+
```

#### **Issue: Kernel management conflicts**
```json
// In MCP config, disable kernel management if other agents control kernels
"capabilities": {
  "kernel_management": false
}
```

#### **Issue: Process cleanup needed**
```bash
# Kill conflicting processes
taskkill /F /IM "python.exe" /FI "WINDOWTITLE eq *jupyter*"

# Or kill specific PIDs found in process search
taskkill /F /PID 12345
```

### 7. **Environment Status Check**

#### **Current Setup** (Post-Fix):
- ✅ **Jupyter MCP Server**: Port 8889, kernel_management disabled
- ✅ **Python Environment**: 3.11.0 with complete Jupyter stack
- ✅ **Packages Installed**:
  - `jupyter_mcp_server 0.11.0`
  - `mcp 1.13.1`
  - `jupyterlab 4.4.4`
  - Complete Jupyter ecosystem

#### **Active Processes Found**:
- ✅ **Cursor.exe**: Multiple processes running (IDE working)
- ✅ **Python kernel daemons**: VS Code integration active
- ⚠️ **Port 8888**: Available (no conflicts detected)

### 8. **Testing Connection**

#### **Manual MCP Test**:
```bash
# Start MCP server manually
./start_jupyter_mcp.bat

# Check if port is listening
netstat -ano | findstr :8889
```

#### **Agent Connection Test**:
1. Open project in IDE
2. Check if Jupyter notebooks can be executed
3. Verify code completion works
4. Test kernel status in IDE status bar

### 9. **Firewall & Permissions**

#### **Windows Firewall**:
```bash
# Check if Python/Jupyter is blocked
netsh advfirewall firewall show rule name=all | findstr Python
```

#### **Antivirus Software**:
- Check if real-time protection is blocking Python processes
- Add exceptions for:
  - `python.exe`
  - `jupyter.exe` 
  - IDE executables

### 10. **Recovery Steps**

#### **When Agent Won't Connect**:
1. **Stop all processes**: Kill Jupyter/Python processes
2. **Clear cache**: Delete `%APPDATA%\Cursor\Cache` if using Cursor
3. **Restart IDE**: Fresh start
4. **Check config**: Verify port settings haven't reverted
5. **Test minimal**: Try connecting to single agent first

#### **Emergency Reset**:
```bash
# Kill everything Python/Jupyter related
taskkill /F /IM "python.exe"

# Clear Jupyter runtime files
jupyter --paths  # Find runtime dir
# Delete contents of runtime directory

# Restart with clean state
```

## 📊 Current Status

- **MCP Configuration**: ✅ Fixed (port 8889, no kernel management)
- **Python Environment**: ✅ Complete
- **Port Conflicts**: ✅ Resolved
- **IDE Processes**: ✅ Running normally

**Next Steps**: Test agent connection with new configuration