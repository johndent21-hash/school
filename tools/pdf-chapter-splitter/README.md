# Textbook chapter splitter

A web page with three modes, chosen with the Split / Merge / Unlock toggle in the header. **Split** turns a whole-textbook PDF into one PDF per chapter. **Merge** joins several PDFs into one. **Unlock** makes unlocked copies of PDFs. It runs entirely in the browser, so files are never uploaded anywhere. Open the page at `#merge` or `#unlock` to start in that mode.

The live copy is a Claude artifact: https://claude.ai/artifact/HSBsjvuLaLi9HNqTNg7iuh (private to its owner until shared). The source is in `app/`.

## How it works

1. **Reading the PDF.** pdf.js (`app/lib/pdf.min.mjs`) reads the bookmarks, the printed page numbers and the text on each page.
2. **Finding chapters**, in this order:
   - **Bookmarks.** Top-level bookmarks become rows. Rows with a chapter number are ticked; cover, contents, answers and index rows are left unticked.
   - **Running headings.** It looks for "Chapter N …" in the top or bottom 13% of each page, or in large type. A chapter starts where its number first appears, as long as that number is higher than the current chapter's and shows up on at least two pages within the next eight. The start then moves back up to three pages to the page with the largest type, which is the chapter opener. "Chapter 1 review" style headings are ignored, and so are pages that mention three or more chapter numbers (contents and answers pages). "Answers", "Glossary" and "Index" headings after the last chapter become separate unticked rows.
   - **Chapter title pages.** Pages whose largest type is well above the book's usual largest type. This is used automatically when no running headings are found.
   - **Manual.** Page through the book in the preview and press "Start a new file here" at each chapter.
3. **Splitting.** qpdf 12.2 compiled to WebAssembly (`app/lib/qpdf.wasm`) runs in a Web Worker:
   `qpdf --empty --copy-encryption=in.pdf --pages in.pdf START-END -- out.pdf`
   Every chapter keeps the original file's encryption and permissions. A publisher-locked textbook gives locked chapters, and an unlocked one gives unlocked chapters. Printed page numbers (page labels) are kept too. Bookmarks inside a chapter are not carried over.
4. **Clear** returns to the empty drop zone. If you have made edits, it asks for a second click first. The file-name prefix is kept.
5. **Saving.** One ticked row saves as a PDF; several save as a zip containing a folder named "<textbook> chapters". File names follow `Prefix_ChNN_Title.pdf`, e.g. `Yr7_Ch07_Decimals.pdf`.

## Merge mode

- Add PDFs by dropping them or choosing several at once. Put them in order with ▲ ▼ or Sort A–Z (numeric-aware, so "2 …" comes before "10 …"), name the result, and download one PDF. Clear works as in split mode.
- Command: `qpdf --empty [--encrypt …] --pages a.pdf 1-z b.pdf 1-z … -- out.pdf`. Printed page numbers from each file are kept.
- If any input is locked, the merged file is locked with AES-256. It gets the strictest permissions of all the locked inputs, under a random owner password that is never shown. Unlocked inputs produce an unlocked result.
- PDFs that need a password to open are skipped, and the page says so.
- Tested: NCM Ch 1 (unlocked) + Ch 12 (locked) gave 90 pages in the chosen order, locked with no print, copy or edit, and printed page numbers 2–37 then 496–549. Two unlocked files gave an unlocked result.

## Unlock mode

- Add one or more PDFs. Each is checked with qpdf and shown as locked (with what it blocks), needing a password to open (with a password box), or not locked.
- Command: `qpdf --decrypt [--password=PW] in.pdf out.pdf`. This removes print/copy/edit restrictions, and also the open password when the right one is typed. One file downloads as `Name_unlocked.pdf`; several download as `Unlocked PDFs.zip`. The originals are not changed.
- A wrong password is reported on that row, and the other files are still unlocked.
- The page reminds the user to unlock only PDFs they have the right to print, copy or edit, because a publisher's lock usually reflects its licence terms.
- Tested: the NCM Ch 12 file (AES-256, no print/copy/edit) became an unlocked 54-page PDF. A 259-page file with an open password was unlocked with the right password and refused with a wrong one.

## Tested

Testing used books built from the New Century Maths 7 chapter PDFs in `Year-7-Standard`, with an added cover, contents, answers, glossary and index:

- 259 pages, no bookmarks: all 6 chapters and the 3 back-matter sections found at the right pages.
- 389 pages, 18.5 MB, AES-256 locked: all 9 chapters found. The text was read in about 3 s and split in about 2 s (headless Chromium). Every chapter stayed locked with the same permissions.
- The same book with bookmarks, and with an open password: both correct.
- A PDF with no text: falls back to manual splits.

## Limits

- A scanned textbook (images only, no text layer) cannot be read for headings. Use bookmarks or manual splits.
- Books whose running heads don't say "Chapter/Unit/Topic/Module N" need bookmarks or manual splits.
- Answers printed at the back stay in their own row. They are not attached to each chapter.

## Third-party code

pdf.js 6.5.438 (Apache 2.0) and qpdf 12.2.0 via `@neslinesli93/qpdf-wasm` 0.3.1 (Apache 2.0 / ISC). Licences are in `app/lib/THIRD-PARTY-LICENSES.txt`.
