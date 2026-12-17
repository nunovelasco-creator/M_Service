#!/usr/bin/env python3
"""Verify the SDK-free M_Service archive and generate catalog metadata."""
import hashlib, json, os, shutil, sys, tarfile
from pathlib import Path
root = Path(__file__).resolve().parents[1]
up = Path(sys.argv[1]).resolve()
spec = json.loads((root / "apps/service/app.json").read_text())
assert spec["id"] == "service" and spec["title"] == "M_Service"
v = spec["version"]
out = root / "release"
out.mkdir(exist_ok=True)
pkg = out / f"service@{v}.tgz"
icon = out / "service.png"
shutil.copyfile(up / "dist" / pkg.name, pkg)
shutil.copyfile(root / "apps/service/icon.png", icon)
with tarfile.open(pkg, "r:gz") as a:
    names = set(a.getnames())
    assert not any("oap-sdk" in n for n in names)
    assert {"package/LICENSE", "package/rhmiData/application.json", "package/package.json"} <= names
    manifest = json.load(a.extractfile("package/package.json"))
    assert manifest["name"] == "service" and manifest["version"] == v
    expected_icon = icon.read_bytes()
    assert a.extractfile("package/rhmiData/variantGroups/Common/images/service_icon.png").read() == expected_icon
    runtime = json.load(a.extractfile("package/javascript/kit/app-spec.json"))
    assert runtime["title"] == "M_Service"
    for src in (root / "apps/service").glob("*.js"):
        target = "app.js" if src.name == "main.js" else src.name
        actual = a.extractfile("package/javascript/" + target).read()
        expected = src.read_bytes()
        if target == "app.js" and actual != expected:
            assert actual.endswith(expected), "Main source changed in builder"
            prefix = actual[:-len(expected)].decode("utf-8")
            assert prefix.endswith("\n") and "\r" not in prefix and "\u2028" not in prefix and "\u2029" not in prefix
            assert all(line.startswith("// ") for line in prefix.split("\n")[:-1]), "Non-comment builder prefix"
        else:
            assert actual == expected, target
sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
url = f"https://github.com/{os.environ['GITHUB_REPOSITORY']}/releases/download/v{v}/"
entry = {"id":"service","kind":"app","title":"M_Service","version":v,
         "description":spec["description"]+" | M_Service branding. Experimental; test parked.",
         "author":"cauliflowermossgrape and contributors; M_Service adaptation by nunovelasco-creator",
         "requires":spec["requires"],"mguHmi":["ID7"],"uninstallable":True,
         "texts":spec.get("texts",{}),
         "artifact":{"name":pkg.name,"size":pkg.stat().st_size,"sha256":sha(pkg),"url":url+f"service%40{v}.tgz"},
         "icon":url+icon.name,"iconSha256":sha(icon)}
(out / "catalog.json").write_text(json.dumps({"schema":2,"components":[entry]},indent=2,ensure_ascii=False)+"\n")
print("SDK-free package and catalog verified")
