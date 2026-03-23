import os, zipfile

nav_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"
pwd = "ab$rxoIfJq"

for f in sorted(os.listdir(nav_dir)):
    if not f.endswith('.zip'):
        continue
    print(f"\n{'='*80}")
    print(f"PACKAGE: {f}")
    print(f"{'='*80}")
    zip_path = os.path.join(nav_dir, f)
    try:
        with zipfile.ZipFile(zip_path, 'r') as z:
            for info in z.infolist():
                print(f"  {info.filename}  ({info.file_size:,} bytes)")
    except Exception as e:
        print(f"  ERROR: {e}")

jan_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Jan"
if os.path.exists(jan_dir):
    print(f"\n\n{'#'*80}")
    print("JANUARY 2026 PACKAGES")
    print(f"{'#'*80}")
    for f in sorted(os.listdir(jan_dir)):
        if not f.endswith('.zip'):
            continue
        print(f"\n  {f}")
        zip_path = os.path.join(jan_dir, f)
        try:
            with zipfile.ZipFile(zip_path, 'r') as z:
                for info in z.infolist():
                    print(f"    {info.filename}  ({info.file_size:,} bytes)")
        except Exception as e:
            print(f"    ERROR: {e}")

dec_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2025\Dec"
if os.path.exists(dec_dir):
    print(f"\n\n{'#'*80}")
    print("DECEMBER 2025 PACKAGES")
    print(f"{'#'*80}")
    for f in sorted(os.listdir(dec_dir)):
        if not f.endswith('.zip'):
            continue
        print(f"\n  {f}")
        zip_path = os.path.join(dec_dir, f)
        try:
            with zipfile.ZipFile(zip_path, 'r') as z:
                for info in z.infolist():
                    print(f"    {info.filename}  ({info.file_size:,} bytes)")
        except Exception as e:
            print(f"    ERROR: {e}")
