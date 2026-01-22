# Fixing Windows Antivirus Blocking Python Execution in Cursor

## Problem
Windows Defender (or other antivirus) is blocking Python execution through Cursor's terminal with error:
```
This script contains malicious content and has been blocked by your antivirus software.
```

## Solution Options

### Option 1: Add Cursor Temp Directory to Windows Defender Exclusions (Recommended)

1. **Open Windows Security:**
   - Press `Win + I` → Update & Security → Windows Security
   - Or search "Windows Security" in Start menu

2. **Add Exclusion:**
   - Go to **Virus & threat protection**
   - Click **Manage settings** under Virus & threat protection settings
   - Scroll to **Exclusions** → Click **Add or remove exclusions**
   - Click **Add an exclusion** → **Folder**
   - Add this path: `C:\Users\DanPeterson\AppData\Local\Temp`

3. **Restart Cursor** after adding exclusion

### Option 2: Add Python to Windows Defender Exclusions

1. **Windows Security** → **Virus & threat protection** → **Manage settings**
2. **Exclusions** → **Add an exclusion** → **Process**
3. Add: `python.exe` and `pythonw.exe`

### Option 3: Temporarily Disable Real-Time Protection (Not Recommended)

**Only for testing - re-enable immediately after:**

1. **Windows Security** → **Virus & threat protection** → **Manage settings**
2. Turn off **Real-time protection** temporarily
3. Run your script
4. **Turn Real-time protection back ON immediately**

### Option 4: Use PowerShell Execution Policy (If Applicable)

If the issue is PowerShell execution policy:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Option 5: Use Python Wrapper Script (Bypasses PowerShell)

**Created:** `FinOps P&L/scripts/run_reconciliation.py`

This Python wrapper executes the reconciliation script directly without PowerShell wrapper:

```bash
python "FinOps P&L/scripts/run_reconciliation.py"
```

**Why this helps:** Python-to-Python execution avoids PowerShell script generation, reducing antivirus triggers.

### Option 6: Use Batch File Instead (Current Workaround)

Double-click `run_reconciliation.bat` in `FinOps P&L/` folder - this bypasses Cursor's terminal wrapper.

## Verification

After applying Option 1 or 2, try running Python in Cursor terminal again:

```bash
python --version
```

If that works, try the reconciliation script again.

## Alternative: Avoid PowerShell Entirely

**Problem:** Cursor's `run_terminal_cmd` tool ALWAYS uses PowerShell on Windows - you can't avoid it from Cursor's AI terminal.

**Solutions:**

1. **Use Python Wrapper** (`scripts/run_reconciliation.py`):
   - Executes Python-to-Python (no PowerShell script generation)
   - Run from your own terminal: `python "FinOps P&L/scripts/run_reconciliation.py"`
   - Still may trigger antivirus if run through Cursor's terminal

2. **Configure Cursor to Use CMD Instead of PowerShell:**
   - Open Cursor Settings (Ctrl+,)
   - Search: `terminal.integrated.defaultProfile.windows`
   - Change from `PowerShell` to `Command Prompt`
   - Restart Cursor
   - **Note:** CMD may still trigger antivirus, but less likely

3. **Run from External Terminal:**
   - Open PowerShell/CMD/VS Code terminal (not Cursor's AI terminal)
   - Run commands directly - no PowerShell script wrapper
   - This completely avoids Cursor's execution wrapper

## Why This Happens

### What Triggers PowerShell

When you use Cursor's AI terminal commands (via `run_terminal_cmd`), here's what happens:

1. **Cursor creates a temporary PowerShell script** in `C:\Users\DanPeterson\AppData\Local\Temp\`
   - Filename pattern: `ps-script-[random-id].ps1`
   - Example: `ps-script-3a0911a9-f564-4dd8-9763-bb27ea795bbd.ps1`

2. **The script contains your command:**
   ```powershell
   python scripts\reconcile_deribit.py --csv "data\raw\..." --asset BTC ...
   ```

3. **PowerShell executes the script** to run your Python command

4. **Windows Defender intercepts** because:
   - ✅ Script is dynamically generated (not signed)
   - ✅ Script executes external programs (Python)
   - ✅ Script is in temp directory (common malware location)
   - ✅ Script pattern matches suspicious behavior

### What Windows Defender Sees

When Windows Defender asks about PowerShell, it's detecting:
- **Process:** `powershell.exe` or `pwsh.exe`
- **Action:** Executing script from temp directory
- **Script:** Dynamically generated `.ps1` file
- **Command:** Running `python.exe` with arguments

### What to Tell Windows Defender

**When Windows Defender prompts you, choose:**

1. **"Allow"** or **"Allow on this device"** - This allows Cursor's execution pattern
2. **"Add to exclusions"** - Permanently allows Cursor's temp directory

**OR** proactively add exclusions (recommended):
- **Folder exclusion:** `C:\Users\DanPeterson\AppData\Local\Temp`
- **Process exclusion:** `python.exe` (if it asks about Python specifically)

### Why Cursor Uses PowerShell Scripts

Cursor wraps commands in PowerShell scripts because:
- Windows doesn't have a direct shell execution API
- PowerShell provides better error handling and output capture
- Allows complex command chaining and environment setup
- Standard pattern for Windows terminal emulators

This is **normal behavior** - Cursor needs PowerShell to execute commands on Windows. The antivirus is being cautious about dynamically generated scripts.

