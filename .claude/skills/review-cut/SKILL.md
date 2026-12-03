---
name: review-cut
description: Review a contact sheet, fix animation errors and verify final H.264 delivery.
---

# Review Cut

Run python build.py --preview. Inspect at least one frame per camera cut and the moments immediately surrounding prop transfers. Mark defects by time, asset and correction. Repair source and repeat. Run python build.py and inspect output/QA.txt. Verify the full decode, captions, speech ending, first frame, final joke, audio peaks and duration. Reopen the ZIP to confirm hidden .claude/skills, model weights, font, story, plates and demo are present. Document any limitations.
