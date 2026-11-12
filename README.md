MV MET - Android app (Capacitor)

GET THE APK (no Android Studio needed):
1. Create a free GitHub account and a NEW PRIVATE repository.
2. Upload everything in this folder (keep the .github folder).
3. Open the repo > Actions tab > "Build APK" > wait ~5 min.
4. Open the finished run > Artifacts > download "MV-MET-apk", unzip -> app-debug.apk
5. Copy to your phone, tap to install (allow "install unknown apps").

Or with Android Studio: npm install, npx cap sync android, npx cap open android, Build > Build APK.

Your data stays on the phone. Use Settings > Export JSON to back it up regularly.
Edit www/index.html to change the app, then rebuild.
