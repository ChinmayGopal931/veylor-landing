---
description: Check a Veylor wallet download against its SHA-256, GitHub build provenance and Android signing certificate before installing it.
---

# Verify a wallet download

Open the version you downloaded on the releases page. Match the **platform, version, architecture and filename**. Some releases reuse the same installer name. Each file row has its own SHA-256, and files with a build record have a verification command for that release. [Find your release](https://veylor.cash/releases/#versions)

## Check the file hash

Run one of these commands from the folder containing your download. Substitute your actual filename. Compare the entire 64-character SHA-256 with the value for that file on the release page. Uppercase and lowercase digits represent the same hash.

**Linux** · Example Debian package

```bash
sha256sum veylor_0.9.6_amd64.deb
```

**macOS** · Example Android APK downloaded to a Mac

```bash
shasum -a 256 veylor-1.0.8-17.apk
```

**Windows** · PowerShell, x64 installer

```powershell
(Get-FileHash .\Veylor-windows-x64-Setup.exe -Algorithm SHA256).Hash
```

A match establishes that your file has the published bytes. To check who built those bytes and which source revision they used, verify the build record as well.

## Linux and Windows <span class="docs-icon-pair" aria-hidden="true"><span class="docs-icon icon-linux" aria-hidden="true"></span><span class="docs-icon icon-windows" aria-hidden="true"></span></span>

Under the file you downloaded, open **Verification commands** and run the build check with GitHub CLI. It verifies the file against a signed attestation and checks the repository, the platform’s workflow and the full source commit. For example, this command checks the x64 Debian package from Linux v0.9.6. [GitHub CLI](https://cli.github.com/) · [Linux v0.9.6](https://veylor.cash/releases/#v-linux-0.9.6)

```bash
gh attestation verify veylor_0.9.6_amd64.deb --repo ChinmayGopal931/veylor --signer-workflow ChinmayGopal931/veylor/.github/workflows/veylor-linux.yml --source-digest a50af807754365d90c42c2a7227e61645b0a0fbd
```

A successful command exits with status zero. GitHub’s build record and Windows publisher signing are separate checks. The Windows v0.9.6 installers ship without an Authenticode publisher signature. Older entries labeled **No build record** offer checksum verification only. [Windows v0.9.6](https://veylor.cash/releases/#v-windows-0.9.6) · [GitHub verification options](https://cli.github.com/manual/gh_attestation_verify)

The repository was `ChinmayGopal931/vizor-fork` until December 1, 2026, and an attestation keeps the name it was signed under. Android 1.0.7, Linux and Windows 0.9.5 and earlier verify with `ChinmayGopal931/vizor-fork` in `--repo` and `--signer-workflow`; the releases page shows each file’s own command.

## Android <span class="docs-icon icon-android" aria-hidden="true"></span>

For a direct APK, download the installable APK **and** the matching `-unsigned.apk` from the same release. The unsigned file is the build GitHub attests. Veylor signs the installable file afterward. The commands below use v1.0.8, build 17. [Android v1.0.8](https://veylor.cash/releases/#v-android-1.0.8)

### Check the APK signer

Use `apksigner` from Android SDK Build Tools. Check that verification succeeds and compare the full value for `Signer #1 certificate SHA-256 digest` with the fingerprint below. [Android SDK Build Tools](https://developer.android.com/tools/apksigner)

```bash
apksigner verify --print-certs veylor-1.0.8-17.apk
```

**Veylor direct-download certificate, SHA-256**

```text
83f16e2037b09e731e51b3472466db43c4a962ada1fb4e40eaa4c3215a2174f5
```

You can cross-check the fingerprint in the release’s source tree. [Veylor’s Android signing instructions](https://github.com/ChinmayGopal931/veylor/blob/85a7919879f222370a96783970d2fa0b523c2988/docs/releases.md)

### Verify the unsigned build

Use the command from its file row. For this version, the expected source commit is pinned below.

```bash
gh attestation verify veylor-1.0.8-17-unsigned.apk --repo ChinmayGopal931/veylor --signer-workflow ChinmayGopal931/veylor/.github/workflows/veylor-android.yml --source-digest 85a7919879f222370a96783970d2fa0b523c2988
```

### Compare the two APKs

With `apksigner` and `apksigcopier` on your PATH, run the comparison. It must exit successfully. This checks that Veylor’s signing step preserved the contents of the attested APK. [apksigcopier](https://github.com/obfusk/apksigcopier)

```bash
apksigcopier compare veylor-1.0.8-17.apk --unsigned veylor-1.0.8-17-unsigned.apk
```

For Google Play, update through the Veylor Play listing. The Play and direct-download channels use different signing certificates. If Android reports a signature conflict, keep your existing wallet installed and contact support. [Veylor on Google Play](https://play.google.com/store/apps/details?id=com.veylor.app)

## iPhone and Mac <span class="docs-icon-pair" aria-hidden="true"><span class="docs-icon icon-iphone" aria-hidden="true"></span><span class="docs-icon icon-mac" aria-hidden="true"></span></span>

The releases page links to Veylor’s iPhone TestFlight beta and lists Mac availability. Use the channel shown for your platform. The downloadable wallet checks above apply to the files listed for Android, Linux and Windows. [Wallet releases](https://veylor.cash/releases/)

## Verify a build offline

On a connected machine, use GitHub CLI to download the artifact’s attestation and obtain Sigstore’s trusted roots. The example uses the Linux v0.9.6 file from above.

```bash
gh attestation download veylor_0.9.6_amd64.deb --repo ChinmayGopal931/veylor
gh attestation trusted-root > trusted_root.jsonl
```

Keep the trusted roots and expected commit from a trusted machine. Transfer the artifact, the bundle named by the download command, and the roots to the offline machine. Run the file’s build check there, adding `--bundle` and `--custom-trusted-root`. On Linux the bundle filename for this example contains the artifact’s SHA-256.

```bash
gh attestation verify veylor_0.9.6_amd64.deb \
  --repo ChinmayGopal931/veylor \
  --signer-workflow ChinmayGopal931/veylor/.github/workflows/veylor-linux.yml \
  --source-digest a50af807754365d90c42c2a7227e61645b0a0fbd \
  --bundle sha256:37eb0e30f36a9b2bcb3355b4f59353203541a7949736ee2a0881999f38fc04ea.jsonl \
  --custom-trusted-root trusted_root.jsonl
```

An offline check uses the trust information you brought with you. Refresh the roots when preparing a new set of files. [GitHub’s offline verification guide](https://docs.github.com/en/actions/how-tos/secure-your-work/use-artifact-attestations/verify-attestations-offline)

## If a check fails

Leave the file unopened. Confirm the filename, architecture and release tag, then download a fresh copy from the official release. If the hash, build verification or APK certificate still differs, report the platform, version, filename and failed check to Veylor. Keep your recovery phrase private. [Contact Veylor](../contact.md)
