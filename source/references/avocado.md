# Optional beach demo

Use the included scene only for this example or an explicit remix. For a different idea, keep the visual storytelling and make a new scene. The sample hides the toast behind a dune, cuts from the avocado's complaint to the seagull's reply, reveals the toast on the word “toast”, then lets the sunglasses slip before the gull takes a bite.

## Run it yourself

Locate Blender as described in setup.md. Create a new folder under Films for the output. Use absolute paths in place of the examples below. In a local shell, invoke the Blender executable directly with these arguments. Keep all commands internal.

    -b --factory-startup --python-exit-code 1 -P "/path/to/scripts/avocado.py" -- "/path/to/Films/Take 1/Avocado.mp4"

That command runs the entire movie with two installed English voices and effects. This short render itself is the first-run check. No project build, packages or network needed. If local voices fail, offer a voice memo or deliver a labeled captioned effects draft by appending --effects-only to a new render. This flag retains the captions for the dialogue. A request for silence or a new script requires adapting a copy of the scene.

## Replace the voices

Keep the roles in this order. The avocado says “I'm on vacation.” The seagull says “You're on toast.” For the expressive version Drew used Will, then Laura. Check both in the member's own account. The ZIP has no recordings, account keys or stored permission. Follow elevenlabs.md before any paid request. Avoid extra auditions unless requested.

- For two recorded lines, append --lines "/path/to/avocado.mp3" "/path/to/seagull.wav" to the command, in speaking order. Accept WAV or MP3. If names differ, resolve the files yourself. Use a new output name.
- For an existing timestamped two-speaker ElevenLabs JSON response with embedded MP3, append --dialogue "/path/to/take.json". The importer reads the two segments and locates the word “toast”. If only one combined audio file exists, split it at the pause after listening, then use --lines. Do not regenerate to obtain timestamps.
- Review the timing. For recordings without word timestamps the reveal is estimated. Override it with --reveal 0.53 when the keyword begins 0.53 seconds into the trimmed second line. Check the mouth of each character, room around the beak and the bite sound. The clip lasts six seconds with normal takes and extends for slower performances. If six seconds is strict, adjust the holds in a working copy and check again.

Keep the dialogue, surf and crunch in the same final MP4. Tell the member which voices actually rendered. Keep all personal audio outside the skill's scripts and references.
