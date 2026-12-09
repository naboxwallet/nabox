#!/usr/bin/env python3
"""Validate release log formatting, checksums, and README sync for naboxwallet/nabox."""

from __future__ import annotations

import argparse
import datetime as dt
import pathlib
import re
import sys
import urllib.error
import urllib.request
from dataclasses import dataclass

ROOT = pathlib.Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "README.md",
    "android.md",
    "ios.md",
    "extension.md",
    "SECURITY.md",
    "CONTRIBUTING.md",
    "logo-black.svg",
    "logo-white.svg",
]

ALLOWED_TAGS = {"Add", "Optimize", "Fix", "Security", "Remove", "Maintenance"}
LINK_RE = re.compile(r"\[([^\]]+)\]\((https://[^)\s]+)\)")
BULLET_RE = re.compile(r"^- \*\*(" + "|".join(sorted(ALLOWED_TAGS)) + r"):\*\* (\S.*)$")
HEX64_RE = re.compile(r"^[0-9a-f]{64}$")
HEX32_RE = re.compile(r"^[0-9a-f]{32}$")
SEMVER_RE = re.compile(r"^(\d+)\.(\d+)\.(\d+)$")


@dataclass
class ParsedRelease:
    platform: str
    version: str
    release_date: str
    downloads: list[tuple[str, str]]
    checksum_algo: str | None
    checksum_value: str | None
    changelog: list[str]


def parse_semver(ver: str) -> tuple[int, int, int]:
    m = SEMVER_RE.match(ver)
    if not m:
        raise ValueError(f"Invalid semver: {ver!r}")
    return int(m.group(1)), int(m.group(2)), int(m.group(3))


def check_global_hygiene(filename: str, text: str, errors: list[str]) -> None:
    for idx, line in enumerate(text.splitlines(), 1):
        if line != line.rstrip():
            errors.append(f"{filename}:{idx}: trailing whitespace")
        if re.search(r"[：｜【】]", line):
            errors.append(f"{filename}:{idx}: fullwidth punctuation found: {line!r}")
        if "Naobx" in line or "WallectConnect" in line:
            errors.append(f"{filename}:{idx}: known typo found: {line!r}")
        if line.strip() == "-":
            errors.append(f"{filename}:{idx}: dangling empty bullet")
        for _, url in LINK_RE.findall(line):
            if "authuser=" in url or "hl=" in url:
                errors.append(f"{filename}:{idx}: personal query params in URL: {url}")


def parse_entry_body(
    filename: str,
    platform: str,
    version: str,
    body_lines: list[str],
    require_version_line: bool,
    errors: list[str],
) -> ParsedRelease | None:
    lines = [l for l in body_lines]
    while lines and lines[0] == "":
        lines.pop(0)
    while lines and lines[-1] == "":
        lines.pop()

    idx = 0
    if require_version_line:
        if idx >= len(lines):
            errors.append(f"{filename} ({platform}): empty release block")
            return None
        m_ver = re.match(r"^- \*\*Version:\*\* `v(\d+\.\d+\.\d+)`$", lines[idx])
        if not m_ver:
            errors.append(f"{filename} ({platform}): expected '- **Version:** `vX.Y.Z`', got {lines[idx]!r}")
            return None
        version = m_ver.group(1)
        idx += 1

    if idx >= len(lines):
        errors.append(f"{filename} v{version}: missing Release Date")
        return None
    m_date = re.match(r"^- \*\*Release Date:\*\* (\d{4}-\d{2}-\d{2})$", lines[idx])
    if not m_date:
        errors.append(f"{filename} v{version}: invalid Release Date line {lines[idx]!r}")
        return None
    release_date = m_date.group(1)
    try:
        dt.date.fromisoformat(release_date)
    except ValueError:
        errors.append(f"{filename} v{version}: invalid calendar date {release_date!r}")
    idx += 1

    if idx >= len(lines) or not lines[idx].startswith("- **Download:** "):
        errors.append(f"{filename} v{version}: missing '- **Download:**' line")
        return None
    downloads = LINK_RE.findall(lines[idx])
    if not downloads:
        errors.append(f"{filename} v{version}: no download links found in {lines[idx]!r}")
    idx += 1

    checksum_algo: str | None = None
    checksum_value: str | None = None
    if idx < len(lines) and (
        lines[idx].startswith("- **SHA-256:** ") or lines[idx].startswith("- **MD5 (Legacy):** ")
    ):
        m_sha = re.match(r"^- \*\*SHA-256:\*\* `([0-9a-f]+)`$", lines[idx])
        m_md5 = re.match(r"^- \*\*MD5 \(Legacy\):\*\* `([0-9a-f]+)`$", lines[idx])
        if m_sha:
            checksum_algo = "SHA-256"
            checksum_value = m_sha.group(1)
        elif m_md5:
            checksum_algo = "MD5"
            checksum_value = m_md5.group(1)
        else:
            errors.append(f"{filename} v{version}: malformed checksum line {lines[idx]!r}")
        idx += 1

    if platform == "android":
        ver_tuple = parse_semver(version)
        if ver_tuple >= (4, 0, 0):
            if checksum_algo != "SHA-256" or not checksum_value or not HEX64_RE.match(checksum_value):
                errors.append(f"{filename} v{version}: Android v4.0.0+ requires valid 64-hex SHA-256")
            if not any(url.startswith("https://files.nabox.io/android/") for _, url in downloads):
                errors.append(f"{filename} v{version}: Android v4.0.0+ must link APK on files.nabox.io")
        else:
            if checksum_algo != "MD5" or not checksum_value or not HEX32_RE.match(checksum_value):
                errors.append(f"{filename} v{version}: Legacy Android <4.0.0 requires valid 32-hex MD5")
            if not any(url.startswith("https://nabox-apk.oss-cn-hongkong.aliyuncs.com/") for _, url in downloads):
                errors.append(f"{filename} v{version}: Legacy Android <4.0.0 must link OSS APK")

    if idx >= len(lines) or lines[idx] != "":
        errors.append(f"{filename} v{version}: expected blank line before **Changelog**")
        return None
    idx += 1

    if idx >= len(lines) or lines[idx] != "**Changelog**":
        errors.append(f"{filename} v{version}: expected '**Changelog**', got {lines[idx:idx+1]}")
        return None
    idx += 1

    if idx >= len(lines) or lines[idx] != "":
        errors.append(f"{filename} v{version}: expected blank line after **Changelog**")
        return None
    idx += 1

    changelog = lines[idx:]
    if not changelog:
        errors.append(f"{filename} v{version}: empty changelog")
    for b in changelog:
        if not BULLET_RE.match(b):
            errors.append(f"{filename} v{version}: invalid changelog bullet format: {b!r}")

    return ParsedRelease(
        platform=platform,
        version=version,
        release_date=release_date,
        downloads=downloads,
        checksum_algo=checksum_algo,
        checksum_value=checksum_value,
        changelog=changelog,
    )


