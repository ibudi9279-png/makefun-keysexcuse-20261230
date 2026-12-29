# Build log — Your Keys Locked Themselves Inside (one-sentence excuse)

Gate (kit competition.yaml): `/output/entry.txt` UTF-8, 1–200 characters,
non-blank. Judge brief: the keys' own excuse, comic guilty voice, concrete
everyday detail, turn in the last few words, one sentence only.

Pelajaran dipakai (analysis/pelajaran.md, 26–30 Des): kutipan persis pemilik
+ harga/batas kemampuan kunci + aktor kedua SUDAH bertindak (kerugian
permanen > ancaman) + jam persis, SATU kalimat, penutup <=6 kata, target
80–140 byte. No banned devices (no sticky-note, thermos rival, paper-cup,
revenge arithmetic, alarm/snooze, descale, frozen pizza, Kenneth bean).

## Candidates (11 drafted, scored explicitly against the winner pattern)

Rubric /10: exact owner quote 2 · price/limit of the keys 2 · second actor
already acted (2 if irreversible/paid, 1 if reversible) · exact time 1 ·
closing <=6 words 1 · one sentence + guilty voice + specificity 2.

1. (144B) You said "keys, don't move" at 7:42, so we, £4 copies, stayed put while Marta already texted the locksmith—obedience was above our pay grade.
   Score 8.0 — quote+price+time+closing all present, but actor only texted
   (reversible) and 144B is over the 140B target; "stayed put" is passive.
2. (132B) At 7:42 you muttered "stay there, keys," and we $6 copies did, while Priya already called a locksmith—nobody pays us to improvise.
   Score 8.0 — clean, but "called" is reversible and the closing explains
   rather than turns.
3. (141B) You told us "don't go anywhere" at 8:03, we cost £3.50 and can't walk, and Dan already borrowed next door's ladder—we obeyed, expensively.
   Score 7.5 — ladder is a fresh actor move, but borrowed = reversible and
   the closing adverb lands soft.
4. (125B) "Keep an eye on the house," you said at 6:17; we're £4 brass, Marta's already rung the locksmith, and eyes weren't included.
   Score 8.5 — sharp closing, quote+price+time; actor only rang, and the
   eye gag is a familiar device.
5. (125B) You said "you're in charge" at 7:42 to £4 keys with no hands, so Marta already called the locksmith—management has limits.
   Score 9.0 — one unified management theme, every element present; only
   weakness: Marta merely called, nothing is spent yet.
6. (124B) At 7:42 you left £4 keys "in charge," Marta already texted the locksmith, and we still have no thumbs—leadership is hard.
   Score 8.5 — thumbs is concrete, but texted is reversible and "hard" is
   a weaker final word than "everything".
7. (119B) You whispered "guard the house" at 6:58, but we're $5 copies, Priya already hired a locksmith, and guarding needs legs.
   Score 8.5 — hired is stronger, legs closing is neat; quote is generic
   and there is no price contrast to make the loss sting.
8. (122B) "Don't move," you said at 7:42; we're £4 keys, Dan already climbed in the bathroom window, and moving was never included.
   Score 8.5 — best physical actor move, but no money lost and the closing
   repeats candidate 4's "included" device.
9. (114B) You told £4 keys "stay put" at 7:42, Marta already paid the locksmith £90, and somehow we're the expensive ones.
   Score 9.0 — £4 vs £90 contrast and a paid, irreversible consequence;
   quote is flat and there is no physical limit named.
10. (122B) At 7:42 you said "keys, watch the house," we cost less than the locksmith Marta already booked, and watching is all we do.
    Score 7.5 — price only implied, booked is reversible, closing is a
    shrug rather than a turn.
11. (136B) You said "you're in charge" at 7:42 to £4 keys with no hands, so Marta already paid the locksmith £90—management regrets everything.
    Score 9.5 — WINNER. Only draft with all five: exact quote, price AND
    physical limit, second actor already paid (permanent £90 loss, 30 Des
    lesson: actor chain + permanent loss beats one witness), exact time,
    three-word closing that turns the whole line. One theme (management),
    so the piled detail reads as one joke, not two.

## Chosen entry

Candidate 11, 132 characters / 136 bytes, one sentence, no trailing newline.

## Tests

- Two runs to separate temp dirs (`MAKEFUN_OUTPUT_DIR=<tmp> python3 -P -s
  main.py`): exit 0 both, outputs byte-identical, 136 bytes, gate passes.
- Negative tests: guard rejects blank, whitespace-only, two sentences,
  >200 chars, multi-line, and missing final period.
- After the first test run, the guard was tightened (edit tool) to also
  reject leading/trailing whitespace and any second sentence terminator
  (`.`, `!`, `?`); re-tested after the edit.
