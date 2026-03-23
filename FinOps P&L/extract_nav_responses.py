import zipfile, os, tempfile, shutil

pwd = "ab$rxoIfJq"

print("="*80)
print("ATTACHMENT 1: API Data & Calculations (4:37 AM response)")
print("="*80)

zip1 = r"C:\Users\DanPeterson\Downloads\AttachedFiles03042026150726012 (1).zip"
dir1 = os.path.join(tempfile.gettempdir(), "nav_api_data")
if os.path.exists(dir1):
    shutil.rmtree(dir1)
os.makedirs(dir1)

try:
    with zipfile.ZipFile(zip1, 'r') as z:
        z.extractall(dir1, pwd=pwd.encode())
        print("Files extracted (with password):")
        for f in z.namelist():
            print(f"  {f}  ({z.getinfo(f).file_size} bytes)")
except RuntimeError:
    with zipfile.ZipFile(zip1, 'r') as z:
        z.extractall(dir1)
        print("Files extracted (no password):")
        for f in z.namelist():
            print(f"  {f}  ({z.getinfo(f).file_size} bytes)")

for root, dirs, files in os.walk(dir1):
    for f in files:
        fp = os.path.join(root, f)
        print(f"\n  Full path: {fp}")
        print(f"  Size: {os.path.getsize(fp)} bytes")

print("\n" + "="*80)
print("ATTACHMENT 2: Updated DH BTC Report (7:25 AM response)")
print("="*80)

zip2 = r"C:\Users\DanPeterson\Downloads\AttachedFiles03042026175522801 (1).zip"
dir2 = os.path.join(tempfile.gettempdir(), "nav_dh_updated")
if os.path.exists(dir2):
    shutil.rmtree(dir2)
os.makedirs(dir2)

try:
    with zipfile.ZipFile(zip2, 'r') as z:
        z.extractall(dir2, pwd=pwd.encode())
        print("Files extracted (with password):")
        for f in z.namelist():
            print(f"  {f}  ({z.getinfo(f).file_size} bytes)")
except RuntimeError:
    with zipfile.ZipFile(zip2, 'r') as z:
        z.extractall(dir2)
        print("Files extracted (no password):")
        for f in z.namelist():
            print(f"  {f}  ({z.getinfo(f).file_size} bytes)")

for root, dirs, files in os.walk(dir2):
    for f in files:
        fp = os.path.join(root, f)
        print(f"\n  Full path: {fp}")
        print(f"  Size: {os.path.getsize(fp)} bytes")

print("\nDone extracting both attachments.")
