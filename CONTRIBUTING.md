# Contributing & Release Log Standards

This repository is the official public release hub for **Nabox Wallet** (`Android`, `iOS`, and `Chrome Extension`). All release entries must follow a single unified schema enforced automatically by CI.

---

## Unified Release Entry Format

Both [`README.md`](./README.md) (latest release per platform) and the full platform logs ([`android.md`](./android.md), [`ios.md`](./ios.md), [`extension.md`](./extension.md)) use the same structured format:

- Version headings use lowercase `v` semantic versioning: `## vX.Y.Z` (in platform files) and `### <Platform>` with `- **Version:** \`vX.Y.Z\`` (in `README.md`).
- Release dates use ISO-8601 `YYYY-MM-DD`.
- Android `v4.0.0+` releases require a 64-character lowercase `SHA-256` checksum.
- Changelog lines use bold ASCII tags:
  - `- **Add:** ...`
  - `- **Optimize:** ...`
  - `- **Fix:** ...`
  - `- **Security:** ...`
  - `- **Remove:** ...`
  - `- **Maintenance:** ...`

See [`.github/release_template.md`](./.github/release_template.md) for copy-pasteable templates for each platform.

---

## Publishing a New Release

1. **Clone or connect via SSH:**
   ```bash
   git clone git@github.com:naboxwallet/nabox.git
   ```
2. **Compute the Android APK SHA-256** (for Android releases):
   ```bash
   shasum -a 256 Nabox_<version>-<commit>.apk
   ```
3. **Update both files together:**
   - Prepend the new release block at the top of [`android.md`](./android.md), [`ios.md`](./ios.md), or [`extension.md`](./extension.md).
   - Update the matching platform section, **Quick Overview** table, and APK verification example in [`README.md`](./README.md).
4. **Validate formatting and sync locally before committing:**
   ```bash
   python3 scripts/validate_releases.py
   ```
   Optional live link check:
   ```bash
   python3 scripts/validate_releases.py --check-urls
   ```
5. **Commit and push:**
   Ensure your commit author is configured properly, then push to `main` (or open a pull request).
