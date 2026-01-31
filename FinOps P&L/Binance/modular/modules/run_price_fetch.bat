@echo off
cd /d "%~dp0"
echo Starting price fetch for %1...
python build_price_table.py --month %1 > price_fetch_log_%1.txt 2>&1
echo Done! Check price_fetch_log_%1.txt for results.
