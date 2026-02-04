@echo off
setlocal
set "ROOT=G:\Shared drives\Financial Ops Documents\Dans Folder\Quantity Walk\Bitmex"
set "WS=C:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L"

mkdir "%ROOT%\2025" 2>nul
mkdir "%ROOT%\2026" 2>nul

move "%ROOT%\1. Bitmex - Jan" "%ROOT%\2025\" 2>nul
move "%ROOT%\2. Bitmex - Feb" "%ROOT%\2025\" 2>nul
move "%ROOT%\3. Bitmex - Mar" "%ROOT%\2025\" 2>nul
move "%ROOT%\4. Bitmex - Apr" "%ROOT%\2025\" 2>nul
move "%ROOT%\5. Bitmex - May" "%ROOT%\2025\" 2>nul
move "%ROOT%\6. Bitmex - Jun" "%ROOT%\2025\" 2>nul
move "%ROOT%\7. Bitmex - Jul" "%ROOT%\2025\" 2>nul
move "%ROOT%\8. Bitmex - Aug" "%ROOT%\2025\" 2>nul
move "%ROOT%\9. Bitmex - Sep" "%ROOT%\2025\" 2>nul
move "%ROOT%\10. Bitmex - Oct" "%ROOT%\2025\" 2>nul
move "%ROOT%\11. Bitmex - Nov" "%ROOT%\2025\" 2>nul

mkdir "%ROOT%\2025\12. Bitmex - Dec" 2>nul
mkdir "%ROOT%\2025\12. Bitmex - Dec\Raw Files" 2>nul
mkdir "%ROOT%\2026\1. Bitmex - Jan" 2>nul
mkdir "%ROOT%\2026\1. Bitmex - Jan\Raw Files" 2>nul

copy /Y "%WS%\outputs\Dec25\Bitmex Quantity Walk Dec25 -V13 (manual).xlsx" "%ROOT%\2025\12. Bitmex - Dec\"
copy /Y "%WS%\outputs\Jan26\Bitmex Quantity Walk Jan26 -V13 (manual).xlsx" "%ROOT%\2026\1. Bitmex - Jan\"
copy /Y "%WS%\Bitmex\Raw File Inputs\Dec25\Raw Files\*.csv" "%ROOT%\2025\12. Bitmex - Dec\Raw Files\"
copy /Y "%WS%\Bitmex\Raw File Inputs\Jan26\Raw Files\*.csv" "%ROOT%\2026\1. Bitmex - Jan\Raw Files\"

echo Done. Check %ROOT%\2025 and %ROOT%\2026
endlocal
