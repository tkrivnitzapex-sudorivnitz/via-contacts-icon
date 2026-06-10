# Via Browser — Contacts Icon Build

An **unofficial, re-iconed build** of the [Via Browser](https://viayoo.com/) (`mark.via.gp`, v7.1.0).
The only change versus the official APK is the **launcher icon**, which has been replaced with a
**Contacts** glyph on a **white background**. No code was modified.

## Download

➡️ **[Download `Via-Contacts-7.1.0.apk`](../../releases/latest)** (from the Releases page)

| | |
|---|---|
| Package | `mark.via.gp` |
| Version | 7.1.0 (versionCode 20260410) |
| Min Android | 4.4 (API 19) |
| Target Android | 15 (API 35) |
| ABIs | **None / universal** (no native libraries) |
| Signature | v1 + v2 + v3 (self-signed) |

### Icon preview

![icon preview](assets/icon-preview.png)

## Qualcomm Snapdragon 215 (QM215) compatibility

This build runs on a Snapdragon 215 device with no special handling:

- The app contains **zero native libraries** (`.so` files) — it is pure Java/Kotlin running on the
  system WebView, so there are **no CPU/ABI constraints** (armeabi-v7a / arm64-v8a are both irrelevant).
- **minSdk is API 19 (Android 4.4)**, comfortably below the Android 8.1–10 (Go edition) builds that
  ship on QM215 devices.

Nothing about the icon swap changes any of this — the original app bytecode is untouched.

## Installing

1. Copy the APK to the device.
2. Enable **Install unknown apps** for your file manager / browser.
3. Tap the APK to install.

> **Note:** Because this APK is re-signed with a personal key, it installs as a **standalone app**.
> If you already have the official Play Store / viayoo Via installed, uninstall it first (Android
> refuses to install an app with the same package name but a different signature).

## How it was built

1. Decoded the official `via-release.apk` with [Apktool](https://apktool.org/).
2. Replaced the adaptive-icon **foreground** drawable (`@drawable/cb`) with the Contacts glyph,
   centered within the adaptive safe-zone.
3. Kept the adaptive-icon **background** as the original `@android:color/white` (the white background).
4. Replaced the pre-Android-8 fallback `mipmap-xxhdpi/ic_launcher.png` with a white-background icon.
5. Removed the stale monochrome (themed-icon) reference to the old Via logo.
6. Rebuilt with Apktool, `zipalign`-ed, and signed with `apksigner` (v1+v2+v3).

The icon generation script is in [`assets/`](assets/) along with the source glyph.

## Credits & licensing

- **Icon:** "Contacts" icon (#14082) by **[Icons8](https://icons8.com/icon/14082/contacts)**.
  Icons8's free tier requires attribution — please keep this credit.
- **App:** *Via Browser* is © its developer ([viayoo.com](https://viayoo.com/) / `tuyafeng`).
  This is an unofficial personal rebuild that only changes the launcher icon; all app code and
  trademarks belong to the original author. Not affiliated with or endorsed by the Via developer.
