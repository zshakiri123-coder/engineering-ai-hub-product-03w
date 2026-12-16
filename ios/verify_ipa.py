from pathlib import Path
import zipfile, plistlib
ipas = list(Path("build/ios/ipa").glob("*.ipa"))
assert len(ipas) == 1, f"Expected one IPA, found {ipas}"
with zipfile.ZipFile(ipas[0]) as z:
    paths = [n for n in z.namelist() if n.startswith("Payload/") and n.endswith(".app/Info.plist") and n.count("/") == 2]
    assert len(paths) == 1, paths
    info = plistlib.loads(z.read(paths[0]))
    orientations = {"UIInterfaceOrientationPortrait", "UIInterfaceOrientationPortraitUpsideDown", "UIInterfaceOrientationLandscapeLeft", "UIInterfaceOrientationLandscapeRight"}
    for key in ("UISupportedInterfaceOrientations", "UISupportedInterfaceOrientations~ipad"):
        assert set(info.get(key, [])) == orientations, (key, info.get(key))
    assert info["CFBundleIdentifier"] == "com.zshakiri.sitecontrol", info["CFBundleIdentifier"]
    assert str(info["CFBundleVersion"]) == "4", info["CFBundleVersion"]
    assert set(info["UIDeviceFamily"]) == {1, 2}, info["UIDeviceFamily"]
    assert info.get("NSCameraUsageDescription")
    assert info.get("NSPhotoLibraryUsageDescription")
    print("IPA preflight PASS: bundle ID, build number, universal device family and four orientations")
