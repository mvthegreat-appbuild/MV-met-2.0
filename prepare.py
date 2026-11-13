import re, glob, os, json
src = sorted(glob.glob("*.html"))[0]
os.makedirs("www", exist_ok=True)
s = open(src, encoding="utf-8").read()
m = re.search(r'function download\(name,data,type\)\{.*?\}\n', s, re.S)
new = 'async function download(name,data,type){const P=window.Capacitor&&Capacitor.Plugins;if(window.Capacitor&&Capacitor.isNativePlatform&&Capacitor.isNativePlatform()&&P&&P.Filesystem&&P.Share){try{const r=await P.Filesystem.writeFile({path:name,data:data,directory:"CACHE",encoding:"utf8"});await P.Share.share({title:name,url:r.uri,dialogTitle:name});return}catch(e){if(e&&/cancel/i.test(e.message||""))return;alert("Export failed: "+(e.message||e));return}}let a=document.createElement("a"),u=URL.createObjectURL(new Blob([data],{type}));a.href=u;a.download=name;a.click();URL.revokeObjectURL(u)}\n'
if m:
    s = s.replace(m.group(0), new)
open("www/index.html", "w", encoding="utf-8").write(s)
print("web app ready from", src, "patched" if m else "NOT patched")
pkg = {"name": "mv-met", "version": "1.0.0", "private": True,
       "dependencies": {"@capacitor/android": "^6.2.0", "@capacitor/core": "^6.2.0", "@capacitor/filesystem": "^6.0.2", "@capacitor/share": "^6.0.2"},
       "devDependencies": {"@capacitor/cli": "^6.2.0"}}
json.dump(pkg, open("package.json", "w"))
