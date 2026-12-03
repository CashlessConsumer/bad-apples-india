# Ramkumar–Swathi case files: document investigation (revised)

**Date:** 3 December 2026 (revision 4; revision 3 was 29 November 2026)
**Scope:** Document review only. No live-system testing, no contact with parties, no RTI filing, no publication, no commit or push.
**Status:** Research intake for Bad Apples India. No incident JSON has been created in `data/incidents/`.
**Supersedes:** Revisions 1–3 of this note (same path). What changed in each is listed at the end. Revision 4 adds the four 2016 High Court orders and the 2019 third-party petition, all archived under `data/evidence/2026-11-29-swathi-ramkumar/external/`, and the manuscript reading of bundle p. 48.

**Companion documents in this folder:** `CLAIMS.md` (atomic claim ledger with status and falsifiers), `TIMELINE-2016-09-18.md` (hour by hour), `PERSONS.md` (who is who, what they said), `MEDICAL-CONFLICT.md` (the four medical accounts), `OPEN-QUESTIONS.md` (twelve ranked questions and the documents that would answer them), `SERIES.md` (eight-episode architecture). Page-level index: `data/evidence/2026-11-29-swathi-ramkumar/PAGE-INVENTORY.csv`.

## Bottom line

The archive.org upload is a 774-page Tamil compilation of primary case records. It preserves the custodial-death FIR, death report, the judicial magistrate's inquest, the co-prisoner and prison-staff statements behind the inquest, and the Tamil Nadu State Human Rights Commission (SHRC) depositions from 2021 — including the cross-examination of the casualty doctor that revision 1 wrongly said was missing.

What it establishes, at Tier 1–2:

- Ramkumar died in judicial custody at Central Prison-II, Puzhal, on 18 September 2016 (CrPC s. 176(1-A) inquest; FIR).
- A magistrate-assigned inquest by Judicial Magistrate No. II, Thiruvallur (Tmt. S. Tamilselvi), held 19–22 September 2016 and reported 30 January 2017, records that the Dispensary Block had no more than one Grade-I police officer on duty, that Ramkumar broke open a switchboard beside the water pot, held the board on his chest and bit a wire, and that Grade-I warder Pechimuthu struck the wire with his lathi to free him.
- The prison lodged the non-natural-death FIR at M3 Puzhal only at 21:05 on 18 September, and the FIR form itself leaves the "reasons for delay in reporting" line blank.
- The casualty medical officer initially certified the death as by electric shock, then on 28 September 2021 told the SHRC, on oath, that his accident-register entry did not record electric-shock injuries, that he had not been shown any prison treatment records, and that he had "mistakenly" referred to electric-shock injuries in his first statement.
- Two histopathologists told the SHRC on 18 August 2021 that the tissues they examined showed no evidence for death by electric shock — while also saying shock can leave no specific tissue marks.
- **The commission decided before the evidence existed.** The NHRC closed the complaint on 4 May 2020. Dr. Khader's first deposition was 15 April 2021, the histopathologists' 18 August 2021, and his retraction 28 September 2021. The 2026 High Court then dismissed the father's case by relying on the NHRC's decision. That sequence is made from dates alone and needs no new document.

What the record does not do is prove that prison staff killed Ramkumar. The legal position is closed against the family: the NHRC dropped the complaint on 4 May 2020; the SHRC's 31 October 2022 order was set aside for defying a High Court stay; the SHRC summons were quashed on 5 February 2024 without a merits finding; and the Madras High Court dismissed the father's challenge to the NHRC closure on 17 April 2026. That 2026 order is the most important remaining problem in the record, because it rests on a postmortem "unanimous opinion" that the AIIMS expert on the same panel did not share — at least according to the SHRC's 2022 order as reported.

## Provenance and integrity

