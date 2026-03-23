"""Search all Jan and Feb 2026 NAV packages for anything related to 0.91855948 or Due to Affiliates."""
import os, sys, openpyxl, zipfile, tempfile, shutil
sys.stdout.reconfigure(encoding='utf-8', errors='replace')

pwd = "ab$rxoIfJq"
NAV_BASE = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026"

TARGET_VALUES = [0.91855948, 0.9185, 0.919, 0.918, 0.92]
KEYWORDS = ['affiliate', 'due to', 'reimburs', '22007', 'inter-company', 'intercompany', 'related party']

def value_match(v, targets):
    if v is None:
        return False
    try:
        fv = float(v)
        for t in targets:
            if abs(abs(fv) - t) < 0.001:
                return True
    except (ValueError, TypeError):
        pass
    return False

def keyword_match(v, keywords):
    if v is None:
        return False
    sv = str(v).lower()
    for kw in keywords:
        if kw in sv:
            return True
    return False

for month_dir in ["Jan", "Feb"]:
    nav_dir = os.path.join(NAV_BASE, month_dir)
    if not os.path.exists(nav_dir):
        continue

    print(f"\n{'#'*100}")
    print(f"# SEARCHING {month_dir} 2026 NAV PACKAGES")
    print(f"{'#'*100}")

    for fn in sorted(os.listdir(nav_dir)):
        if not fn.endswith('.zip'):
            continue

        zip_path = os.path.join(nav_dir, fn)
        extract_dir = os.path.join(tempfile.gettempdir(), f"search_aff_{month_dir}_{fn.replace(' ', '_').replace('.zip','')}")
        if os.path.exists(extract_dir):
            shutil.rmtree(extract_dir)
        os.makedirs(extract_dir)

        try:
            with zipfile.ZipFile(zip_path, 'r') as z:
                try:
                    z.extractall(extract_dir, pwd=pwd.encode())
                except RuntimeError:
                    z.extractall(extract_dir)
        except Exception as e:
            print(f"  ERROR extracting {fn}: {e}")
            continue

        found_something = False
        for root, dirs, files in os.walk(extract_dir):
            for f2 in files:
                if not f2.lower().endswith(('.xlsx', '.xlsm')) or f2.startswith('~$'):
                    continue
                fp = os.path.join(root, f2)
                try:
                    wb = openpyxl.load_workbook(fp, data_only=True, read_only=True)
                    for sn in wb.sheetnames:
                        ws = wb[sn]
                        for r in range(1, 200):
                            row_has_keyword = False
                            row_has_value = False
                            row_vals = []
                            for c in range(1, 25):
                                v = ws.cell(row=r, column=c).value
                                if v is not None:
                                    row_vals.append(f"C{c}={v}")
                                    if keyword_match(v, KEYWORDS):
                                        row_has_keyword = True
                                    if value_match(v, TARGET_VALUES):
                                        row_has_value = True

                            if (row_has_keyword or row_has_value) and row_vals:
                                if not found_something:
                                    print(f"\n{'='*80}")
                                    print(f"  ZIP: {fn}")
                                    found_something = True
                                tag = ""
                                if row_has_keyword and row_has_value:
                                    tag = " *** KEYWORD + VALUE MATCH ***"
                                elif row_has_value:
                                    tag = " ** VALUE MATCH **"
                                else:
                                    tag = " [keyword]"
                                print(f"  {f2} | Sheet: {sn} | Row {r}{tag}")
                                print(f"    {row_vals}")
                    wb.close()
                except Exception as e:
                    pass

        if not found_something:
            print(f"  {fn}: nothing found")

        shutil.rmtree(extract_dir, ignore_errors=True)

print("\n\nDone.")
