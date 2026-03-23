import zipfile, os, tempfile

zip_path = r'c:\Users\DanPeterson\Downloads\20260228_53450_NavPortalPackage.zip'
out_dir = os.path.join(tempfile.gettempdir(), 'nav_package_53450')
os.makedirs(out_dir, exist_ok=True)

try:
    with zipfile.ZipFile(zip_path, 'r') as zf:
        zf.extractall(out_dir)
        print('Extracted without password')
        for f in zf.namelist():
            print(f'  {f}')
except RuntimeError:
    pwd = 'ab$rxoIfJq'
    with zipfile.ZipFile(zip_path, 'r') as zf:
        zf.extractall(out_dir, pwd=pwd.encode())
        print('Extracted with password')
        for f in zf.namelist():
            print(f'  {f}')

print(f'\nExtracted to: {out_dir}')
