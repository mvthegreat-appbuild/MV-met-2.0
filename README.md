name: Build APK
on:
  push:
  workflow_dispatch:
jobs:
  build:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: 20
      - uses: actions/setup-java@v4
        with:
          distribution: temurin
          java-version: 17
      - name: Prepare web app
        run: |
          mkdir -p www
          cp "$(ls *.html | head -n 1)" www/index.html
          python3 - <<'PY'
          import re
          p='www/index.html'
          s=open(p,encoding='utf-8').read()
          old=re.search(r'function download\(name,data,type\)\{.*?\}\n',s,re.S).group(0)
          new='async function download(name,data,type){const P=window.Capacitor&&Capacitor.Plugins;if(window.Capacitor&&Capacitor.isNativePlatform&&Capacitor.isNativePlatform()&&P&&P.Filesystem&&P.Share){try{const r=await P.Filesystem.writeFile({path:name,data:data,directory:"CACHE",encoding:"utf8"});await P.Share.share({title:name,url:r.uri,dialogTitle:name});return}catch(e){if(e&&/cancel/i.test(e.message||""))return;alert("Export failed: "+(e.message||e));return}}let a=document.createElement("a"),u=URL.createObjectURL(new Blob([data],{type}));a.href=u;a.download=name;a.click();URL.revokeObjectURL(u)}\n'
          s=s.replace(old,new)
          open(p,'w',encoding='utf-8').write(s)
          PY
      - run: npm install --no-audit --no-fund
      - run: npx cap add android
      - run: cd android && chmod +x gradlew && ./gradlew assembleDebug
      - uses: actions/upload-artifact@v4
        with:
          name: MV-MET-apk
          path: android/app/build/outputs/apk/debug/app-debug.apk
