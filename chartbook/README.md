# CA Inter Audit — Chart Book (Rishabh Jain style)

A4 revision chart PDFs generated from ICAI CA Inter Auditing & Ethics study material, styled like CA Rishabh Jain sir’s SM Master Book demo (ruled page, Comic Neue/handwritten feel, blue headings, red keywords, flowchart layouts).

## Output

Generated PDFs (one per chapter) are written to:

`~/Desktop/CA Rishabh Jain/`

Also mirrored under `chartbook/output/`.

## Regenerate

```bash
cd /agent/repos/bia-website
python3 chartbook/generate_all.py          # all chapters
python3 chartbook/generate_all.py 1 6      # selected chapters
```

Requires: `reportlab`, `pymupdf`, fonts in `chartbook/fonts/`.

## Short forms used

FS, FRF, TCWG, SAAE, NTE, RoMM, IC, TOC, and SA numbers as in ICAI material.
