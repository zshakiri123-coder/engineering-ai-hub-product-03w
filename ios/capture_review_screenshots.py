import json, subprocess, re, time
from pathlib import Path
def run(*args):
    return subprocess.check_output(args, text=True)
def sim(*args):
    return run("xcrun","simctl",*args)
devices=json.loads(sim("list","devices","available","-j"))["devices"]
types=json.loads(sim("list","devicetypes","-j"))["devicetypes"]
runtimes=json.loads(sim("list","runtimes","-j"))["runtimes"]
out=Path("app-store/screenshots").resolve()
out.mkdir(parents=True,exist_ok=True)
app=Path("review-sim/Build/Products/Debug-iphonesimulator/SiteControl.app").resolve()
assert app.is_dir(), app
def phone(name):
    return bool(re.fullmatch(r"iPhone (?:14|15|16|17|18)(?: Pro)?",name)) and name not in ("iPhone 14",)
def pad(name):
    return "iPad" in name and bool(re.search(r"(?:13|12[.]9)[ -]*inch",name,re.I))
def select(predicate):
    options=[(d["name"],d["udid"]) for ds in devices.values() for d in ds if predicate(d["name"]) and d.get("isAvailable",True)]
    if options:
        return sorted(options,reverse=True)[0]
    eligible=[t for t in types if predicate(t["name"])]
    eligible.sort(key=lambda t:t["name"],reverse=True)
    rt=[x for x in runtimes if x.get("isAvailable",True) and x["identifier"].startswith("com.apple.CoreSimulator.SimRuntime.iOS-")]
    assert eligible and rt, "No matching simulator device or iOS runtime"
    t=eligible[0]
    return t["name"],sim("create","Site Control Review "+t["name"],t["identifier"],rt[-1]["identifier"]).strip()
for label,predicate,accepted in [("iPhone",phone,{(1179,2556),(1206,2622)}),("iPad13",pad,{(2064,2752),(2048,2732)})]:
    name,udid=select(predicate)
    print("Capturing actual app:",name,flush=True)
    subprocess.run(["xcrun","simctl","boot",udid],check=False)
    sim("bootstatus",udid,"-b")
    sim("install",udid,str(app))
    subprocess.run(["xcrun","simctl","status_bar",udid,"override","--time","9:41","--batteryState","charged","--batteryLevel","100"],check=False)
    sim("launch",udid,"com.zshakiri.sitecontrol","-SiteControlScreenshotEnglish")
    time.sleep(12)
    png=out/(label+"-Home.png")
    jpg=out/(label+"-Home.jpg")
    sim("io",udid,"screenshot","--type=png",str(png))
    dims=run("sips","-g","pixelWidth","-g","pixelHeight",str(png))
    w=int(re.search(r"pixelWidth:\s*(\d+)",dims).group(1))
    h=int(re.search(r"pixelHeight:\s*(\d+)",dims).group(1))
    assert (w,h) in accepted,(label,name,w,h)
    run("sips","-s","format","jpeg","-s","formatOptions","best",str(png),"--out",str(jpg))
    png.unlink()
    print("Screenshot dimension PASS:",label,w,h,flush=True)
    sim("shutdown",udid)
