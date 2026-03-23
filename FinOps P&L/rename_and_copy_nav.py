import shutil, os

feb_dir = r"G:\Shared drives\XBTO Crypto Opportunities Fund SAC Ltd\XCOF NAV Packages\2026\Feb"
downloads = r"c:\Users\DanPeterson\Downloads"

# Step 1: Copy Diamond Hands from Downloads to Feb folder
src_dh = os.path.join(downloads, "20260228_126309_XCOF Diamond_NavPortalPackage.zip")
dst_dh = os.path.join(feb_dir, "20260228_126309_XCOF Diamond_NavPortalPackage.zip")
shutil.copy2(src_dh, dst_dh)
print(f"Copied DH BTC to Feb folder")

# Step 2: Rename all files for consistency
# Convention (matching Jan): 20260228_XCOF [Fund Name]_NavPortalPackage.zip
renames = {
    "20260231_XCOF Original USD_NavPortalPackage.zip": "20260228_XCOF Original USD_NavPortalPackage.zip",
    "20260228_123013_XCOF Trend_NavPortalPackage.zip": "20260228_XCOF Trend USD_NavPortalPackage.zip",
    "20260228_155534_XCOFTrend ETH_NavPortalPackage.zip": "20260228_XCOF Trend ETH_NavPortalPackage.zip",
    "20260228_161205_XCOFTrend SOL_NavPortalPackage.zip": "20260228_XCOF Trend SOL_NavPortalPackage.zip",
    "20260228_126309_XCOF Diamond_NavPortalPackage.zip": "20260228_XCOF DH BTC_NavPortalPackage.zip",
}

for old_name, new_name in renames.items():
    old_path = os.path.join(feb_dir, old_name)
    new_path = os.path.join(feb_dir, new_name)
    if os.path.exists(old_path):
        if old_path != new_path:
            os.rename(old_path, new_path)
            print(f"  Renamed: {old_name}")
            print(f"       -> {new_name}")
        else:
            print(f"  Already named correctly: {old_name}")
    else:
        print(f"  NOT FOUND: {old_name}")

# Step 3: Verify final state
print("\nFinal folder contents:")
for f in sorted(os.listdir(feb_dir)):
    sz = os.path.getsize(os.path.join(feb_dir, f))
    print(f"  {f}  ({sz:,} bytes)")
