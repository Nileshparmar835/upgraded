---
name: perform-voice
description: Render expressive English locally with the bundled Kokoro model and timed labels.
---

# Perform Voice

Run python voice.py story.json output. Keep am_michael and en-us across takes. Begin around 1.04 for the setup, 1.07 for motion and 0.95 for a reveal. Use connected phrases, a brief catch before a question and 0.3–0.7 seconds of silence for a reaction. Avoid acting tags. If phonemes merge, supply labels matching the printed groups as in the reveal row. Inspect output/words.json, diction and actual duration before animation. Regenerate after every script change.
