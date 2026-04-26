# Third-Party Licensing

This repository's original code is licensed under the EUPL-1.2. Third-party
code, models, weights, and data remain under their own licenses and are not
relicensed by the EUPL.

## Distribution Rules

When redistributing this repository or derivative works, keep all third-party
copyright, license, and notice files intact.

At minimum, preserve these files when they are present:

- `third_party/Homo-GE2PE-Persian/LICENSE`
- `third_party/Homo-GE2PE-Persian/NOTICE.md`
- `third_party/Homo-GE2PE-Persian/LICENSES/apache-2.0.md`
- this file: `THIRD_PARTY_LICENSES.md`

## Bundled Submodule

### `third_party/Homo-GE2PE-Persian`

- Origin: <https://github.com/MahtaFetrat/Homo-GE2PE-Persian>
- Included as a git submodule
- License: MIT
- Copyright holders listed upstream:
  - Elnaz Rahmati
  - Mahta Fetrat
- Requirement:
  - keep the MIT copyright and permission notice with redistributed copies

### Included upstream notice from `Homo-GE2PE-Persian`

The upstream submodule states that it includes third-party components:

- `google/byt5-small`
  - License: Apache-2.0
  - Copyright: Google LLC
  - Requirement:
    - keep the Apache 2.0 license text
    - preserve applicable copyright and notice information
    - document modifications when distributing modified copies

- `Original MIT Component`
  - License: MIT
  - Copyright: 2025 Elnaz Rahmati
  - Requirement:
    - keep the MIT copyright and permission notice

See upstream files for the authoritative text:

- `third_party/Homo-GE2PE-Persian/NOTICE.md`
- `third_party/Homo-GE2PE-Persian/LICENSE`
- `third_party/Homo-GE2PE-Persian/LICENSES/apache-2.0.md`

## Source-Derived Rules And Lexicon Data

### `github/elektito/finglish`

- Used for rule ideas, tests, and source-derived lexical data included in this
  repository
- Origin: <https://github.com/elektito/finglish>
- License: MIT
- Copyright holder listed upstream:
  - Mostafa Razavi
- Requirement:
  - keep the MIT copyright and permission notice when redistributing
    substantial copied material or derivative source/data bundles

Reference file consulted upstream:

- `/home/separated-dev/projekte/fenglish/github/elektito/finglish/LICENSE.txt`

### `github/rowshanattar/persian-text-to-speech`

- Used as provenance for some Farsi-to-Finglish dataset entries
- Origin: <https://github.com/rowshanattar/persian-text-to-speech>
- License status: no `LICENSE` file was found in the cloned repository at the
  time this document was created
- Compliance note:
  - no explicit redistribution permission was identified from the repository
    contents alone
  - review provenance and obtain permission if you plan to redistribute copied
    dataset material beyond your own internal use

### Local sibling project: `fenglish-cli`

- Used as provenance for imported benchmark and candidate pairs
- Source path used during development:
  - `/home/separated-dev/projekte/fenglish/fenglish-cli`
- License status: no `LICENSE` file was found in that project directory at the
  time this document was created
- Compliance note:
  - treat imported benchmark-derived data as requiring manual provenance review
    before wider redistribution

## Python Dependencies

This project also depends on third-party Python packages installed separately,
including but not limited to:

- `torch`
- `transformers`
- `nltk`
- `unidecode`

Their licenses are not reproduced in this repository. If you redistribute a
binary environment or vendor those packages, review their individual license
terms separately.
