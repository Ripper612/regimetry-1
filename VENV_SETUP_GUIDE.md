# Virtual Environment Setup Guide

*Prevent Python environment conflicts and IDE agent slowdowns*

---

## 🎯 Quick Reference

**Use this checklist for EVERY new GitHub repo to avoid environment conflicts:**

### ✅ Pre-Setup Checklist
- [ ] Close all IDEs (VS Code, Cursor, PyCharm)
- [ ] Check for existing venv: `dir venv`, `dir .venv`, `dir *env*`
- [ ] Decide: Poetry vs venv (stick to ONE per project)
- [ ] Clean any previous Python processes

---

## 🏗️ Method 1: Poetry (Recommended for Complex Projects)

### Initial Setup
```bash
# Navigate to project root
cd your-github-repo

# Initialize Poetry project (if no pyproject.toml exists)
poetry init

# Install dependencies
poetry install --no-cache

# Activate environment
poetry shell

# Verify environment
poetry env info
```

### Daily Usage
```bash
# Activate
poetry shell

# Add packages
poetry add package-name

# Add dev dependencies
poetry add --group dev pytest black flake8

# Update all packages
poetry update

# Export for compatibility
poetry export -f requirements.txt --output requirements.txt
```

---

## 🏗️ Method 2: Standard venv (Simple Projects)

### Initial Setup
```bash
# Navigate to project root
cd your-github-repo

# Create virtual environment
python -m venv .venv

# Activate (Windows)
.venv\Scripts\activate

# Activate (Mac/Linux)
source .venv/bin/activate

# Upgrade pip
python -m pip install --upgrade pip

# Install requirements
pip install -r requirements.txt

# Or install manually
pip install pandas numpy matplotlib tensorflow
```

### Daily Usage
```bash
# Always activate first
.venv\Scripts\activate

# Install packages
pip install package-name

# Save dependencies
pip freeze > requirements.txt

# Deactivate when done
deactivate
```

---

## 🚨 Critical Rules to Prevent Conflicts

### 1. **One Environment Per Project**
```bash
# ❌ DON'T DO THIS - Mixed environments
poetry install
pip install pandas
conda install tensorflow

# ✅ DO THIS - Choose ONE method
poetry install  # OR
pip install -r requirements.txt  # OR
conda env create -f environment.yml
```

### 2. **Consistent Naming**
```bash
# ✅ Standard names (pick one pattern)
.venv/          # Hidden, standard
venv/           # Visible, simple
project_env/    # Descriptive
{repo_name}_env/ # Unique per repo
```

### 3. **IDE Integration**
```json
// VS Code: .vscode/settings.json
{
    "python.defaultInterpreterPath": "./.venv/Scripts/python.exe",
    "python.terminal.activateEnvironment": true
}
```

### 4. **Gitignore Properly**
```bash
# Add to .gitignore
.venv/
venv/
env/
*_env/
__pycache__/
*.pyc
.pytest_cache/
```

---

## 🧹 Cleanup Commands

### Before Creating New Environment
```bash
# Kill conflicting processes
wmic process where "CommandLine like '%python%'" call terminate

# Remove old environments
rmdir /s .venv
rmdir /s venv
rmdir /s project_env

# Clear Python cache
del /s /q __pycache__
del /s /q *.pyc
```

### IDE Reset (if agents are slow)
```bash
# Close IDEs completely
taskkill /F /IM "Code.exe"
taskkill /F /IM "Cursor.exe"

# Clear caches
rmdir /s "%APPDATA%\Code\CachedData"
rmdir /s "%APPDATA%\Cursor\Cache"
```

---

## 📋 Multi-Repo Workflow

### Repository Organization
```
C:\projects\
├── trading-bot\
│   ├── .venv\          # Isolated environment
│   ├── requirements.txt
│   └── pyproject.toml
├── data-analysis\
│   ├── .venv\          # Separate environment
│   └── requirements.txt
└── ml-models\
    ├── .venv\          # Another isolated env
    └── environment.yml
```

### Environment Switching
```bash
# Project 1
cd C:\projects\trading-bot
.venv\Scripts\activate
# Work on trading bot...
deactivate

# Project 2
cd C:\projects\data-analysis
.venv\Scripts\activate
# Work on data analysis...
deactivate
```

---

## 🔧 Troubleshooting

### Slow IDE Agents (Grok, Claude, etc.)
**Symptoms:** AI responses taking 10+ seconds, hanging
**Cause:** Environment conflicts, corrupted venv
**Fix:**
```bash
# 1. Close all IDEs
# 2. Delete environment
rmdir /s .venv
# 3. Recreate clean
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
# 4. Restart IDE
```

### Path Issues
```bash
# Check Python path
where python
which python  # Mac/Linux

# Check pip path  
where pip
which pip     # Mac/Linux

# Should both point to your .venv folder
```

### Package Not Found
```bash
# Verify environment is active
echo %VIRTUAL_ENV%    # Windows
echo $VIRTUAL_ENV     # Mac/Linux

# Reinstall requirements
pip install -r requirements.txt --force-reinstall
```

### Multiple Python Versions
```bash
# Use specific Python version
python3.11 -m venv .venv

# Or with Poetry
poetry env use python3.11
```

---

## 📚 Best Practices Summary

### ✅ DO
- **Use consistent naming** across all projects
- **One environment per repository**
- **Always activate before working**
- **Keep requirements.txt updated**
- **Use virtual environments, not global installs**
- **Close IDEs before environment changes**

### ❌ DON'T
- **Mix Poetry + pip + conda** in same project
- **Install packages globally**
- **Commit virtual environment folders**
- **Share environments between projects**
- **Ignore environment activation**
- **Leave old environments lying around**

---

## 🚀 IDE-Specific Tips

### Cursor
```bash
# Set Python interpreter
Ctrl+Shift+P → "Python: Select Interpreter"
# Choose: ./.venv/Scripts/python.exe
```

### VS Code
```json
// .vscode/settings.json
{
    "python.defaultInterpreterPath": "./.venv/Scripts/python.exe",
    "python.linting.enabled": true,
    "python.linting.pylintEnabled": true,
    "python.formatting.provider": "black"
}
```

### JetBrains (PyCharm)
```
File → Settings → Project → Python Interpreter
→ Add → Virtual Environment → Existing
→ Select: .venv/Scripts/python.exe
```

---

**🎯 Remember: Clean environments = Fast AI agents = Happy coding!**

*Save this file in your project root and follow it religiously for every GitHub repo.*