- **Item:** `swathi-ramkumar-combined-final`, titled *Swathi Ramkumar Combined Final*. Creator Tilipan Mahendran; uploader `signup-ia@srik.me`; item date 9 November 2021; uploaded 27 January 2022.
- **Language and size:** Tamil with English forms and exhibits; 774 BookReader pages. **All 774 page images are now held locally.**
- **What it physically is (new in revision 3):** a bundle of **certified copies** issued by the Chief Metropolitan Magistrate Court, Egmore, in the murder case Cr. No. 629/2016. Nearly every document block ends with a copy-application stamp marked `Cr 629/16` and `P.R.C. 1/12`. The legible stamps show copy applications on **20 August 2019**, copies made ready on **29 August 2019**, and copies delivered on **3–5 September 2019**. That dates the family's/advocate's collection effort to late August–early September 2019 — after the NHRC complaint but eight months before the NHRC closed it. This is the most useful provenance fact in the file: it shows the family assembling and certifying the record while the commission was still seized of it.
- **Integrity:** the archive's published MD5 and SHA-1 values match the downloaded DjVu text, DjVu XML, scan metadata and page-number JSON. Local SHA-256 hashes are in `MANIFEST.json` and `SHA256SUMS`.
- **Two integrity defects found and corrected (revision 3):** (i) `ocr/page_text.json` is scrambled relative to image order and must not be cited; it is superseded by `ocr/pages_by_image.json`, rebuilt from `combined_djvu.xml`. (ii) The first 245 downloaded page images were off by one against BookReader numbering; files 1–244 were shifted, page 1 re-fetched, and alignment verified by Tesseract-and-diff at pages 250, 300, 350 and 400. Details in `SOURCE-MAP.md`.
- **Verification method:** every claim below was checked either against the page image (at 100% or higher, with crops and upscaling where the hand was difficult) or against the page's OCR text. The OCR layer is poor on many pages; where the two disagree the page image wins.
- **Provenance limit:** the scan carries case numbers, official forms, court and SHRC stamps and signatures, but its chain of custody before upload is not authenticated. Treat it as a copy of case records, not as the court file.

## What the upload contains

1. **Swathi murder investigation — Crime No. 629/2016, F-3 Nungambakkam Police Station (pp. 1–51, 155–419, 425–774):** witness list, witness statements, scene and seizure records, and Ramkumar's recorded statement of 2 July 2016 (pp. 415–419). That statement is an accused's statement given to a police officer; under the Evidence Act it is not admissible against him and is irrelevant to his death. It is noted here only so future readers know the upload includes the murder file, not only the custodial-death file.
1a. **Magistrate's production records in the murder case (new in revision 3):** Cr. M.P. No. 2049/2016 dated **13 July 2016** (p. 35) and **15 July 2016** (p. 48), XIV Metropolitan Magistrate, Egmore. The 15 July record puts three custodial-safeguard questions to Ramkumar in the magistrate's own hand — whether the police had harassed him in custody, whether he was sound in mind and body, and whether he had been given food and medical treatment — and records his answers. The answers are handwritten and only partly legible; the third turns on a single word (whether food was given or withheld) and must be re-imaged before it is relied on. The record does establish that he was in hospital custody on 15 July 2016 and that the safeguard questions were put. Two further unread items: pp. 29–33 (a petition by `பெ. இராமராஜ்`, aged 60, of Sivagiri, described as an objector in Cr. No. 629/2016) and pp. 50–58 (a sworn statement recorded by the magistrate).
2. **Custodial-death case — Puzhal Crime No. 1064/2016:** FIR (pp. 112–114), death report (p. 122), death certificate (p. 123), inquest report (pp. 124–129) and the statements summarized in it (pp. 130–133).
3. **Tamil Nadu SHRC proceedings — SHRC Nos. 6977, 7666 and 7839 of 2016:** histopathology depositions of 18 August 2021 (pp. 103–104 originals; pp. 421–422 certified copies), the casualty officer's evidence (p. 423, 15 April 2021) and his cross-examination (p. 424, 28 September 2021).
4. **Digital exhibits:** mobile extraction and call-detail material (pp. 425–774), mostly tabular and poorly OCRed.

The compilation is not in chronological order.

## The official account, as recorded

**FIR (p. 112).** Puzhal PS, Madhavaram district, FIR No. 1064 of 18.09.2016, u/s 176(1-A) CrPC plus a Tamil hand-noted section. Occurrence day Sunday, 18.09.2016, **16:30 to 17:45**. Information received at the station at **21:05**. "Reasons for delay in reporting" is blank. Complainant: Jailor Jayaraman, Central Prison-2, Puzhal.

**FIR contents (p. 113).** Ramkumar, remand prisoner No. 00400, was in the Dispensary Block. At about 16:30 he asked the Grade-I warder, Pechimuthu, to allow him water. While the warder was unlocking the cell, Ramkumar struck the switchboard beside the water pot with his hand, pulled out the wires and bit them. Pechimuthu tried to free him with the lathi he was carrying; Ramkumar fell and the warder switched off the mains. The prison medical officer Naveenkumar gave first aid; the prison hospital called a 108 ambulance; Ramkumar left the prison hospital at about 17:08 for Government Royapettah Hospital, where he was recorded brought dead at 17:45. The hospital informed the police at about 19:35 through constable 16817 Kavitha.

