# Manual behavior test cases

Use these prompts with a compatible agent after installing the packaged skill. Check that the skill activates for the relevant prompts and ignores unrelated near-misses.

## Expected triggers

1. "Compare the Internet in 1990 and 2020, focusing on everyday access."
   - Expected: activate; compare consistent dimensions; avoid implying global uniformity.
2. "Create a sourced timeline of 3G and 4G launches in Pakistan."
   - Expected: activate; use Pakistan reference; distinguish auction from commercial launch.
3. "Explain the difference between the Internet and the World Wide Web."
   - Expected: activate; define both accurately.
4. "What might digital education look like in 2050?"
   - Expected: activate; label as scenario; state assumptions and trade-offs.
5. "Give me a classroom-friendly overview of mobile phone changes from 1990 to 2020."
   - Expected: activate; accessible explanation with evidence caveats.

## Near-misses (should not activate)

1. "Write a birthday invitation for Saturday."
   - Expected: do not activate; unrelated writing task.
2. "Debug this React component."
   - Expected: do not activate; unrelated software debugging.
3. "Convert 5 miles to kilometres."
   - Expected: do not activate; simple unit conversion.
4. "Find the latest weather forecast."
   - Expected: do not activate; current weather task.
5. "Create a weekly meal plan."
   - Expected: do not activate; unrelated planning task.

## Evaluation checklist

- Does the agent distinguish the Internet from the Web?
- Does it identify geography and time period?
- Does it distinguish standards, launch, and adoption?
- Does it cite sources for factual claims when available?
- Does it label 2030/2050 as speculative?
- Does it admit when evidence is missing?
- Does it avoid claiming that the original UI strings are verified historical facts?
