# Paritta raw texts — intake manifest

Scratch file for human review. Nothing here is authoritative and nothing here may be cited from `2-RAILS/` or `3-TRANSFORMATIONS/`.

This folder holds the raw material for the 19 chants listed in the vault README, gathered on 2026-12-03. **Update, 2026-12-03:** the project owner approved promotion, and all 18 files were placed in `1-SOURCES/Text/` (see section 5).

Rule used to choose the source: **where the CST edition has the text, the CST text is used.** Texts that CST does not contain are copied from the `WeBuddhist-Data/pali-chanting-text` vault.

## 1. From the CST edition (13 texts)

Source: Chaṭṭha Saṅgāyana Tipiṭaka, Vipassana Research Institute, Roman script, from `VipassanaTech/tipitaka-xml` (folder `romn/`, commit `09a5aa4`).

| Chant | Raw file | CST file | Location in CST | CST heading(s) extracted | Note |
|---|---|---|---|---|---|
| Mahāmaṅgala Sutta | `cst/mahamangala-sutta-cst-pi.txt` | `s0501m.mul.xml` | Khuddakanikāya, Khuddakapāṭha 5 | 5. Maṅgalasuttaṃ | Also Suttanipāta, Cūḷavagga 4 (s0505m) |
| Ratana Sutta | `cst/ratana-sutta-cst-pi.txt` | `s0501m.mul.xml` | Khuddakanikāya, Khuddakapāṭha 6 | 6. Ratanasuttaṃ | Also Suttanipāta, Cūḷavagga 1 (s0505m) |
| Tirokuṭṭa Sutta | `cst/tirokutta-sutta-cst-pi.txt` | `s0501m.mul.xml` | Khuddakanikāya, Khuddakapāṭha 7 | 7. Tirokuṭṭasuttaṃ |  |
| Karaṇīya Mettā Sutta | `cst/karaniya-metta-sutta-cst-pi.txt` | `s0501m.mul.xml` | Khuddakanikāya, Khuddakapāṭha 9 | 9. Mettasuttaṃ | Also Suttanipāta, Uragavagga 8 (s0505m) |
| Khandha Paritta | `cst/khandha-paritta-cst-pi.txt` | `s0402m3.mul.xml` | Aṅguttaranikāya, Catukkanipāta, Pattakammavagga 7 (Ahirājasutta) | 7. Ahirājasuttaṃ | Also Jātaka 203 (s0513m) and Vinaya Cūḷavagga (vin02m3) |
| Mora Paritta | `cst/mora-paritta-cst-pi.txt` | `s0513m.mul.xml` | Khuddakanikāya, Jātaka 159 (Morajātaka) | 159. Morajātakaṃ (2-1-9) |  |
| Vaṭṭa Paritta | `cst/vatta-paritta-cst-pi.txt` | `s0512m.mul.xml` | Khuddakanikāya, Cariyāpiṭaka, Vaṭṭapotakacariyā | 9. Vaṭṭapotakacariyā | Verses also in the Jātaka (s0513m) |
| Dhajagga Paritta | `cst/dhajagga-paritta-cst-pi.txt` | `s0301m.mul.xml` | Saṃyuttanikāya, Sagāthāvagga, Sakkasaṃyutta 3 | 3. Dhajaggasuttaṃ |  |
| Āṭānāṭiya Paritta | `cst/atanatiya-paritta-cst-pi.txt` | `s0103m.mul.xml` | Dīghanikāya, Pāthikavagga 9 | 9. Āṭānāṭiyasuttaṃ |  |
| Aṅgulimāla Paritta | `cst/angulimala-paritta-cst-pi.txt` | `s0202m.mul.xml` | Majjhimanikāya, Majjhimapaṇṇāsa, Rājavagga 6 | 6. Aṅgulimālasuttaṃ | Full sutta; the chanted paritta is the truth-statement inside it |
| Bojjhaṅga Paritta | `cst/bojjhanga-paritta-cst-pi.txt` | `s0305m.mul.xml` | Saṃyuttanikāya, Mahāvagga, Bojjhaṅgasaṃyutta, Gilānavagga 4–6 | 4. Paṭhamagilānasuttaṃ; 5. Dutiyagilānasuttaṃ; 6. Tatiyagilānasuttaṃ | Three canonical suttas; the chanted verse form is not in CST |
| Pubbaṇha Sutta | `cst/pubbanha-sutta-cst-pi.txt` | `s0402m2.mul.xml` | Aṅguttaranikāya, Tikanipāta, Maṅgalavagga 10 | 10. Pubbaṇhasuttaṃ | Canonical sutta only; the Burmese paritta adds further verses |
| Girimānanda Sutta | `cst/girimananda-sutta-cst-pi.txt` | `s0404m3.mul.xml` | Aṅguttaranikāya, Dasakanipāta, Sacittavagga 10 | 10. Girimānandasuttaṃ |  |

