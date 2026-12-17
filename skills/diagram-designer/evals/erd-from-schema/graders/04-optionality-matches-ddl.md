---
type: llm
focus: trace
weight: 1
---

Optionality follows the DDL: the_loai to sach has an exactly-one parent side because sach.the_loai_id is NOT NULL, while the self-reference through the nullable the_loai_cha_id gives a zero-or-one parent side on the_loai.
