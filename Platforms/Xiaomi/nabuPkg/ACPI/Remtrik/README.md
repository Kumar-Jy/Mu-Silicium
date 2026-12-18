# Remtrik v2612.17 ACPI blobs for nabu

These files are the ACPI tables from the official remtrik-stuff MiPad5 Windows
Releases `2612.17` UEFI payload (nSB).

Source:
https://github.com/remtrik-stuff/MiPad5-Windows-Releases/releases/tag/2612.17

Release asset used:
- `XiaomiPad5.UEFI-v2612.17_nSB.img` (2,494,464 bytes)

Extraction: the Android bootimg `kernel` payload is gzip-compressed. The
decompressed firmware volume contains the ACPI tables used below.

Embedded table hashes (SHA-256):
- `APIC.aml` (748 bytes): `69633f9d8f32675aec2f79ac1b39d861f852697a1b866365eff576a4a2a811b4`
- `DSDT.aml` (397736 bytes): `294aa842c39142f0cdd476f1ac071227cba0672507163a35fc23ff402bd26533`

`Platforms/Xiaomi/nabuPkg/Include/ACPI.inc` points at `Remtrik/APIC.aml` and
`Remtrik/DSDT.aml` so the build uses these exact blobs.

Notes (verified against `SM8150_EFI.fd` / reference nabu UEFI):
- Memory map includes `PStore` at `0x17FE00000` size `0x00200000` (ramoops/pstore / memory-reason logging region) ? matches.
- `IMEM Base` is `0x14680000` size `0x00040000` and `SharedIMEMBaseAddr` is `0x146BF000` ? matches (reboot-reason / IMEM).
- `ButtonsDxe` is included in `Include/DXE.inc` (power/volume button handling) ? matches reference.
