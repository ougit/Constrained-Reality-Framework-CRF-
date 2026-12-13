# Document status

This file says how far each part of the CRF record has been checked, so that no older or unchecked document is read as the final word.

## Status labels

| Label | Meaning |
|---|---|
| checked against .tex | The latest version of this Part was read against its LaTeX source, together with the GAP register for Complete Edition v17.15–v17.32. |
| partly checked / partly read | Some of it was read; it has not been checked in full. |
| superseded | A newer version of the same document exists. Kept for the record. |
| unverified | Not yet checked. Do not cite it as a settled result. |

## Complete Edition (`complete-edition/`)

The latest version of each Part is the one to read. Parts N–W, the v17.32 Index, and the bug-fix versions of Parts C, F, G and P were added in this update.

| Part | File | Status | Known issue |
|---|---|---|---|
| A | `CRF_Complete_v17_16_Part_A` | partly read, not fully checked | n^2 should be n^3; extra factor n in <D_KL> |
| B | `CRF_Complete_v17_16_Part_B` | partly read, not fully checked | K35 table labelled Derived but K35 is a Hypothesis; ZC102 A should be HYP |
| C | `CRF_Complete_v17_16_Part_C` | superseded by CRF_Complete_v17_16_Part_C_BUGFIX_HG03 |  |
| C | `CRF_Complete_v17_16_Part_C_BUGFIX_HG03` | checked against .tex |  |
| D | `CRF_Complete_v17_16_Part_D` | checked against .tex |  |
| E | `CRF_Complete_v17_16_Part_E` | checked against .tex |  |
| F | `CRF_Complete_v17_16_Part_F` | superseded by CRF_Complete_v17_20_Part_F |  |
| F | `CRF_Complete_v17_20_Part_F` | checked against .tex | bug at lines 1208-1211 |
| G | `CRF_Complete_v17_16_Part_G` | superseded by CRF_Complete_v17_16_Part_G_BUGFIX_LEM46 |  |
| G | `CRF_Complete_v17_16_Part_G_BUGFIX_LEM46` | checked against .tex |  |
| H | `CRF_Complete_v17_16_Part_H` | checked against .tex |  |
| I | `CRF_Complete_v17_16_Part_I` | checked against .tex |  |
| J | `CRF_Complete_v17_16_Part_J` | checked against .tex | no ratification table; closure of GAP-ZC65-01 is circular |
| K | `CRF_Complete_v17_15_Part_K` | checked against .tex |  |
| L | `CRF_Complete_v17_16_Part_L` | checked against .tex |  |
| M | `CRF_Complete_v17_17_Part_M` | checked against .tex | no ratification table |
| N | `CRF_Complete_v17_18_Part_N` | checked against .tex |  |
| O | `CRF_Complete_v17_19_Part_O` | checked against .tex |  |
| P | `CRF_Complete_v17_25_Part_P_BUGFIX_PARTCTR_COUNCIL` | checked against .tex |  |
| Q | `CRF_Complete_v17_26_Part_Q` | checked against .tex |  |
| R | `CRF_Complete_v17_27_Part_R` | checked against .tex | GAPs closed by reinterpretation, not by proof |
| S | `CRF_Complete_v17_28_Part_S` | checked against .tex | GAPs closed by reinterpretation, not by proof |
| T | `CRF_Complete_v17_29_Part_T` | superseded by CRF_Complete_v17_29_Part_T_r1 |  |
| T | `CRF_Complete_v17_29_Part_T_r1` | checked against .tex | GAPs closed by reinterpretation, not by proof |
| U | `CRF_Complete_v17_30_Part_U` | checked against .tex | GAPs closed by reinterpretation, not by proof |
| V | `CRF_Complete_v17_31_Part_V` | checked against .tex | GAPs closed by reinterpretation, not by proof |
| W | `CRF_Complete_v17_32_Part_W` | checked against .tex | GAPs closed by reinterpretation, not by proof |
| Index | `CRF_Complete_Index_v17_17` | superseded by CRF_Complete_Index_v17_32 |  |
| Index | `CRF_Complete_Index_v17_32` | partly checked | GAP ledger under-reports closures (54 entries differ from Part sources) |

Known issues come from the v17.15–v17.32 check. They are recorded here, not yet fixed in the documents.

## Everything else added in this update

Every file added from the author's working archive is listed, with its status, in [`docs/ARCHIVE_INDEX.csv`](docs/ARCHIVE_INDEX.csv).

| Folder | Status | Files |
|---|---|---|
| `archive/` | checked against .tex | 16 |
| `archive/` | superseded | 386 |
| `archive/` | unverified | 1204 |
| `code/` | superseded | 18 |
| `code/` | unverified | 181 |
| `complete-edition/` | checked against .tex | 27 |
| `complete-edition/` | partly checked (ledger under-reports closures) | 2 |
| `governance/` | superseded | 17 |
| `governance/` | unverified | 2 |

`archive/` keeps the author's original folder structure:

| Folder | Era |
|---|---|
| `archive/1 ต้นแบบและไม่สมบูรณ์/` | 1. Prototypes and incomplete drafts |
| `archive/2 เวอร์ชั่นเก่า/` | 2. Old versions |
| `archive/3 เริ่มเทียบทฤษฎี/` | 3. First comparisons with established theory (Black Hole, P0) |
| `archive/4 สมบูรณ์ที่สุด/` | 4. Most complete line, up to Complete Edition v17.32 |
| `archive/6 prototype code/` | 6. Prototype simulations |

`code/` holds the Python scripts from the same folders, in the same structure. `governance/` holds the Governance Manifest (v1 to v2.5) and the Style Guide (v3.5 to v3.9); the highest version number is the current one.

Pre-existing files in the repository root, `Update data/` and `Update data 2/` are described in [`docs/DOCUMENT_MAP.md`](docs/DOCUMENT_MAP.md). Apart from the Complete Edition Parts listed above, they have not been checked in this update.
