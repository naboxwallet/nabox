# Security Policy

Nabox is a self-custody, multi-chain Web3 wallet. Because malicious clones and tampered installers are a primary threat to cryptocurrency users, **always verify download sources and package checksums** before installing or updating Nabox Wallet.

---

## Official Download Channels

Only install Nabox Wallet from the official channels listed below or via [https://nabox.io](https://nabox.io):

| Platform | Official Channel | Identifier / Host |
| :--- | :--- | :--- |
| **Android** | [Google Play](https://play.google.com/store/apps/details?id=com.wallet.nabox) | Package ID: `com.wallet.nabox` |
| **Android APK** | [Official APK Releases](./README.md#android) | `files.nabox.io` (`v4.0.0+`) · Legacy `v3.x`: `nabox-apk.oss-cn-hongkong.aliyuncs.com` |
| **iOS** | [App Store](https://apps.apple.com/us/app/nabox-wallet/id6443821021) | Apple App ID: `id6443821021` |
| **iOS Beta** | [TestFlight](https://testflight.apple.com/join/P3ASFT8F) | Public Invite Code: `P3ASFT8F` |
| **Chrome Extension** | [Chrome Web Store](https://chromewebstore.google.com/detail/nabox-wallet/nknhiehlklippafakaeklbeglecifhad) | Extension ID: `nknhiehlklippafakaeklbeglecifhad` |

> **Warning:** Never download Nabox `.apk` files from third-party file-sharing sites, social media DMs, or unverified mirror links.

---

## Verifying Android APK Checksums

Every Android release starting from **`v4.0.0`** includes a **`SHA-256`** cryptographic digest in both [README.md](./README.md) and [android.md](./android.md).

After downloading the `.apk` file, compute its local `SHA-256` hash and confirm it matches the published value **character-for-character**:

- **macOS**
  ```bash
  shasum -a 256 Nabox_<version>.apk
  ```
- **Linux**
  ```bash
  sha256sum Nabox_<version>.apk
  ```
- **Windows (PowerShell)**
  ```powershell
  Get-FileHash .\Nabox_<version>.apk -Algorithm SHA256
  ```

### Legacy `v3.x` Checksums

Releases prior to `v4.0.0` (`v3.0.0`–`v3.3.14`) published **`MD5`** checksums. Because MD5 is cryptographically weak, it is retained **strictly for historical archive reference**. Always upgrade to and verify **`v4.0.0+`** packages using **`SHA-256`**.

---

## Anti-Phishing Guidelines

- Nabox is **non-custodial**. Your mnemonic recovery phrase, private keys, and keystore backups are stored only on your device.
- **Nabox team members, moderators, and support staff will NEVER:**
  - Ask you for your mnemonic phrase, private key, keystore file, or wallet password.
  - Direct-message you first with "verification", "airdrop claim", or "wallet sync" links.
  - Ask you to install unverified `.apk` or browser extension `.zip`/`.crx` files outside official channels.

---

## Reporting a Vulnerability

If you discover a security vulnerability in Nabox Wallet, release distribution infrastructure, or checksum records in this repository:

1. **Report privately** via [GitHub Security Advisories](https://github.com/naboxwallet/nabox/security/advisories/new).
2. **Do not** open a public GitHub issue for unpatched security vulnerabilities.
3. Include clear reproduction steps, affected platform/version, and potential impact so the security team can triage promptly.
