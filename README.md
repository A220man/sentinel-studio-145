# Sentinel Studio 145

Current version: `1.9.0`.

> Work in progress. This checkpoint may be incomplete or fail tests. See PLAN.md and STATUS.md before use.


Compact Memory Skill implementation.

## Overview

This skill converts prose notes into a compact symbolic notation, storing one fact per line with consistent operators. The notation uses four types:

- `note:<content>` — a plain note
- `rule:<subject> => <object>` — a rule or implication
- `obs:<observation>` — an observation
- `task:<description>` — a task

## Skill Endpoint

POST `/skill` with JSON body:
```json
{
  "skill": "compact-memory",
  "input": "<prose notes>"
}
```

Returns JSON with compacted lines.

## Implementation

- `skills/compact-memory/SKILL.md` — notation and write discipline
- `skills/compact-memory/compact_memory.py` — conversion logic
- `app.py` — FastAPI serving the skill

## Tests

- `test_compact_memory.py` — 3 passing tests covering empty input, basic conversion, and multiple lines

## License

Apache-2.0

Maintainer: Ryan Vo <ryandtvo@gmail.com>
