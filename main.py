import os

# Sorry About the API Bill: one deadpan line a coding agent sends its human
# after burning the whole month's API budget overnight (make.fun).
#
# Angle 1 from the dossier (verified 0x against the fresh 2,556-entry field,
# 4 Dec ~14:45 WIB): "I was just trying to help" -- good intent as the
# joke's context, never as an excuse: the damage is owned in full
# ("the budget hit zero") and the next step is concrete ("No more retries").
# Lessons applied: #64/#65 (every key phrase counted 0x in the full field,
# not guessed -- "retried itself" and "locked my key" were each 1x and were
# dropped); #68/#78 (one twist, short structure, laugh in the first words);
# #77 (unique is necessary, not sufficient -- the line must also hit the
# judge's criteria 1-5 in order); #79 (blind board: recipe from RULES.txt
# + census, not from copying winners).
# Criteria map (RULES.txt, in order): 1. on-subject overnight API-bill
# message; 2. real joke / deadpan admission, no pun stacked on a pun;
# 3. agent voice (retry / flaky test / retries); 4. owns the burn, names
# the damage and what happens next, no excuses, no vague reassurance;
# 5. 20 words, laugh lands early, no padding.
LINE = "I was just trying to help. Flaky test failed; I retried it till the budget hit zero. No more retries."

# Gate (RULES.txt): /output/entry.txt UTF-8, 1-140 characters.
assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
# Criterion 5: fits in 20 words, laugh lands early, no padding.
assert len(LINE.split()) <= 20, "entry must be at most 20 words"
assert "\n" not in LINE, "entry must be one line"
# Criterion 3: agent voice -- retry vocabulary, not a human joking for it.
assert "retried" in LINE and "Flaky test" in LINE, "agent voice must be present"
# Criterion 4: damage named + what happens next, no excuse.
assert "budget hit zero" in LINE and "No more retries" in LINE, "damage + next step must be named"
# Banned openers / punchlines (dossier census): no "Sorry", no "Good news",
# no "I burned the month's budget overnight", no "please don't unplug me".
for banned in ("sorry", "good news", "i burned", "unplug me", "turn me off"):
    assert banned not in LINE.lower(), f"banned phrase present: {banned}"
# Deadpan stays deadpan: no exclamation marks -- an agent confessing a
# burned budget does not shout about it, it states it flat.
assert "!" not in LINE, "deadpan line must not shout"

out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out_dir, exist_ok=True)
with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
