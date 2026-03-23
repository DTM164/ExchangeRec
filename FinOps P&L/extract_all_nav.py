import zipfile, os, tempfile

packages = {
    'trend': r'G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb\20260228_123013_XCOF Trend_NavPortalPackage.zip',
    'trend_eth': r'G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb\20260228_155534_XCOFTrend ETH_NavPortalPackage.zip',
    'trend_sol': r'G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb\20260228_161205_XCOFTrend SOL_NavPortalPackage.zip',
}

pwd = 'ab$rxoIfJq'

for name, path in packages.items():
    out_dir = os.path.join(tempfile.gettempdir(), f'nav_package_{name}')
    os.makedirs(out_dir, exist_ok=True)
    try:
        with zipfile.ZipFile(path, 'r') as zf:
            try:
                zf.extractall(out_dir)
                print(f'{name}: Extracted without password to {out_dir}')
            except RuntimeError:
                zf.extractall(out_dir, pwd=pwd.encode())
                print(f'{name}: Extracted with password to {out_dir}')
    except Exception as e:
        print(f'{name}: ERROR - {e}')
