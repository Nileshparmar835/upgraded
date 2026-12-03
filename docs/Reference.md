# Nine reference films • director’s notes

Compared full-length local speech-recognition passes, time-sampled frames, change measurements and audio levels. See Measurements.md. Transcriptions can mishear names or numbers. The table describes the stories as presented, without endorsing historical, scientific or financial claims.

| Suffix | Opening and development | Visual or editorial technique to reuse |
|---|---|---|
| 172236753 | A winter biography opens on an extraordinary record, then returns to ordinary life and cold weather. | Crosscut blue snowfields with an amber cabin. Change subject scale to shift from landscape to reaction. |
| 172255033 | A railway builds stations on hilltops. A rival laughs before the race demonstrates the design. | Establish the geography from above, move in for the boast, then return to the same wide view for the answer. The rival’s face sells the reversal. |
| 172307610 | A pilot story starts with a single visual rule. The ending changes what the viewer thinks they can see. | Repeat a silhouette against the sun across cockpit, exterior and point-of-view shots. Use the light source as a story object. |
| 172314791 | A familiar assumption about AI gives way to several game examples and a final reinterpretation. | Cut between a physical room and toy-scale explanatory worlds. A repeated blue glow identifies the agent across settings. |
| 172320693 | A chemist hides two medals in plain sight. The narrative moves from laboratory scale to an imagined microscopic crowd and back. | Follow one gold accent through multiple scales. The same object gives the viewer continuity during a fast transition. |
| 172332106 | A snowbound train, a skeptical boss and an oversized machine lead to a visual joke. | Contrast a huge landscape with a tiny shivering figure. Introduce a round shape early and revisit it from a different angle. |
| 172350469 | The 32-second production tutorial starts on finished footage and breaks the image down. | See the six passes below. The later performance figures and sales pitch are not production steps. |
| 172413474 | A gymnastics routine looks ordinary until a cutaway reveals the second story below the yard. | Return to exactly the same exterior composition after the cutaway. Shift to sunset for the resolution. |
| 172431500 | A rival mocks the sand carried on a locomotive. Autumn changes the outcome. | Set up two opposing personalities, use a domestic analogy, then return to the race. A short callback closes the story. |

## The tutorial mapped to this project

At approximately 0–5 seconds the presenter moves into a gray code-built scene. At 6–12 seconds the layers appear in sequence. At 13–18 seconds a director reviews a shot and marks a correction. The closing section promotes the creator's method. The tutorial does not disclose its complete implementation, narrator preset, source code or exact camera settings. The following is an independent reconstruction.

| Pass | Demo implementation | What to check |
|---|---|---|
| World | world.py builds a platform, coach bodies, rails, canopy, benches, trees and mountain silhouettes. | Floor planes, perspective and unobstructed space for gestures. |
| Paint | Painted carriage panels, brass trim, snowy roofs and warm glass. | Keep lime green exclusive to the ball. |
| Characters | cast.py draws black-contoured actors in screen space. | Rounded heads, simple eyes, recognizable cap, coat and scarves, animated hands, feet, ears and tails. |
| Light | Sun and sky illumination, emissive windows, local lamps, glow and soft contact shadows. | Keep the face bright against the eaves. Check the night shot separately. |
| Camera | Different Blender camera positions, animated crops, a moving window view and overhead inserts. | Follow the prop across the cut and avoid placing boots on the carriage. |
| Color | Cool snow contrasts with warm red, amber and orange. White subtitles use dark outlines and selective yellow emphasis. | Preview at phone size. Check the ball against every background. |

## Rhythm and performance

Most story clips run about one minute. The eight story tracks measure about 218–254 recognized words per minute. The tutorial uses a slower sales delivery. Quick setup, confident explanation, short question, pause, then a punch line translate better than a single fixed reading speed. Across these files measured integrated loudness varies by just 0.1 LU. This does not identify the voice or the mixing software.

Fetch uses a slower reading of about 175 words per minute so the clues remain intelligible. The Michael preset speeds up through the journey and slows on the teeth marks and final realization. The narrator tells the story off camera. The conductor reacts silently. The score uses synthesized plucks, bass and bells with a pause when neither dog moves. The star and bite marks get their own close-ups. The two dogs have different silhouettes, and both look up before the conductor realizes the joke.

The finished reference films have more continuous spatial movement and denser sets. This demo animates the cast over pre-rendered views, with a drawn moving carriage interior. It does not recover the original rig or clone the speaker. The project intentionally omits the reference watermark and promotional end cards.