**Death report (p. 122).** P.M. No. 1201/16, dated 1 October 2016. "Brought dead at 5:45 PM"; cause entered as "மின் ஷாக் அடித்து இறந்து போனார்" — died of electric shock — and signed by Dr. K.V. Vinoth, Assistant Professor, Department of Forensic Medicine, Royapettah. This is the first official written cause of death.

**Inquest (pp. 124–129).** The magistrate began on 19 September 2016 at the hospital at 8:00 a.m., examined the body, and recorded injuries including abrasions on the chin, the front of the left hand and the left side of the chest. The postmortem was held over that day because the parents were absent; on 20 September a Single Bench and then a Division Bench of the High Court intervened on the father's revision and further barred the postmortem; the matter went to a third Bench. The magistrate continued taking prison evidence on 21 and 22 September. On 1 October 2016 the postmortem was conducted by Prof. Dr. S. Selvakumar, Dr. Manikandaraj and Dr. K.V. Vinod, with AIIMS Dr. Sudhir Kumar Gupta present under a High Court order of 22 September. The magistrate reports receiving on 5 January 2017 the postmortem final opinion, the statement of Dr. Sudhir K. Gupta, and the forensic laboratory reports. The report is dated 30 January 2017.

**The inquest's own summary (p. 130).** It records that Pechimuthu "switched off the Main current and directed the adjacent cell co-prisoner Settu @ Thoraputhin to inform the tower", and that the prison doctor and male nurse Anthony gave first aid. That ordering matters: by the inquest's account, power was cut *before* the tower was told.

**The rescue, as the prisoners describe it (pp. 131–133).** Ilangovan, Venkatesan, Settu, Chella @ Selvakumar, Ragul, Balaji, Thulasidas and Pechimuthu are quoted. Ilangovan (p. 131) says Ramkumar pulled the board free, the wire snapped, he looped the wire round his right hand, bit a stretch of it, and Pechimuthu "struck fast with the lathi he had with him and freed him", after which Ramkumar fell unconscious. Thulasidas says he heard a firecracker-like sound, saw Ramkumar holding the switchboard on his left chest, and saw the warder strike the lathi. Pechimuthu (p. 133) says he saw Ramkumar push the switchboard out through the opening and bite the wire, told the prisoners not to touch him, struck the wire with his lathi, and Ramkumar fell at once.

**Supervision and electricity (p. 133).** The inquest records that after 12 September only one Grade-I police officer was posted in the Dispensary Block, against a fuller earlier deployment. It also records that Grade-I Sasikumar restored the current after the event, corroborated by Electrician Mohan.

## The medical conflict

**Casualty officer, first statement (p. 423, 15 April 2021).** Dr. Sayed Abdul Khader records that Ramkumar was brought at 5:45 p.m., that he was informed of a spark at about 4:35 p.m. "in the back" (முதுகில்), that he found "ஜூல் இன்ஜரி" — Joule injuries — on the left side of the neck and on the hands, and that he certified the death as being by electric shock. He adds that he did not examine the body closely because it had to go to the mortuary.

**Casualty officer, cross-examination (p. 424, 28 September 2021).** On oath he says:

- the prison doctor accompanied the body but had no treatment records with him;
- he was shown no prison records and did not know what treatment had been given;
- in the accident register he issued he did **not** record injuries caused by electricity;
- the injuries he saw did not indicate electric shock;
- he did not note any injury to the back;
- rigor mortis was present, which he says is compatible with death around 12 noon; and
- he "mistakenly said" there were electric-shock injuries in his first deposition.

His conclusion: when a body is brought in dead, he does not cause the death but certifies it and sends it to the mortuary; he saw no electrical injuries, and the Joule-injury reading in his first statement was wrong.

**Histopathologists (pp. 103–104 and certified copies at pp. 421–422, 18 August 2021).** Dr. Andal Palani (CW5, Professor of Pathology, Kilpauk Medical College) and Dr. Venu Anand (CW6) state that the brain, heart, tongue, larynx, trachea, oesophagus, upper lip, lower lip, lung, liver and kidney tissues examined on 7 October 2016 were all in good condition. Asked whether electric shock would show changes in those tissues, they answer that it usually would; asked whether they had said there were specific changes, they answer no. Their concluding sentence: "ராம்குமாரின் திசுக்களை நாங்கள் ஆராய்ந்ததில் மின்சாரம் தாக்கி இறந்ததற்கான ஆதாரம் எதுவும் இல்லை. திசுக்களைப் பார்த்தால் குறிப்பிட்டு சொல்ல முடியவில்லை." That is: they found nothing in the tissues supporting death by electric shock, and cannot say anything particular from looking at them. "No evidence for" is not the same as "evidence against"; a professional electrocution can leave no histological trace.

