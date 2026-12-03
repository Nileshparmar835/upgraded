# Fetch • a railway short for Claude Code

Play **output/Fetch.mp4** first. This is an original fictional short. A dog posts a ball by train. A suspicious conductor marks it and discovers who has really been trained. The narrator is synthetic American English, Kokoro am_michael. No reference voices, music, logos or footage were used in the film.

## Make a new short

Unzip into a writable folder. Open the **Studio** folder in Claude Code so it can read CLAUDE.md and .claude/skills. Paste the following prompt, replacing the idea.

> /direct-short Make a new 50–60 second short about a lighthouse keeper who receives tomorrow’s mail. Keep the dimensional scenery, expressive outlined characters, short subtitles and Michael voice. Invent a fresh mechanism and ending. Work in a sibling folder, show the script and contact sheet, review the cuts and finish the MP4. Use local tools only.

The Python renderer is a worked episode. Claude must write new staging and assets for each new idea. Changing the JSON alone only changes the voice and timing. There is no paid rendering or speech API. Claude access itself depends on your account. You can rebuild the demo without Claude and without downloading model weights.

## Rebuild

Use 64-bit Python 3.12, FFmpeg with ffprobe and libx264 on PATH. First-time pip setup needs internet or a local wheel cache. On Windows double-click Windows.bat to install in a private environment and render from the included narration. In a terminal use Windows.bat --voice to synthesize again. Allow several GB of free space. The Windows launcher is provided for convenience and was not tested on Windows.

On Linux or macOS run these from the extracted Studio folder.

    python3.12 -m venv .venv
    source .venv/bin/activate
    python -m pip install -r requirements.txt
    python build.py --preview
    python build.py --voice

Plain python build.py reuses the bundled narration and timing files. Add --sets to regenerate all plates with Blender 4.3 on PATH. This overwrites the scene and all PNGs in plates. Use a copy. The seven supplied camera renders are cached so ordinary builds do not need Blender. The demo uses a selection of those angles plus a scrolling illustrated carriage interior. The animation is composited in Python. Station.blend is the editable spatial set, not a timeline of the entire film. The demo is rendered at 1080 × 1920 with 864 × 1536 backgrounds.

## Files

- story.json, output/beats.json and output/words.json contain the performed script, line times and model-timed labels. Spelling groups may join short words.
- voice.py and duration_graph.py perform local synthesis and expose timing from the pinned model in a temporary copy. Keep the exact model and runtime pair.
- world.py, Station.blend and plates contain the procedural environment. cast.py draws the actor rigs. film.py controls framing, action and captions. music.py generates the original instrumental and effects.
- output includes the film, review sheet, subtitle file, voice, score, effects, mix and validation report. Subtitles already appear in the video.
- docs contains the nine-source analysis and production notes. The source videos are deliberately excluded.
- Model files come from https://github.com/thewh1teagle/kokoro-onnx/releases/tag/model-files-v1.0 based on https://huggingface.co/hexgrad/Kokoro-82M . See models/LICENSE-Apache-2.0.txt and FONT-LICENSE.txt. The timing helper and voice pipeline adapt existing local production utilities.
