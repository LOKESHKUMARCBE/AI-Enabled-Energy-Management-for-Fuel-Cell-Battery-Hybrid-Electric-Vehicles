# README – Data package for ECMX-D-26-03146, version 4.0 (25 December 2026)

Title: Evidence matrix, search records, appraisal codes and verification log for “AI-Enabled Energy Management for Fuel Cell–Battery Hybrid Electric Vehicles: A Structured Critical Review of Evidence on Performance, Degradation and Deployment”.

Authors: Gokula Krishnan Agilan, Senthil Kumaran Selvaraj, G. Sundaramali, Lokeshkumar R., Giriraj Mannayee (Vellore Institute of Technology).

Licence: Creative Commons Attribution 4.0 International (CC BY 4.0); see the file LICENSE.

Repository: https://github.com/LOKESHKUMARCBE/AI-Enabled-Energy-Management-for-Fuel-Cell-Battery-Hybrid-Electric-Vehicles. Archive: Zenodo, DOI for all versions 10.5281/zenodo.25299232, which leads to the latest version.

## Files
- ECMX-D-26-03146_R4_S2_Evidence_Matrix_2026-12-25.xlsx: class, family, application, method, AI technique and role, and highest validation stage of all 131 records (S2); four validation axes of the 75 Class A studies (S2.2); search strings (S1).
- ECMX-D-26-03146_Coding_Workbook_R4_2026-12-25.xlsx: Q1–Q8 codes of the 59 appraised studies with the location of the evidence and the verification status; counts of Table 4 by formula; DP cases with ratios by formula; four-axis codes; automated re-check of revision 3; verification log.
- ECMX-D-26-03146_R4_S7_Verification_Log_2026-12-25.xlsx: verification log with 154 entries, including the 59 flagged entries.
- DP_ratio_cases.csv: 24 pairs of DP and controller values from nine studies, and six pairs of [105] that are reported separately (Table 8, Fig. 9).
- ECMX-D-26-03146_R4_Supplementary_Material_2026-12-25.docx: Supplementary Material S1–S7.
- ECMX-D-26-03146_Codebook_R4_2026-12-25.docx: definition of every variable and code, with rules, counts and examples.
- Scopus_rerun_export_2026-12-07.csv and Scopus_screening_2026-12-07_final.xlsx: raw export of the Scopus re-run (1,046 records) and the title-and-abstract decision for every record (713 candidates not assessed in full text, 260 excluded, 73 already in the reference set). Unchanged since version 2.0.
- figures/: Figs. 5 and 9 of revision 4 and the script that draws them from the data (make_figures.py).

## How far the codes were checked

The appraisal codes were drafted with an AI tool (Claude, Anthropic) and re-checked by an automated search. For 55 entries of the verification log (41 codes and 14 DP pairs), an author (G.K.A.) recorded an outcome with a finding from the article. For 99 entries, the AI tool proposed the code or value and the author recorded acceptance without an independent finding; for 47 of these, the tool could not open the article. These 99 entries are not manual verification. All other codes have not been checked by an author. There was no independent second coder.

## Versions
- Version 1.0 (7 December 2026): data of revision 2.
- Version 2.0 (16 December 2026, 10.5281/zenodo.25299233): data of revision 3. Agreement statistics withdrawn; Q2 code of [59] changed from P to N; paired DP values of [33] and [82] and four-axis codes added.
- Version 2.1 (17 December 2026, 10.5281/zenodo.25321692): version 2.0 with three corrected codes ([80] and [125], Q5a from 0 to Px; [92], Q7 from simulation to HIL, with its four-axis codes), the automated re-check and the codebook. The README of version 2.1 was not updated and still named version 2.0; its codebook was wrongly labelled version 3.0.
- Version 4.0 (25 December 2026, revision 4): 14 codes changed ([25] Q7; [56] Q3; [59] Q6; [62] Q2; [63] Q2; [101] Q5a; [102] Q2 and Q8; [112] Q8; [113] Q2; [115] Q5a and Q5b; [118] Q2; [123] Q2); four-axis codes of [25] and [30] updated; evidence note for Q6 of [27] corrected; ten DP pairs added ([25], [57], [97], [118]) and six pairs of [105] reported separately; verification log (S7) added. The number follows the revision of the manuscript. There is no version 3.0.

Reference numbers follow the article. The files of revisions 2 and 3 are available in the earlier versions.