def validate_platform_file(filename: str, platform: str, errors: list[str]) -> list[ParsedRelease]:
    text = (ROOT / filename).read_text(encoding="utf-8")
    check_global_hygiene(filename, text, errors)
    lines = text.splitlines()

    if not lines or not lines[0].startswith("# "):
        errors.append(f"{filename}: missing H1 header")

    section_starts = [i for i, l in enumerate(lines) if l.startswith("## ")]
    if not section_starts:
        errors.append(f"{filename}: no '## vX.Y.Z' release sections found")
        return []

    parsed: list[ParsedRelease] = []
    seen_versions: set[str] = set()
    prev_tuple: tuple[int, int, int] | None = None

    for s_idx, start in enumerate(section_starts):
        end = section_starts[s_idx + 1] if s_idx + 1 < len(section_starts) else len(lines)
        hdr = lines[start]
        m = re.match(r"^## v(\d+\.\d+\.\d+)$", hdr)
        if not m:
            errors.append(f"{filename}:{start+1}: invalid version heading {hdr!r}, expected '## vX.Y.Z'")
            continue
        ver = m.group(1)
        if ver in seen_versions:
            errors.append(f"{filename}:{start+1}: duplicate version v{ver}")
        seen_versions.add(ver)

        ver_tuple = parse_semver(ver)
        if prev_tuple is not None and ver_tuple >= prev_tuple:
            errors.append(
                f"{filename}:{start+1}: version v{ver} is not strictly descending after {prev_tuple}"
            )
        prev_tuple = ver_tuple

        body = lines[start + 1 : end]
        # Strip trailing horizontal rule separator between entries
        while body and body[-1] in ("", "---"):
            body.pop()
        entry = parse_entry_body(filename, platform, ver, body, require_version_line=False, errors=errors)
        if entry:
            parsed.append(entry)

    return parsed