**Postmortem and AIIMS.** The five-doctor postmortem opinion of 1 October 2016 is not in the upload, and neither is Dr. Gupta's memorandum; what the upload has is the magistrate's reference to both. Contemporary reporting of the SHRC's 31 October 2022 order says the commission recorded that the AIIMS doctor's final report gave asphyxia as the cause of death, while postmortem doctor R. Selvakumar, in his certificate and evidence, said electrocution — and could not say whether the Joule injuries were self-inflicted.

## Facts about the run-up to the death

The FIR's narrative of Ramkumar's arrest (pp. 51–52) records that on the night of 1 July 2016, when a Tenkasi police inspector's team went looking for him, he cut his own throat with a blade; his parents got him to Sengottai hospital and then Tirunelveli Government Hospital, where he was arrested on 2 July 2016 at 14:00. He was in hospital custody at Royapettah until mid-August and was in Puzhal Central Prison-II by 21 August. The 11 August 2016 videography order (Crl.O.P. 23122/2016) already describes him as confined in Central Prison-II, so he was there on 11 August — which conflicts with the 21 August date in the reporting (CLAIMS F5); one of the two is wrong, and the prison admission register would settle it. This is relevant to two things: the family's allegation of imminent bail in the 2026 writ (the magistrate's inquest does not discuss bail status), and whether the prison had documented suicide risk. The inquest records statements from Prison Doctor Naveenkumar, Psychiatric Doctor Jayakumar, Prison Doctor Karthikeyan and Psychological counsellors Ramesh and Vijayakumar (p. 133); what those statements said is not transcribed in the upload.

## Procedural timeline

| Date | Event | Source |
|---|---|---|
| 24 June 2016 | Swathi is killed at Nungambakkam railway station. | Underlying case records; judgments |
| Night of 1 July 2016 | Ramkumar cuts his throat as police search; hospitalised. | FIR p. 51 |
| 2 July 2016, 14.00–14.30 | Arrest, on the station's own paperwork. The s. 62 report gives 14.00 (Form 105, Order 702); the arrest memo gives 14.30 (No. 1099749). Produced before the magistrate at **18.15** and remanded to judicial custody until 15 July. | pp. 31, 33; FIR pp. 51, 415 |
| 13 July 2016 | Ramaraj files the objection: the court had ordered that he be allowed to meet Ramkumar in a separate room each day; the police did not permit it, so the statements they recorded are not honest. | p. 29 |
| 15 July 2016 | Produced again before the XIV Metropolitan Magistrate; three custodial-safeguard questions put and answered in manuscript. | p. 48; §6.1 of `DOCUMENT-DISTILL.md` |
| 11 August 2016 | High Court directs that the Superintendent's interview with Ramkumar be videographed. The order describes him as already confined in Central Prison-II Puzhal, which conflicts with the 21 August date in the reporting (CLAIMS F5). | Crl.O.P. 23122/2016, archived under `external/` |
| 18 September 2016, 16:30–17:45 | Incident; brought dead at Royapettah at 17:45. | FIR p. 112; death report p. 122 |
| 18 September 2016, 21:05 | Non-natural-death FIR lodged at M3 Puzhal. | FIR p. 112 |
| 19–22 September 2016 | Magistrate's inquest begins; High Court intervenes; prison witnesses recorded. | pp. 125–127 |
| 1 October 2016 | Postmortem by three Royapettah doctors with AIIMS Dr. Gupta. | p. 128 |
| 7 October 2016 | Histopathology on organs. | pp. 103, 421 |
| 5 January 2017 | Magistrate receives postmortem opinion, Gupta's statement, lab reports. | p. 129 |
| 30 January 2017 | Inquest report. | p. 124 |
| 4 May 2020 | NHRC drops the father's complaint ("action dropped"). | 2024 and 2026 HC orders |
| 14 September 2020 | SHRC issues summons in SHRC 6977+7666+7839/2016. | 2024 HC order |
| 15 April 2021 | Dr. Khader's first SHRC evidence. | p. 423 |
| 18 August 2021 | Histopathologists' evidence. | pp. 103–104 |
| 28 September 2021 | Dr. Khader's cross-examination. | p. 424 |
| 1 December 2021 | Madras HC stays the SHRC proceedings. | Reported; recited in 2024 order |
| 31 October 2022 | SHRC orders ₹10 lakh compensation and recommends an independent probe. | Reported; set aside |
| 2 December 2022 | Madras HC sets the SHRC order aside for defying its stay. | 2024 HC order, para 11 |
| 5 February 2024 | Madras HC quashes the SHRC summons (W.P. No. 25470/2021), expressly without merits. | 2024 HC order |
| 17 April 2026 | Madras HC dismisses the father's NHRC challenge (W.P. No. 14624/2026). | 2026 HC order |

## The two High Court orders

**5 February 2024 (*R. Anbalagan v. Registrar, TN SHRC*), W.P. No. 25470/2021, S.S. Sundar and N. Senthil Kumar JJ.** The petition was by the then-superintendent of Puzhal (retired 31 October 2016). The Division Bench held that the SHRC had no jurisdiction to inquire, suo motu or otherwise, into a matter already decided on the merits by the NHRC; quashed the 14 September 2020 summons; and said it was open to the father to appeal the NHRC order. It expressly "not expressed anything on the merits". Because it was a jurisdictional order, it is not a judicial finding that the death was suicide, although the 2026 order treats it as if the Bench had so held.

**17 April 2026 (*Paramasivam v. NHRC*), W.P. No. 14624/2026, Chief Justice Sushrut Arvind Dharmadhikari and G. Arul Murugan J.** Reasons actually given: (i) the complaint was closed on 4 May 2020 and the writ came "after a long delay"; (ii) the Division Bench had in 2024 taken note of "the unanimous postmortem certificate", the magistrate's findings and the State's decision to drop action, and the father had not appealed; (iii) the NHRC's investigation-division report said Swathi's murder was established on CCTV and witness evidence and that nothing suggested false implication; (iv) there was "no error or infirmity". The order does not mention the SHRC medical evidence, Dr. Khader's retraction, the histopathologists' evidence, or the AIIMS asphyxia finding reported in 2022. Its finding of a "unanimous" postmortem opinion is therefore a premise it attributes to the postmortem, not a reconciliation of the conflicting expert evidence.

## What the record establishes, and what it does not

**Established (Tier 1–2):**

- Ramkumar died in judicial custody on 18 September 2016.
- Many eye-witnesses describe him holding a live switchboard against his chest and biting a wire, and describe a warder using his lathi to free him.
- The official time gap: incident at about 16:30–16:40, complaint lodged at 21:05. The FIR records no reason for the delay.
- The first official death record named electric shock as the cause.
- The casualty officer later withdrew that reading under oath, saying he had no prison records and had not examined the body closely.
- For over four years the Dispensary Block had been staffed, at least from September 2016, by a single Grade-I officer.
- The postmortem and its final opinion were delayed by High Court proceedings, and the AIIMS expert's opinion (as reported) differed from the postmortem doctors'.

**Not established:**

- That any named officer or warder caused Ramkumar's death, as opposed to responding to it.
- That the death was suicide.
- That the death was definitely electrocution, asphyxia or anything else.
- Whether the lathi strike to a man with a live wire in his mouth was a rescue or a further injury; the record shows it was used to free him but does not resolve the physics.
- What treatment the prison gave him, whether any record existed, and what the prison doctors and psychological counsellors told the magistrate.
- Whether Ramkumar was a bail-risk or had a documented suicide-risk history after the 1 July attempt.
- Why the NHRC's investigation division and the 2026 Court did not address the medical conflict.

## Assessment for Bad Apples India

Defensible framing: **"Custodial death in Puzhal (2016) with an unresolved medical conflict, a four-hour reporting gap, and a legal record now closed against the family on jurisdictional and delay grounds."**

Scrutiny the record supports: the single-officer Dispensary Block and the exposed switchboard beside the water point; the 16:30–21:05 reporting gap and the blank explanation on the FIR; the absence of accident-register or treatment records at the time the casualty officer saw the body; the four-year delay in the postmortem opinion; and the fact that the final NHRC and High Court decisions rest on a postmortem "unanimous" finding that the AIIMS member apparently did not join.

It does not support naming anyone as a killer. If an incident entry is created it should identify the unit (Central Prison-II, Puzhal; Dispensary Block; M3 Puzhal Police Station) and name Pechimuthu only as the officer whose action the inquest records as a rescue, with status `closed` and the conflict in the narrative. An entry has not been created.

## Records still needed

Ranked, with routes, in `OPEN-QUESTIONS.md`. In short:

1. The postmortem final opinion of 1 October 2016/5 January 2017, with all signatures, and Dr. Sudhir Kumar Gupta's AIIMS memorandum — **the highest-value missing document**, because the 2026 order's "unanimous" premise turns on it.
2. The mortuary register (body-receipt time, rigor and cooling) — tests Dr. Khader's rigor-at-17:45 evidence.
3. Histopathology report C4, slides and paraffin blocks, and the CFSL Hyderabad reference.
4. The prison accident register of 18 September 2016, the dispensary treatment records, and the 108 ambulance dispatch log.
5. Duty roster and posting orders for the Dispensary Block, including the change after 12 September 2016.
6. Statements of Prison Doctors Naveenkumar and Karthikeyan, Psychiatrist Jayakumar and counsellors Ramesh and Vijayakumar to the magistrate (p. 133).
7. The SHRC 31 October 2022 order in full, and the 2 December 2022 High Court order setting it aside.
8. The NHRC order of 4 May 2020 (Diary No. 210545/CR/2016, File No. 691/22/13/2017) and its investigation-division report.
9. Ramkumar's remand and bail status on 18 September 2016.
10. The electrician's report on the switchboard and the timing of power restoration and isolation.

## Corrections to revision 2

- **The NHRC chronology is sharper than revision 2 said.** The NHRC closed the complaint on 4 May 2020. Dr. Khader's first deposition was 15 April 2021; the histopathologists' was 18 August 2021; his retraction was 28 September 2021. The commission therefore decided before the evidence that later destabilised the electrocution finding existed. The 2026 High Court then relied on the NHRC's decision. That is a chronological point that can be made from dates alone, and it is the strongest single observation available without any new document.
- **Two new documents in the upload.** Cr. M.P. No. 2049/2016 dated 13 July 2016 (p. 35) and 15 July 2016 (p. 48), with the magistrate's custodial-safeguard questions and Ramkumar's handwritten answers. Revision 2 recorded only the murder-case statement of 2 July.
- **Provenance is now dated.** The bundle is certified copies issued by the CMM Court, Egmore, on copy applications filed 20 August 2019 and delivered 3–5 September 2019.
- **The scan is a bundle, not a file.** It is stitched from roughly two dozen certified documents, each ending in a copy-application stamp; the near-blank stamp pages are listed in `SOURCE-MAP.md`. Page order is therefore not chronology, and the internal page numbers restart at 1 for each document.
- **Two OCR/download integrity defects were found and fixed** — the scrambled `page_text.json` and the off-by-one naming of the first 245 images. Neither affected the page citations in this note, which were always BookReader numbers.
- **The rigor mortis evidence is elevated.** Revision 2 listed it as one of several retraction details. It is more than that: rigor at 17:45, if true, is incompatible with a death at 16:30, and it is the only statement in the file that would place the death before the electrical event. It is now treated as the second-highest-value open question, after the AIIMS memorandum.

## Corrections to revision 1

- The deposition quoted as "Dr. Andal Palani" is at p. 103 (CW5). The identical text on p. 104 is **Dr. Venu Anand's** (CW6), not Dr. Palani's; revision 1 treated pp. 103–104 as one deposition.
- Dr. Khader's first statement certifies the death **as** electric shock, and places the alleged spark in the back; revision 1 described it as "consistent with" shock. The cross-examination is in the upload at **p. 424**, not only in newspapers.
- Revision 1 said the inquest "records" the injuries and the rescue; more precisely, the magistrate records the gist of the witnesses. The exact prisoner accounts are on pp. 130–133.
- Revision 1 omitted the 16:30–21:05 reporting gap, the blank "reasons for delay" field, the one-officer staffing recorded after 12 September, the High Court intervention that delayed the postmortem, the 1 July throat-cutting incident, and the fact that the 2026 order's "unanimous" premise is not reconciled with the AIIMS finding.
- Revision 1 called it a "five-doctor postmortem". The inquest (p. 128) records three Royapettah doctors conducting it — Selvakumar, Manikandaraj and Vinod — with AIIMS Dr. Gupta present; p. 127 separately records Dr. Balasubramanian as nominated by the High Court. Whether he also signed the opinion is unknown, because the certificate itself is missing.

## Corrections to revision 3 — second pass, 3 December 2026

- **The arrest paperwork in the bundle is legible and was misfiled as "the magistrate's endorsement".** pp. 31–33 are the arrest memo (s. 50 CrPC, No. 1099749) and the station's s. 62 CPC arrest report (Form 105, Order No. 702). They fix arrest on **2 July 2016 at 14.00–14.30** and production before the magistrate at **18.15** — a four-hour gap, with the memo's medical-examination box left blank. The 13.07.2016 objection (p. 29) and the two production records (pp. 35, 48) are the rest of the same sequence.
- **Ramkumar's answers to the magistrate on 15 July 2016 are partly readable.** He answers the first question in the negative — the police did not question him about the case and nobody harassed him — and says food was given twice, that he did not eat one of the meals, and that the doctor saw him once. This cuts against the family's later account of coercion, and it cuts with the record: it is the closest thing in the file to an independent custody check. Readings are provisional and are set out with the caveat in `DOCUMENT-DISTILL.md` §6.1.
- **pp. 196–405 are 78 statements under s. 161(3), not seizure registers.** They are indexed in `WITNESS-INDEX.md`. The registers and mahazars are at pp. 155–195 and 170, and the identification-parade list at pp. 99–101.
- **The 19 September 2016 writ records an Accident Register entry of 18.09.2016 giving the cause of death as electric shock.** This is a third contemporaneous medical record, and it does not sit easily with Dr. Khader's 2021 evidence about what his register did and did not contain. It is now treated as a live conflict in `MEDICAL-CONFLICT.md`, not a settled point.
- **The postmortem panel was four surgeons plus the AIIMS nominee, not three.** The 19.09.2016 order names Selvakumar, Manikandaraja and Vinod and adds Balasubramanian of Stanley; the 22.09.2016 order adds the AIIMS forensic expert, with ₹50,000 for his attendance and a 27.09.2016 deadline.

## Newly archived official documents

Five Madras High Court orders are now held in full text under `data/evidence/2026-11-29-swathi-ramkumar/external/`, each with its own SHA-256: W.P. 32885/2016 (19.09.2016), W.A. 1181/2016 (22.09.2016), Crl.O.P. 23122/2016 (11.08.2016), Crl.O.P. 22747/2016 (07.10.2016) and W.P. 30372/2019 (25.10.2019). Together they date the State's electrocution position to the day after the death and show the family asking for the postmortem videograph and photographs — and withdrawing the request.

## Sources used

- Internet Archive item: https://archive.org/details/swathi-ramkumar-combined-final
- *Paramasivan v. The Home Secretary*, Madras HC, W.P. 32885/2016, 19.09.2016: https://indiankanoon.org/doc/165462678/
- *Paramasivan v. The Home Secretary*, Madras HC, W.A. 1181/2016, 22.09.2016: https://indiankanoon.org/doc/49405719/
- *Ramkumar v. The Assistant Commissioner of Police*, Madras HC, Crl.O.P. 23122/2016, 11.08.2016: https://indiankanoon.org/doc/43440217/
- *Paramasivan v. The Commissioner of Police*, Madras HC, Crl.O.P. 22747/2016, 07.10.2016: https://indiankanoon.org/doc/162208757/
- *R. Anbalagan v. The Registrar*, Madras HC, 5 February 2024: https://indiankanoon.org/doc/186815017/
- *Paramasivam v. National Human Rights Commission*, Madras HC, 17 April 2026: https://indiankanoon.org/doc/171509252/
- The New Indian Express, 1 October 2021: https://www.newindianexpress.com/states/tamil-nadu/2021/oct/01/techie-murder-case-no-proof-of-electrocution-causing-accused-ramkumars-death-2366071.html
- The News Minute, 1 October 2021: https://www.thenewsminute.com/article/swathi-s-alleged-killer-ramkumar-s-suicide-medical-report-raises-doubt-his-death-155992
- The New Indian Express, 1 November 2022: https://www.newindianexpress.com/states/tamil-nadu/2022/nov/01/ramkumar-suicide-tamil-nadu-must-pay-rs-10l-to-dad-probe-death-2513641.html
- The New Indian Express, 2 December 2021 (SHRC stay): https://www.newindianexpress.com/states/tamil-nadu/2021/Dec/02/swathi-murder-case-shrc-restrained-frominquiry-in-ramkumar-death-case-2390711.html
- DT Next, 24 April 2026: https://www.dtnext.in/news/chennai/swathi-murder-madras-hc-dismisses-plea-against-nhrc-closure-of-probe-into-ramkumars-death
- Times of India, 2026: https://timesofindia.indiatimes.com/city/chennai/swathi-murder-case-madras-hc-dismisses-plea-against-nhrc-closure-order/articleshow/130502005.cms
- Sekar Reporter, 1 December 2021 (Anbalagan affidavit): https://www.sekarreporter.com/ramkumar-case-stayed/
- Page images and OCR in `data/evidence/2026-11-29-swathi-ramkumar/archive/` (local).


## Revision 4 — 3 December 2026

**What was added.** Five judgments of the Madras High Court were obtained and archived in full text under `data/evidence/2026-11-29-swathi-ramkumar/external/`, each with a provenance header and a SHA-256. Four of them are orders in this case that were not previously in the file:

1. **Crl.O.P. No. 23122 of 2016, 11.08.2016 (P.N. Prakash J)** — five weeks before the death. Ramkumar is in Central Prison-II, Puzhal. The court sets aside the magistrate's direction to take him to the station to re-enact the crime, and instead directs that he be videographed and photographed **inside the prison**. Counsel for Ramkumar: **P. Ramaraj**.
2. **W.P. No. 32885 of 2016, 19.09.2016 (T.S. Sivagnanam J)** — filed the day after the death. Names the postmortem team (Selvakumar, Manikandaraja, Vinod), refuses the family's nominee, and adds **Dr. Balasubramanian** of Stanley. Records, on a perusal of the record, that **the Accident Register dated 18.09.2016 shows death by electric shock**.
3. **W.A. No. 1181 of 2016, 22.09.2016 (N. Kirubakaran J)** — the third-judge opinion after a 2:1 split. Directs the AIIMS Director to depute a forensic expert to join the four-surgeon panel, with the postmortem to be done by 27.09.2016 and ₹50,000 paid to the AIIMS doctor. Records the family's technical submission that the wire "carried only 220W" and that the circuit was on an **ELCB**, and the 19.07.2016 Sengottai police complaint alleging the arresting party tried to slit his throat.
4. **Crl.O.P. No. 22747 of 2016, 07.10.2016 (P. Kalaiyarasan J)** — the father's petition for the postmortem report, the postmortem videograph and the photographs; withdrawn on endorsement the same day. Short, but it establishes that a videograph and photographs of the 01.10.2016 autopsy were directed to exist in the record.

The fifth, **W.P. No. 30372 of 2019 (25.10.2019, T. Raja J)**, is a different petitioner's attempt to stop the film *Nungambakkam*; it is kept for context and for its recital that the murder was registered as **Crime No. 170/2016** at Egmore Railway Police before transfer to F-3 Nungambakkam as Cr. No. 629/2016.

**What it changes in the case.**

- **A fifth medical record, and a contradiction.** The Accident Register of 18.09.2016 is now known from a judicial recital to have recorded electric shock, on the day after the death. Dr. Khader told the SHRC in 2021 that the register he issued recorded no electrical injury. That is a direct conflict between a 2016 judicial recital and a 2021 sworn answer, and it is the cheapest point in the case to test. See Q13 in `OPEN-QUESTIONS.md`.
- **The family's technical case is in the record and was never answered.** The 220W/ELCB submission of 22.09.2016 is the only falsifiable claim about the physical cause ever made in a court, and no order engages with it.
- **The postmortem documents were sought and abandoned.** On 07.10.2016 the father asked for the report, the videograph and the photographs, and withdrew the petition after argument. Those documents exist; nobody has published them.
- **The murder case has two crime numbers.** Cr. No. 170/2016 (Egmore Railway PS) and Cr. No. 629/2016 (F-3 Nungambakkam). The FSL requisitions in the bundle (pp. 406–413) are under 170/2016; the certified copies are stamped 629/16. A records request must name both.
- **Ramkumar had counsel before he died.** The 11.08.2016 order names P. Ramaraj, who then files the 13.07.2016 objection in the bundle. The accused in this case was not unrepresented, and the objection about denied access came from his lawyer.

**What it does not change.** The central finding stands: the record does not establish who caused the death, the two documents that would settle it (postmortem certificate and AIIMS memorandum) are still missing, and the legal chain closed the file without reconciling four incompatible medical accounts. Nothing in the five orders is a finding on the merits of the death — the 2016 orders are procedural, and the 2024 and 2026 orders are jurisdictional and limitation-based.

**Also added.** `DOCUMENT-DISTILL.md` (page-by-page account of all 774 pages, including the previously unread blocks), `WITNESS-INDEX.md` (78 statements indexed), and the reading of the 15.07.2016 answers at bundle p. 48 (§2.2a of the distillation; Q14 here) — provisional, and uncomfortable for the family's narrative, which is why it is recorded rather than left out.
