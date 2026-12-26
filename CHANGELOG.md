# Changelog

## 1.8.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.7.1 — bugfix checkpoint

- Fixed `_classify_note_task` in `skills/compact-memory/compact_memory.py` to properly handle `=>` patterns
- Input containing `subject => object` patterns (e.g., `If user clicks => show menu`) now correctly classifies as `rule:` instead of `note:`
- The `=>` classification also works correctly when a type prefix (`note:`, `task:`) is present alongside the pattern

## 1.7.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.6.1 — code fixes checkpoint



Partial code published for continued development. Known issues: STATUS.md.

## 1.5.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.4.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.3.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.2.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.

## 1.1.0 — compact-memory-skill implementation

- Implemented `compact_memory()` function in `skills/compact-memory/compact_memory.py`
  - Converts prose notes to compact symbolic notation `<TYPE>:<VALUE>`
  - Four types: `task`, `note`, `rule`, `obs`
  - Splits input on sentence boundaries (`. `) and classifies each sentence
  - Rule patterns (`=>`) are detected and classified as `task` or `rule`
- Added FastAPI `/skill` endpoint in `app.py` for skill invocation
- All 4 unit tests passing in `test_compact_memory.py`

## 1.0.0 — work-in-progress checkpoint

Partial code published for continued development. Known issues: STATUS.md.
