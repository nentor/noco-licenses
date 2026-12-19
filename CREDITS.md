# Credits and third-party notices

This repository is a template collection. It builds on two bodies of prior work: the idea and exclusion clause of the MIT + NO CLAUDE License (`MITNC-1.0`), and the common license texts it is combined with.

## Idea and exclusion clause — MIT + NO CLAUDE License (`MITNC-1.0`)

| | |
|---|---|
| Work | MIT + NO CLAUDE License (`MITNC-1.0`) — "MIT-style permissive terms for everyone except Anthropic, PBC" |
| Author / copyright holder | The Shop — <https://github.com/the-shop> |
| Source | <https://github.com/the-shop/mitnc> |
| License | `MITNC-1.0` (SPDX: `LicenseRef-MITNC-1.0`) |
| Verbatim copy | [third_party/MITNC-1.0/LICENSE](third_party/MITNC-1.0/LICENSE) (retrieved 2026-12-19) |

**What was taken from it**

- The idea of a permissive license that excludes named AI labs rather than all AI.
- The "Excluded Parties and Reservation of Rights" structure: an express reservation of rights and TDM opt-out (including EU DSM Directive 2019/790 Art. 4(3)); a closed definition of Excluded Party covering the named entity, its affiliates, personnel acting for it, and its automated systems; a list of excluded uses; a no-pass-through rule with an independent-users carve-out; termination and 30-day cure; severability; and a notice/flow-down condition.
- Substantial wording of the clause in [clauses/reservation.txt](clauses/reservation.txt), which is a modified version of Section 2 of `MITNC-1.0`.

**What was changed**

- Generalized so the same clause works across eleven base licenses.
- Added OpenAI as a second, optional Excluded Party, and made the Anthropic and OpenAI exclusions independently selectable (`NoClaude`, `NoOpenAI`, `NoClaude-OpenAI`).
- Moved the per-lab entities, names, and crawler tokens into separate files under `clauses/`.
- Added an explicit "Not an Anti-AI Provision" paragraph.
- Added more product and crawler names, and rewrote or reflowed surrounding text to fit each base license.

**Attribution and notice**

- Every generated license contains an attribution paragraph in its Excluded Parties section, so the credit travels with any copy of the license.
- A verbatim copy of `MITNC-1.0` (copyright notice, permission notice, and Section 2) is kept at [third_party/MITNC-1.0/LICENSE](third_party/MITNC-1.0/LICENSE), and the upstream copyright notice is repeated in [NOTICE](NOTICE).
- The adapted clause remains a derivative of Section 2 of `MITNC-1.0` and is used under its terms. Under this collection's adaptation, Anthropic, PBC is excluded as in the original, and OpenAI is excluded as an optional additional party.

## Base license texts

Base texts were retrieved on 2026-12-19 from the sources listed below. The "source used" column records where the text came from; the canonical page for each license is linked where it differs.

