# Connect and use ElevenLabs

Give one next step at a time. Preserve the brief, role assignments and budget. Check for tools yourself. Do not ask a beginner to type commands, inspect configuration, or report a tool list. Never read or display credential files, tokens or sign-in links containing secrets. Do not say a new sign-in was tested if you reused an existing session.

## Connect with the official CLI

1. Follow the [first conversation](welcome.md) once. When the creator chooses ElevenLabs, keep their brief. Skip signup for an existing account. Never open affiliate links on their behalf.
2. Check for the official CLI on PATH or in this project's local tools. Run `elevenlabs --version` to confirm it. For new installations use [the installation guide](../ElevenLabs-CLI.md). Choose one supported method based on tools already available. Explain the command and its scope, then ask before installing. Handle commands for the creator when authorized. Never install an extra package manager without consent.
3. Check `elevenlabs auth status` privately. If needed, ask before running `elevenlabs auth login`. The creator signs in through their own browser. Check status again, keeping account details private. Never change existing credentials or log someone out. A CLI version alone does not establish a connection.
4. Confirm read access by looking up voices with `elevenlabs voices search` and a narrow name projection. For Drew's setup check Will and Laura. Confirm the role mapping and resolve exact IDs privately. Do not generate a sample to check access. If the CLI is unavailable, offer an existing authorized speech connection or [website import](sound.md#website-walkthrough-when-the-member-chooses-it). An agent management connection alone does not establish speech access.
5. For setup alone stop after reporting verified access and missing voices. Otherwise resume the original brief. Skip local speech tests when using ElevenLabs. Keep generation separate from setup.

## Before spending

Verify the exact voice names, model and current rate. Count text including punctuation and performance cues. Include every variation the tool generates. A connector may produce multiple takes. If the cost or permitted number of takes is unclear, use the website route instead. Show the actual lines beside the speakers and ask for approval of the total ceiling and take count for this request. No submission before approval. No repeat, upgrade or top-up without fresh approval.

Use the approved speech tool. For a signed-in official CLI prefer text-to-dialogue convert_with_timestamps when supported. Use actual voice IDs, save the decoded audio once and align cuts with the returned voice segments. When a tool returns only a Flow link, guide the member to download the audio into Voices. Once a real file exists, replace the temporary speech, preserve the other tracks, render and check the MP4. Report measured credit usage only if observable.

## Lessons from the two-speaker test

For an existing authorized official CLI, check the installed version's command help. The tested route used voices get --voice-id with a name projection and user subscription get with a character_count projection. Resolve voice IDs privately. Check available balance without printing account data. For the approved take, use text-to-dialogue convert_with_timestamps with ordered text and voice_id pairs and the selected model. Construct arguments as data, never interpolate user lines into a shell command. Save the one raw response in the film's Voices folder, apart from distributable files. Use the Blender helper read_dialogue to decode and align it. Do not demand the CLI for a website upload.

Before submission record the approved scope and mark the attempt in the film folder. If interrupted, inspect the existing take, provider history and usage first. Usage meters can lag. An unchanged first reading is not proof of zero cost. Recheck the read-only counter later. If still ambiguous report the estimate and uncertainty. Never repeat a billable call to resolve timing, a network timeout or an apparent zero charge. For accurate comparisons use the same lines, scene, effects and character assignments.