def validate_readme(latest_by_platform: dict[str, ParsedRelease], errors: list[str]) -> list[str]:
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    check_global_hygiene("README.md", text, errors)

    for required_snippet in [
        'srcset="./logo-white.svg"',
        'srcset="./logo-black.svg"',
        'alt="Nabox Wallet"',
        "## Quick Overview",
        "## Latest Releases",
        "## Security & APK Verification",
    ]:
        if required_snippet not in text:
            errors.append(f"README.md: missing required section/element {required_snippet!r}")

    lines = text.splitlines()
    # Validate Latest Releases subsections
    platform_map = {
        "### Android": "android",
        "### iOS": "ios",
        "### Chrome Extension": "extension",
    }
    urls_to_check: list[str] = []

    for heading, plat in platform_map.items():
        if heading not in lines:
            errors.append(f"README.md: missing '{heading}' subsection")
            continue
        start = lines.index(heading)
        # Find end at next --- or ##
        end = start + 1
        while end < len(lines) and lines[end] != "---" and not lines[end].startswith("## "):
            end += 1
        body = lines[start + 1 : end]
        # Last non-empty line should be the history link
        while body and body[-1] == "":
            body.pop()
        expected_hist = f"./{plat}.md"
        if not body or expected_hist not in body[-1]:
            errors.append(f"README.md ({plat}): expected release history link to {expected_hist}")
        else:
            body = body[:-1]

        entry = parse_entry_body("README.md", plat, "", body, require_version_line=True, errors=errors)
        if entry and plat in latest_by_platform:
            top = latest_by_platform[plat]
            if entry.version != top.version:
                errors.append(f"README.md ({plat}): v{entry.version} != {plat}.md top v{top.version}")
            if entry.release_date != top.release_date:
                errors.append(f"README.md ({plat}): date {entry.release_date} != {plat}.md date {top.release_date}")
            if entry.downloads != top.downloads:
                errors.append(f"README.md ({plat}): downloads mismatch with {plat}.md")
            if (entry.checksum_algo, entry.checksum_value) != (top.checksum_algo, top.checksum_value):
                errors.append(f"README.md ({plat}): checksum mismatch with {plat}.md")
            if entry.changelog != top.changelog:
                errors.append(f"README.md ({plat}): changelog bullets mismatch with {plat}.md")
            urls_to_check.extend(u for _, u in entry.downloads)

        # Verify Quick Overview table row matches latest version & date
        if plat in latest_by_platform:
            top = latest_by_platform[plat]
            row_prefix = {
                "android": "| **Android** |",
                "ios": "| **iOS** |",
                "extension": "| **Chrome Extension** |",
            }[plat]
            matching_rows = [l for l in lines if l.startswith(row_prefix)]
            if len(matching_rows) != 1:
                errors.append(f"README.md: expected 1 Quick Overview row for {plat}")
            elif f"`v{top.version}`" not in matching_rows[0] or f"`{top.release_date}`" not in matching_rows[0]:
                errors.append(f"README.md: Quick Overview row out of sync for {plat} v{top.version}")

            badge_prefix = {"android": "Android", "ios": "iOS", "extension": "Extension"}[plat]
            expected_badge = f"badge/{badge_prefix}-v{top.version}-"
            if expected_badge not in text:
                errors.append(f"README.md: top badge out of sync for {plat} (expected {expected_badge})")

    if "android" in latest_by_platform:
        apk_url = next(u for label, u in latest_by_platform["android"].downloads if "APK" in label)
        apk_filename = apk_url.rsplit("/", 1)[-1]
        if text.count(apk_filename) < 3:
            errors.append(f"README.md: APK verification commands should reference {apk_filename}")

    return urls_to_check


def check_urls(urls: list[str], errors: list[str]) -> None:
    for url in sorted(set(urls)):
        req = urllib.request.Request(url, method="HEAD", headers={"User-Agent": "nabox-release-validator/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                if resp.status >= 400:
                    errors.append(f"URL check failed ({resp.status}): {url}")
        except urllib.error.HTTPError as exc:
            if exc.code == 405:
                continue
            errors.append(f"URL check failed ({exc.code}): {url}")
        except Exception as exc:
            errors.append(f"URL check error for {url}: {exc}")


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate Nabox release logs.")
    parser.add_argument("--check-urls", action="store_true", help="Verify latest download URLs via HTTP HEAD.")
    args = parser.parse_args()

    errors: list[str] = []
    for fname in REQUIRED_FILES:
        if not (ROOT / fname).is_file():
            errors.append(f"Missing required file: {fname}")
    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    latest_by_platform: dict[str, ParsedRelease] = {}
    counts: dict[str, int] = {}
    for fname, plat in [("android.md", "android"), ("ios.md", "ios"), ("extension.md", "extension")]:
        parsed = validate_platform_file(fname, plat, errors)
        counts[plat] = len(parsed)
        if parsed:
            latest_by_platform[plat] = parsed[0]

    urls = validate_readme(latest_by_platform, errors)
    for extra_doc in ["SECURITY.md", "CONTRIBUTING.md", ".github/release_template.md", ".github/PULL_REQUEST_TEMPLATE.md"]:
        extra_path = ROOT / extra_doc
        if extra_path.is_file():
            check_global_hygiene(extra_doc, extra_path.read_text(encoding="utf-8"), errors)
    if args.check_urls:
        check_urls(urls, errors)

    if errors:
        for e in errors:
            print(f"ERROR: {e}", file=sys.stderr)
        return 1

    print(
        f"OK: validated android={counts['android']}, ios={counts['ios']}, "
        f"extension={counts['extension']} releases and README sync."
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
