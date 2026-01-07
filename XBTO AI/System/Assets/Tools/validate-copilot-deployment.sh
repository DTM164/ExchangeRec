#!/bin/bash
# Validates copilot deployment readiness
# Usage: ./validate-copilot-deployment.sh /path/to/Copilots/[Copilot-Name]

COPILOT_DIR=$1
ERRORS=0

if [ -z "$COPILOT_DIR" ]; then
    echo "Usage: $0 /path/to/Copilots/[Copilot-Name]"
    exit 1
fi

echo "=== XBTO Copilot Deployment Validator ==="
echo "Validating: $COPILOT_DIR"
echo ""

# Check 1: ONE Instructions file with _Live suffix
LIVE_COUNT=$(find "$COPILOT_DIR" -maxdepth 1 -name "Instructions_*_Live.md" 2>/dev/null | wc -l | tr -d ' ')
if [ "$LIVE_COUNT" -ne 1 ]; then
    echo "❌ ERROR: Must have exactly 1 Instructions_*_Live.md file (found: $LIVE_COUNT)"
    ERRORS=$((ERRORS+1))
else
    echo "✅ One Instructions_Live file found"
fi

# Check 2: Instructions file under 8000 chars
LIVE_FILE=$(find "$COPILOT_DIR" -maxdepth 1 -name "Instructions_*_Live.md" 2>/dev/null | head -1)
if [ -n "$LIVE_FILE" ]; then
    CHAR_COUNT=$(wc -c < "$LIVE_FILE" | tr -d ' ')
    if [ "$CHAR_COUNT" -gt 8000 ]; then
        echo "❌ ERROR: Instructions file is $CHAR_COUNT chars (limit: 8000)"
        ERRORS=$((ERRORS+1))
    else
        echo "✅ Instructions file size: $CHAR_COUNT / 8000 chars"
    fi
else
    echo "⚠️  No Instructions file found"
fi

# Check 3: System Dependencies block present
if [ -n "$LIVE_FILE" ]; then
    if grep -q "System Dependencies" "$LIVE_FILE"; then
        echo "✅ System Dependencies block present"
    else
        echo "❌ ERROR: Missing 'System Dependencies' block in Instructions"
        ERRORS=$((ERRORS+1))
    fi
fi

# Check 4: Old versions in Working-Files/
OLD_VERSIONS=$(find "$COPILOT_DIR" -maxdepth 1 -name "Instructions_*_v[0-9]*.md" 2>/dev/null | wc -l | tr -d ' ')
if [ "$OLD_VERSIONS" -gt 0 ]; then
    echo "❌ ERROR: Found $OLD_VERSIONS old Instructions versions in main folder (should be in Working-Files/)"
    ERRORS=$((ERRORS+1))
else
    echo "✅ No old Instructions versions in main folder"
fi

# Check 5: Product-Docs/ and Working-Files/ exist
if [ -d "$COPILOT_DIR/Product-Docs" ]; then
    echo "✅ Product-Docs/ folder exists"
else
    echo "⚠️  WARNING: Product-Docs/ folder missing (recommended)"
fi

if [ -d "$COPILOT_DIR/Working-Files" ]; then
    echo "✅ Working-Files/ folder exists"
else
    echo "⚠️  WARNING: Working-Files/ folder missing (recommended)"
fi

# Final result
echo ""
if [ "$ERRORS" -eq 0 ]; then
    echo "✅ ✅ ✅ DEPLOYMENT VALIDATION PASSED ✅ ✅ ✅"
    exit 0
else
    echo "❌ ❌ ❌ DEPLOYMENT BLOCKED: $ERRORS ERRORS FOUND ❌ ❌ ❌"
    exit 1
fi