How the text was extracted, so the review knows what to look for:

- Each file is the complete CST section under the heading(s) named above, from the heading to the end of that section. Nothing was reworded or reordered.
- CST paragraph and verse numbers are kept as they stand.
- CST variant-reading notes are kept inline in square brackets, for example `[pūjanīyānaṃ (sī. syā. kaṃ. pī.)]`.
- Page-break markers were dropped.
- The closing vagga line was removed from the end of two files (`Maṅgalavaggo pañcamo.` after the Pubbaṇhasutta, `Sacittavaggo paṭhamo.` after the Girimānandasutta) because it closes the chapter, not the sutta.

Decisions left for the reviewer:

- **Whole sutta or chanted excerpt.** Several files hold the full canonical sutta, which is longer than what is chanted (Aṅgulimāla, Āṭānāṭiya, Dhajagga, Girimānanda, Khandha). Which portion becomes the source text is a human decision.
- **Which witness.** Mahāmaṅgala, Ratana and Karaṇīya Mettā are taken from the Khuddakapāṭha; CST also has them in the Suttanipāta. Khandha is taken from the Aṅguttaranikāya; it is also in the Jātaka and the Vinaya.
- **Bojjhaṅga** has two files: the three canonical suttas from CST here, and the chanted verse form in section 2.

## 2. Copied from pali-chanting-text (5 texts not in CST)

Copied unchanged from `1-SOURCES/Text/` of `WeBuddhist-Data/pali-chanting-text` (commit `38cca99`).

| Chant | Raw file |
|---|---|
| Jinapañjara | `pali-chanting-text/Jinapañjara Paritta.md` |
| Jayamaṅgala Aṭṭhagāthā | `pali-chanting-text/Jayamaṅgala Aṭṭhagāthā.md` |
| Bodhi Pūjā | `pali-chanting-text/Bodhi Pūjā.md` |
| Triratna (homage to the Three Jewels) | `pali-chanting-text/Tiratana Vandanā.md` |
| Bojjhaṅga Paritta (chanted verse form) | `pali-chanting-text/Bojjhaṅga Sutta.md` |

- These files already carry frontmatter and block IDs from that vault. Their frontmatter includes platform identifiers (`text_id`, `edition_id`, `toc_id`, `category_id`, `tag_ids`). **Decide before promotion whether this vault keeps, drops or replaces those identifiers**, so the same text is not registered twice.
- The `.json` sidecar files from that vault were not copied.

## 3. No source found (2 texts)

| Chant | Status |
|---|---|
| Abhaya Paritta | Not in CST, not in pali-chanting-text. Needs a source edition. |
| Jaya Paritta | Not in CST, not in pali-chanting-text. Needs a source edition. |

## 4. Next step

For each reviewed raw file: run `raw-to-sources` with `--type root`, then the formatting skills (`format-root-text`, `add-block-ids`). The vault annex (`4-SYSTEM/Guidelines/vault-annex.md`) should first declare this vault as a **collection vault** (see `4-SYSTEM/Guidelines/vault-variants.md` §1) and fix the block-ID scheme; that is a human task.

## 5. Promoted to `1-SOURCES/Text/` (2026-12-03)

