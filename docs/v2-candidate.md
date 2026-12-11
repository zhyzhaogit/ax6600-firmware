# AX6600 V2 candidate

Scope: JDCloud RE-CS-02 (Athena), `qualcommax/ipq60xx`. This is an experimental build, not a release approval or a recommendation to flash.

## A0: published 6.12 comparison image

[Build #68](https://github.com/zhyzhaogit/ax6600-firmware/actions/runs/46769873891) and [its prerelease](https://github.com/zhyzhaogit/ax6600-firmware/releases/tag/ax6600-main-20261202-113556-run68-ec2868e) are the comparison point. The same release retains the installed package manifest and `build-provenance.json` containing source, final config hash and resolved feed revisions. This snapshot is not a proven device rollback.

| Image | Bytes | Published SHA-256 |
| --- | ---: | --- |
| Factory | 202718565 | `ec265d1df1c88d4e7f9a9fc2073f16459b939e65bbdc4dd99b54a2f7f9df38cb` |
| Sysupgrade | 202045712 | `5d7a9102d8277ba06e4d7932f4fe9f9d16b475955fa528c403d753f7208b67ba` |

Source: `zhyzhaogit/ax6600-source@33de2be0eb62b6959c48d26b4b70376bf4d14d8c`. Published final-config SHA-256: `629b98fe15404b4233fb4fd5c5db8fc11128189194e6ac5b32cd48db4bb6a653`.

## A1: default V2 candidate

| Scope | A0 | A1 |
| --- | --- | --- |
| Kernel / device | 6.12, RE-CS-02, NSS 11.4 | Unchanged source target and required markers |
| Proxy | OpenClash 0.48.002 and PassWall selected | OpenClash dev snapshot 0.48.020, pinned to `f6d014551f8b7cdbcbaff5373690ac452a3d5da5`, no embedded Mihomo core |
| PassWall | Included | Opt-in profile; translation follows the parent package |
| Docker / NAS | Included | Opt-in profiles; translations follow their packages |
| USB network adapters / common networking | Included | Retained |

Build on the candidate branch with `source_key=source-primary`, `source_ref=33de2be0eb62b6959c48d26b4b70376bf4d14d8c`, `publish_release=false`, and no profile/package overrides for the comparison. The default build is not bit-for-bit reproducible from that SHA alone; read the actual non-OpenClash feed revisions from its build provenance before interpreting changes.

To include NAS or Docker, set `optional_profiles=storage-nas,docker` (or choose only one). For a **PassWall-only** proxy, set `replace_default_optional_profiles=true` and `optional_profiles=access-localization,services,observability,memory-boost,connectivity,usb-network,passwall`. PassWall2 is a reference, not shipped in this batch.

Compare the final package manifest, image bytes and checksums only after the candidate build completes. Pre-build config checks are not evidence of an installed package set.

## B: 6.18 reference, not a replacement

[OpenWRT-CI build #4](https://github.com/zhyzhaogit/OpenWRT-CI/actions/runs/48158824041) built JDCloud RE-CS-02 at `VIKINGYFY/immortalwrt@e947ea564637fc4298be0a72ac718c0d8f97bccc`.

| Check | A0 | B reference | Qualification status |
| --- | --- | --- | --- |
| Kernel | 6.12.80 | 6.18.60 | Different kernel modules; do not mix packages |
| Hardware acceleration | QCA NSS, including ECM and NSS data plane | The firmware manifest includes `kmod-nss-wifi-drv` | No verified equivalence in wired forwarding or wireless offload |
| Upgrade and recovery | A0 images published | Factory and sysupgrade images built | Partition/image format, cross-line migration and recovery must be qualified before recommending a flash |

No device tests have been performed for A1 or B. Verify Wi-Fi, LAN/DNS, forwarding/CPU, cold boots, and recovery on a test device against the exact image SHA-256. Do not label either build stable without evidence or tell users to preserve settings across these firmware lines.