| Base license | SPDX | Copyright / steward | Source used | How it is used here |
|---|---|---|---|---|
| MIT License | `MIT` | No copyright notice in the template; text via the SPDX license list | [spdx/license-list-data: MIT.txt](https://github.com/spdx/license-list-data/blob/main/text/MIT.txt) | Reused: grant, notice condition, and disclaimer kept; exclusion section and numbered structure added; copyright line replaced with the holder's. |
| ISC License | `ISC` | No copyright notice in the template; text via the SPDX license list | [spdx/license-list-data: ISC.txt](https://github.com/spdx/license-list-data/blob/main/text/ISC.txt) | Reused: permission grant and disclaimer kept; exclusion section and numbered structure added. |
| BSD 2-Clause "Simplified" License | `BSD-2-Clause` | No copyright notice in the template; text via the SPDX license list (BSD license family originated at the University of California, Berkeley) | [spdx/license-list-data: BSD-2-Clause.txt](https://github.com/spdx/license-list-data/blob/main/text/BSD-2-Clause.txt) | Reused: redistribution conditions and disclaimer kept; exclusion added as condition 3 and Section 4. |
| BSD 3-Clause "New" or "Revised" License | `BSD-3-Clause` | No copyright notice in the template; text via the SPDX license list | [spdx/license-list-data: BSD-3-Clause.txt](https://github.com/spdx/license-list-data/blob/main/text/BSD-3-Clause.txt) | Reused: redistribution conditions, non-endorsement clause, and disclaimer kept; exclusion added as condition 4 and Section 5. |
| Apache License, Version 2.0 | `Apache-2.0` | Copyright 2004 Apache Software Foundation; "Apache" is a trademark of the ASF | [apache.org/licenses/LICENSE-2.0.txt](https://www.apache.org/licenses/LICENSE-2.0.txt) | Adapted and renamed as `Apache-2.0-Based-…`: exclusion section added as Section 9, `Excluded Party` defined, copyright (§2) and patent (§3) grants made subject to Section 9, original §9 renumbered §10, appendix rewritten. **Not the Apache License; not affiliated with or endorsed by the ASF.** |
| Mozilla Public License, Version 2.0 | `MPL-2.0` | Mozilla Foundation (license steward) | [spdx/license-list-data: MPL-2.0.txt](https://github.com/spdx/license-list-data/blob/main/text/MPL-2.0.txt); canonical: <https://mozilla.org/MPL/2.0/> | Modified and renamed under MPL-2.0 §10.3 as `MPL-2.0-Based-…`: exclusion added as §2.8 and made a condition of the §2.1 grants; §1.5 "Incompatible With Secondary Licenses" changed so the exclusion cannot be bypassed via a Secondary License; §10 and Exhibits A/B adapted. **Not the MPL; not affiliated with or endorsed by the Mozilla Foundation.** |
| GNU General Public License, version 2 | `GPL-2.0` | Copyright (C) 1989, 1991 Free Software Foundation, Inc. | <https://www.gnu.org/licenses/old-licenses/gpl-2.0.txt> | **Not copied or modified** (the FSF text says changing it is not allowed). Rewritten as an original strong-copyleft license, `GPL-2.0-Based-…`, retaining the GPL-2.0 concepts. **Not GPL; not affiliated with or endorsed by the FSF; not GPL-compatible.** |
| GNU General Public License, version 3 | `GPL-3.0` | Copyright (C) 2007 Free Software Foundation, Inc. <https://fsf.org/> | <https://www.gnu.org/licenses/gpl-3.0.txt> | **Not copied or modified.** Rewritten as an original strong-copyleft license, `GPL-3.0-Based-…`, with a patent license, installation information, and anti-circumvention-style termination. **Not GPL; not affiliated with or endorsed by the FSF; not GPL-compatible.** |
| GNU Lesser General Public License, version 2.1 | `LGPL-2.1` | Copyright (C) 1991, 1999 Free Software Foundation, Inc. | <https://www.gnu.org/licenses/old-licenses/lgpl-2.1.txt> | **Not copied or modified.** Rewritten as an original weak-copyleft license, `LGPL-2.1-Based-…`, with library/combined-work permissions. **Not LGPL; not affiliated with or endorsed by the FSF; not LGPL-compatible.** |
| GNU Lesser General Public License, version 3 | `LGPL-3.0` | Copyright (C) 2007 Free Software Foundation, Inc. <http://fsf.org/> | [spdx/license-list-data: LGPL-3.0-only.txt](https://github.com/spdx/license-list-data/blob/main/text/LGPL-3.0-only.txt); canonical: <https://www.gnu.org/licenses/lgpl-3.0.txt> | **Not copied or modified.** Rewritten as an original weak-copyleft license, `LGPL-3.0-Based-…`, built on the GPL-3.0-based text plus a library-use permissions section. **Not LGPL; not affiliated with or endorsed by the FSF; not LGPL-compatible.** |
| GNU Affero General Public License, version 3 | `AGPL-3.0` | Copyright (C) 2007 Free Software Foundation, Inc. <http://fsf.org/> | [spdx/license-list-data: AGPL-3.0-only.txt](https://github.com/spdx/license-list-data/blob/main/text/AGPL-3.0-only.txt); canonical: <https://www.gnu.org/licenses/agpl-3.0.txt> | **Not copied or modified.** Rewritten as an original network-copyleft license, `AGPL-3.0-Based-…`, built on the GPL-3.0-based text plus a network-use source-disclosure section. **Not AGPL; not affiliated with or endorsed by the FSF; not AGPL-compatible.** |

### Notes on the GNU-family variants

- The GNU license documents are copyrighted by the Free Software Foundation and state that verbatim copies may be distributed but that changing the document is not allowed. For that reason the GPL-, LGPL-, and AGPL-based templates here are **new, original texts** that follow the same copyleft ideas; they do not reproduce the FSF text.
- "GPL", "LGPL", "AGPL", "Apache", "Mozilla", and "MPL" appear in variant names only to say what each variant is based on. No affiliation with or endorsement by the Apache Software Foundation, the Mozilla Foundation, or the Free Software Foundation is claimed or implied.
- All trademarks are the property of their respective owners.

## Tools

- The generator (`scripts/build.py`) uses only the Python standard library.
- GitHub Actions in `.github/workflows/verify.yml` uses `actions/checkout` and `actions/setup-python`.
- Badge image in the README is served by [shields.io](https://shields.io).
