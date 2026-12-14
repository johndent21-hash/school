# Textbook chapter splitter

A web page that splits a whole-textbook PDF into one PDF per chapter. It runs entirely in the browser, so the textbook is never uploaded anywhere.

The live copy is a Claude artifact: https://claude.ai/artifact/HSBsjvuLaLi9HNqTNg7iuh (private to its owner until shared). The source is in `app/`.

## How it works

1. **Reading the PDF.** pdf.js (`app/lib/pdf.min.mjs`) reads the bookmarks, the printed page numbers and the text on each page.
2. **Finding chapters**, in this order:
   - **Bookmarks.** Top-level bookmarks become rows. Rows with a chapter number are ticked; cover, contents, answers and index rows are left unticked.
   - **Running headings.** It looks for "Chapter N …" in the top or bottom 13% of each page, or in large type. A chapter starts where its number first appears, as long as that number is higher than the current chapter's and shows up on at least two pages within the next eight. The start then moves back up to three pages to the page with the largest type, which is the chapter opener. "Chapter 1 review" style headings are ignored, and so are pages that mention three or more chapter numbers (contents and answers pages). "Answers", "Glossary" and "Index" headings after the last chapter become separate unticked rows.
   - **Manual.** Page through the book in the preview and press "Start a new file here" at each chapter.
3. **Splitting.** qpdf 12.2 compiled to WebAssembly (`app/lib/qpdf.wasm`) runs in a Web Worker:
   `qpdf --empty --copy-encryption=in.pdf --pages in.pdf START-END -- out.pdf`
   Every chapter keeps the original file's encryption and permissions. A publisher-locked textbook gives locked chapters, and an unlocked one gives unlocked chapters. Printed page numbers (page labels) are kept too. Bookmarks inside a chapter are not carried over.
4. **Saving.** One ticked row saves as a PDF; several save as a zip containing a folder named "<textbook> chapters". File names follow `Prefix_ChNN_Title.pdf`, e.g. `Yr7_Ch07_Decimals.pdf`.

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
