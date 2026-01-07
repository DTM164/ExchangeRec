#!/bin/bash
# Cross-checks Instructions references against actual knowledge files
# Usage: ./check-knowledge-dependencies.sh /path/to/Instructions_Live.md /path/to/Knowledge/

INSTRUCTIONS_FILE=$1
KNOWLEDGE_DIR=$2
SYSTEM_DIR="/Users/mcxbto/Documents/XBTO Copilots/System/1_Governance"

if [ -z "$INSTRUCTIONS_FILE" ] || [ -z "$KNOWLEDGE_DIR" ]; then
    echo "Usage: $0 /path/to/Instructions_Live.md /path/to/Knowledge/"
    exit 1
fi

echo "=== Knowledge Dependency Validator ==="
echo "Instructions: $INSTRUCTIONS_FILE"
echo "Knowledge dir: $KNOWLEDGE_DIR"
echo ""

MISSING=0

# Extract all KNW_* references from Instructions
REFERENCED_FILES=$(grep -o 'KNW_[A-Za-z0-9_-]*\.md' "$INSTRUCTIONS_FILE" 2>/dev/null | sort -u)

if [ -n "$REFERENCED_FILES" ]; then
    echo "Referenced knowledge files:"
    for FILE in $REFERENCED_FILES; do
        if find "$KNOWLEDGE_DIR" -name "$FILE" 2>/dev/null | grep -q .; then
            echo "  ✅ $FILE found"
        else
            echo "  ❌ $FILE MISSING"
            MISSING=$((MISSING+1))
        fi
    done
else
    echo "  (No KNW_* files referenced)"
fi

echo ""

# Check for System Standards
if grep -q "System-Standards\|System_XBTO-Copilot-Standards" "$INSTRUCTIONS_FILE" 2>/dev/null; then
    if [ -f "$SYSTEM_DIR/System_XBTO-Copilot-Standards.md" ]; then
        echo "✅ System Standards file exists"
    else
        echo "❌ System Standards referenced but FILE MISSING at: $SYSTEM_DIR/System_XBTO-Copilot-Standards.md"
        MISSING=$((MISSING+1))
    fi
else
    echo "⚠️  WARNING: Instructions don't reference System Standards (should inherit)"
fi

echo ""
if [ "$MISSING" -eq 0 ]; then
    echo "✅ All dependencies satisfied"
    exit 0
else
    echo "❌ $MISSING missing dependencies"
    exit 1
fi

