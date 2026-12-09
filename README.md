<p align="center">
  <a href="https://nabox.io">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="./logo-white.svg">
      <source media="(prefers-color-scheme: light)" srcset="./logo-black.svg">
      <img alt="Nabox Wallet" src="./logo-black.svg" width="240">
    </picture>
  </a>
</p>

<p align="center">
  <strong>Official Release Hub for Nabox Wallet</strong> — Multi-chain Web3 Wallet across Android, iOS, and Browser Extension.
</p>

<p align="center">
  <a href="https://nabox.io"><img alt="Website" src="https://img.shields.io/badge/Website-nabox.io-2ac98b?style=flat-square"></a>
  <a href="./android.md"><img alt="Android" src="https://img.shields.io/badge/Android-v4.0.2-2ac98b?style=flat-square"></a>
  <a href="./ios.md"><img alt="iOS" src="https://img.shields.io/badge/iOS-v4.0.2-2ac98b?style=flat-square"></a>
  <a href="./extension.md"><img alt="Chrome Extension" src="https://img.shields.io/badge/Extension-v1.4.48-2ac98b?style=flat-square"></a>
  <a href="./SECURITY.md"><img alt="Security Policy" src="https://img.shields.io/badge/Security-Policy-323a38?style=flat-square"></a>
</p>

---

## Quick Overview

| Platform | Latest Version | Release Date | Official Channels | Verification | Release History |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **Android** | `v4.0.2` | `2026-12-08` | [Google Play](https://play.google.com/store/apps/details?id=com.wallet.nabox) · [Android APK](https://files.nabox.io/android/Nabox_4.0.2-bd19c99.apk) | SHA-256 (`v4.0.0+`) | [android.md](./android.md) |
| **iOS** | `v4.0.2` | `2026-12-08` | [App Store](https://apps.apple.com/us/app/nabox-wallet/id6443821021) · [TestFlight](https://testflight.apple.com/join/P3ASFT8F) | Apple Store / TestFlight | [ios.md](./ios.md) |
| **Chrome Extension** | `v1.4.48` | `2026-11-28` | [Chrome Web Store](https://chromewebstore.google.com/detail/nabox-wallet/nknhiehlklippafakaeklbeglecifhad) | Extension ID `nknhiehlklippafakaeklbeglecifhad` | [extension.md](./extension.md) |

---

## Latest Releases

### Android

- **Version:** `v4.0.2`
- **Release Date:** 2026-12-08
- **Download:** [Google Play](https://play.google.com/store/apps/details?id=com.wallet.nabox) · [Android APK](https://files.nabox.io/android/Nabox_4.0.2-bd19c99.apk)
- **SHA-256:** `7cb80bfbff0579586040f7472e5bf7ef8f36ea75fe741b64e18cf4262475000b`

**Changelog**

- **Add:** Added wallet tools for token approval management, offline signing, account encryption, and two-factor authentication codes
- **Add:** Expanded multi-chain offline signing for watch-only accounts
- **Optimize:** Improved Safe Apps, asset discovery, spam filtering, and chat stability
- **Fix:** Fixed bugs reported by the community

[View full Android release history →](./android.md)

---

### iOS

- **Version:** `v4.0.2`
- **Release Date:** 2026-12-08
- **Download:** [App Store](https://apps.apple.com/us/app/nabox-wallet/id6443821021) · [TestFlight](https://testflight.apple.com/join/P3ASFT8F)

**Changelog**

- **Add:** Added wallet tools for token approval management, offline signing, account encryption, and two-factor authentication codes
- **Add:** Expanded multi-chain offline signing for watch-only accounts
- **Optimize:** Improved Safe Apps, asset discovery, spam filtering, and chat stability
- **Fix:** Fixed bugs reported by the community

[View full iOS release history →](./ios.md)

---

### Chrome Extension

- **Version:** `v1.4.48`
- **Release Date:** 2026-11-28
- **Download:** [Chrome Web Store](https://chromewebstore.google.com/detail/nabox-wallet/nknhiehlklippafakaeklbeglecifhad)

**Changelog**

- **Maintenance:** Routine stability improvements and bug fixes (Chrome Web Store build `01c74794`)

[View full Chrome Extension release history →](./extension.md)

---

## Security & APK Verification

> **Warning:** Always download Nabox Wallet exclusively from [nabox.io](https://nabox.io) or the official store links and verified checksums published in this repository. Nabox team members will **never** ask for your recovery phrase, private keys, or keystore password.

Before installing a sideloaded Android `.apk`, verify its `SHA-256` digest against the checksum listed above:

**macOS**
```bash
shasum -a 256 Nabox_4.0.2-bd19c99.apk
```

**Linux**
```bash
sha256sum Nabox_4.0.2-bd19c99.apk
```

**Windows (PowerShell)**
```powershell
Get-FileHash .\Nabox_4.0.2-bd19c99.apk -Algorithm SHA256
```

The output hash must match the published `SHA-256` value character-for-character. See [SECURITY.md](./SECURITY.md) for full verification guidelines, legacy `v3.x` MD5 archival notes, and vulnerability reporting.

---

## Official Links & Community

- **Website:** [https://nabox.io](https://nabox.io)
- **GitHub Organization:** [https://github.com/naboxwallet](https://github.com/naboxwallet)
- **X (Twitter):** [https://x.com/naboxwallet](https://x.com/naboxwallet)
- **Telegram:** [https://t.me/naboxcommunity](https://t.me/naboxcommunity)
- **Discord:** [https://discord.gg/mQVXZJXMkn](https://discord.gg/mQVXZJXMkn)

---

<sub>Maintainers: see <a href="./CONTRIBUTING.md">CONTRIBUTING.md</a> for release log conventions and automated validation rules.</sub>