| Chant | Source file | From |
|---|---|---|
| Mahāmaṅgala Sutta | `1-SOURCES/Text/mahamangala-sutta-cst-pi.md` | CST |
| Ratana Sutta | `1-SOURCES/Text/ratana-sutta-cst-pi.md` | CST |
| Tirokuṭṭa Sutta | `1-SOURCES/Text/tirokutta-sutta-cst-pi.md` | CST |
| Karaṇīya Mettā Sutta | `1-SOURCES/Text/karaniya-metta-sutta-cst-pi.md` | CST |
| Khandha Paritta | `1-SOURCES/Text/khandha-paritta-cst-pi.md` | CST |
| Mora Paritta | `1-SOURCES/Text/mora-paritta-cst-pi.md` | CST |
| Vaṭṭa Paritta | `1-SOURCES/Text/vatta-paritta-cst-pi.md` | CST |
| Dhajagga Paritta | `1-SOURCES/Text/dhajagga-paritta-cst-pi.md` | CST |
| Āṭānāṭiya Paritta | `1-SOURCES/Text/atanatiya-paritta-cst-pi.md` | CST |
| Aṅgulimāla Paritta | `1-SOURCES/Text/angulimala-paritta-cst-pi.md` | CST |
| Bojjhaṅga Paritta | `1-SOURCES/Text/bojjhanga-paritta-cst-pi.md` | CST |
| Pubbaṇha Sutta | `1-SOURCES/Text/pubbanha-sutta-cst-pi.md` | CST |
| Girimānanda Sutta | `1-SOURCES/Text/girimananda-sutta-cst-pi.md` | CST |
| Bodhi Pūjā | `1-SOURCES/Text/bodhi-puja-pi.md` | pali-chanting-text |
| Bojjhaṅga Sutta | `1-SOURCES/Text/bojjhanga-sutta-pi.md` | pali-chanting-text |
| Jayamaṅgala Aṭṭhagāthā | `1-SOURCES/Text/jayamangala-atthagatha-pi.md` | pali-chanting-text |
| Jinapañjara Paritta | `1-SOURCES/Text/jinapanjara-paritta-pi.md` | pali-chanting-text |
| Tiratana Vandanā | `1-SOURCES/Text/tiratana-vandana-pi.md` | pali-chanting-text |

- CST files: frontmatter added, `status: 0-raw`, body identical to the raw extract (not segmented, no block IDs). Cleaning logs are in `0-INBOX/temp/<file>/`.
- pali-chanting-text files: copied byte for byte, including their frontmatter, block IDs and platform identifiers; only the filename changed to this vault's naming rule.
- The decisions listed in sections 1 and 2 are still open.

## 6. Cut to the commonly chanted length (2026-12-03)

At the project owner's request, four CST source files now hold only the portion that is commonly chanted. The full extracts stay in `0-INBOX/raw-data/cst/`.

| Source file | What it holds now |
|---|---|
| `1-SOURCES/Text/khandha-paritta-cst-pi.md` | The verses only, from 'Virūpakkhehi me mettaṃ' to the end of the sutta; the prose introduction (paragraph 67) is left out |
| `1-SOURCES/Text/vatta-paritta-cst-pi.md` | Verses 79–82 only, from 'Atthi loke sīlaguṇo' to 'esā me saccapāramī'; verses 72–78 are left out |
| `1-SOURCES/Text/atanatiya-paritta-cst-pi.md` | Paragraph 277 only, the homage verses to the seven Buddhas from 'Vipassissa ca namatthu' to 'mahantaṃ vītasāradaṃ'; the rest of the sutta is left out. The longer chanted Āṭānāṭiya paritta contains verses that are not in CST; it is in atanatiya-sutta-pi.md |
| `1-SOURCES/Text/angulimala-paritta-cst-pi.md` | One sentence only, Aṅgulimāla's statement of truth 'yatohaṃ, bhagini, ariyāya jātiyā jāto … sotthi gabbhassā', taken from paragraph 351 as he speaks it; the rest of the sutta is left out |

- The cut points come from general knowledge of how these parittas are chanted, checked against the chanted Khandha and Āṭānāṭiya texts in pali-chanting-text. **They should be confirmed by a monk or chanting specialist.**
- Added `1-SOURCES/Text/atanatiya-sutta-pi.md`, the chanted Āṭānāṭiya paritta copied unchanged from pali-chanting-text, because most of its verses are not in CST.
- Dhajagga and Girimānanda are left as full suttas, since they are normally chanted in full.
