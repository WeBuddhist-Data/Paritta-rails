# ratana-sutta-cst-pi — cleaning log

## Run 2026-12-03

Profile:

```json
{
 "source_path": "0-INBOX/raw-data/cst/ratana-sutta-cst-pi.txt",
 "total_lines": 86,
 "issues": {
  "page_markers": {
   "count": 0
  },
  "running_headers": {
   "count": 0,
   "items": []
  },
  "repeated_lines_kept_as_text": [
   [
    "Idampi saṅghe ratanaṃ paṇītaṃ, etena saccena suvatthi hotu.",
    7
   ]
  ],
  "mid_word_spaces": {
   "count": 0
  },
  "encoding_artifacts": {
   "count": 0
  }
 }
}
```

Result: no page markers, running headers, stray spacing or encoding artifacts. Lines that repeat (verse refrains) are text and were kept. `cleaned.md` is identical to the raw file.
