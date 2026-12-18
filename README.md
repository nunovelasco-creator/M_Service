# M_Service

<!-- M-PROJECT-UPDATE:BEGIN -->
<img src="apps/service/icon.png" alt="M_Service launcher icon" width="144" />

## Latest project update — 2026-12-18

Original read-only BMW Condition Based Service information is preserved; no service counter reset is provided. Approved HD artwork was qualified in source package 1.7.13, with native-size artwork in central version 1.7.14.

[Approved HD icon master](https://github.com/nunovelasco-creator/M_STORE/blob/main/branding/hd-352/M_Service.png) · [Source history](https://github.com/nunovelasco-creator/M_Service/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_Service/releases)
<!-- M-PROJECT-UPDATE:END -->


<!-- M-DISTRIBUTION:BEGIN -->
## M_STORE distribution

**Status checked on 2026-12-18:** **M_Service 1.7.14** is present in the central catalog (installation ID `service`). Available in catalog. The central package version may differ from the source release; catalog inclusion does not itself establish physical validation.

[Current catalog](https://github.com/nunovelasco-creator/M_STORE/blob/main/catalog.json) · [Sync status](https://github.com/nunovelasco-creator/M_STORE/blob/main/status.json) · [Integration policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md)

The live catalog takes precedence over this dated snapshot.
<!-- M-DISTRIBUTION:END -->

<!-- M-UPSTREAM-DOCS:BEGIN -->
## M_Service — adaptation of the original project

**Upstream:** [cauliflowermossgrape/idrive7-apps](https://github.com/cauliflowermossgrape/idrive7-apps) · [accepted baseline 24afb6465027](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

**M-specific changes:** Custom name and icon. Transparent margin for native focus; original layout, logic and functions preserved.

**Installing the M edition:** [M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status). Do not install the original edition with the same ID at the same time.

### Original description and screenshots

> Original screenshots and instructions describe the upstream project; they do not establish identical M layouts or physical validation.

- **Service** — The car's service requirements (BMW Condition Based Service) as the iDrive's own *Vehicle status > Service requirements* shows them: engine oil, brakes, brake fluid, vehicle check, inspection and the rest, each with the distance and date the car gives (in its own language and units; a language the app's fonts have no glyphs for, such as Korean, shows the item's English name and the date's numbers instead of a "?" per character), coloured green / yellow / red, a summary of the next service, and the item's service hint text as details. Read from the instrument cluster (`KombiInterface_2`). Read-only: these cars offer the head unit no service reset (that is done in the cluster's own menu or by a workshop).

![Original service screenshot](https://raw.githubusercontent.com/cauliflowermossgrape/idrive7-apps/24afb6465027f4b4cb342251ae7ae306c8643086/docs/screens/service.png)

[Full original documentation and instructions](docs/upstream/README.md) · [Original license](docs/upstream/LICENSE.original)
[Latest original documentation — not necessarily integrated](docs/upstream/LATEST-ORIGINAL.md)

<!-- M-UPSTREAM-DOCS:END -->

<!-- M-DOCS:BEGIN -->
## Current status

> Automatically generated from source, releases and catalog. This does not imply physical MGU validation. The descriptive sections below preserve project history.

- **Latest change on main:** [46a5247b](https://github.com/nunovelasco-creator/M_Service/commit/46a5247b0c07e12ae8690ccd52c8f1b76ca6aada) — 2026-12-18
- **Code and history:** [Commits](https://github.com/nunovelasco-creator/M_Service/commits/main) · [Releases](https://github.com/nunovelasco-creator/M_Service/releases) · [Tests / Actions](https://github.com/nunovelasco-creator/M_Service/actions)
- **Recorded upstream baseline:** [24afb646](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086)

### Source versions

| Component | Version | Source |
|---|---|---|
| M&#95;Service | 1.7.13 | [Manifest](https://github.com/nunovelasco-creator/M_Service/blob/main/apps/service/app.json) |

### Recent releases

- [v1.7.13](https://github.com/nunovelasco-creator/M_Service/releases/tag/v1.7.13) — 2026-12-17
- [v1.7.12](https://github.com/nunovelasco-creator/M_Service/releases/tag/v1.7.12) — 2026-12-17
- [v1.7.11](https://github.com/nunovelasco-creator/M_Service/releases/tag/v1.7.11) — 2026-12-17
- [v1.7.10](https://github.com/nunovelasco-creator/M_Service/releases/tag/v1.7.10) — 2026-12-17
- [Installation catalog](https://github.com/nunovelasco-creator/M_Service/releases/tag/catalog)
- [See versions actually available in M_STORE](https://github.com/nunovelasco-creator/M_STORE#current-status)

### Recent changes

- [46a5247b](https://github.com/nunovelasco-creator/M_Service/commit/46a5247b0c07e12ae8690ccd52c8f1b76ca6aada) · 2026-12-18 — docs: mirror original application documentation
- [ef3637b9](https://github.com/nunovelasco-creator/M_Service/commit/ef3637b9ccad0ea342650ea0b40f63c2fc25a643) · 2026-12-17 — docs: mirror original application documentation
- [7e8e346c](https://github.com/nunovelasco-creator/M_Service/commit/7e8e346ce7fecdd4fad2673121bbe4a6cb89a2d8) · 2026-12-17 — Qualify approved HD icon as new immutable 1.7.13 package
- [4153ed33](https://github.com/nunovelasco-creator/M_Service/commit/4153ed331e5934d4005532d7464c34047d3e1c6e) · 2026-12-17 — Integrate approved M&#95;STORE HD 352px launcher icon
- [a1acd8d2](https://github.com/nunovelasco-creator/M_Service/commit/a1acd8d201423566b1cf31bf530bed7fb52c161b) · 2026-12-17 — docs: mirror original application documentation
- [4ca5be39](https://github.com/nunovelasco-creator/M_Service/commit/4ca5be39203078ca65e54b443a8a0518ea915083) · 2026-12-17 — Apply approved premium launcher icon &#40;1.7.12&#41;
- [ca5059e7](https://github.com/nunovelasco-creator/M_Service/commit/ca5059e7657526fef0d24193f69147c4089513b3) · 2026-12-17 — docs: mirror original application documentation
- [e40ec56a](https://github.com/nunovelasco-creator/M_Service/commit/e40ec56a798d41c547b5d911b62408c349a81e54) · 2026-12-17 — docs: keep generated English strings safe in Python templates

<!-- M-DOCS:END -->

Independent BMW MGU adaptation of [Service](https://github.com/cauliflowermossgrape/idrive7-apps/tree/24afb6465027f4b4cb342251ae7ae306c8643086/apps/service). Functional code, layout, menus, settings and original ID `service` preserved. Custom name, 140 × 140 icon with transparent margin for native focus, distribution version 1.7.11. Do not install alongside the original. Initial distribution ID7; physical validation pending.

Upstream baseline 1.7.9 / [24afb6465027](https://github.com/cauliflowermossgrape/idrive7-apps/commit/24afb6465027f4b4cb342251ae7ae306c8643086). MIT license and original credits retained. [M_STORE](https://github.com/nunovelasco-creator/M_STORE) · [Upstream policy](https://github.com/nunovelasco-creator/M_STORE/blob/main/UPSTREAM_POLICY.md) · [Original manual](https://github.com/cauliflowermossgrape/idrive7-apps/blob/24afb6465027f4b4cb342251ae7ae306c8643086/README.md)

### M_STORE compatibility

Version 1.7.11 only aligns the manifest minimum with the existing M_STORE `idrive7-renderd 2.1.19`. Upstream Service 1.7.9 requires 2.1.15. No runtime is bundled, replaced or modified; physical qualification remains pending. All 12 original JavaScript files retain upstream hashes.
