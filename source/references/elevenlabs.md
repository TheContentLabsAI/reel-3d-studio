# Connect and use ElevenLabs

Give one next step at a time. Preserve the brief, role assignments and budget. Check for tools yourself. Do not ask a beginner to type commands, inspect configuration, or report a tool list. Never read or display credential files, tokens or sign-in links containing secrets. Do not say a new sign-in was tested if you reused an existing session.

## Find the shortest working path

1. Check the current assistant for an authorized ElevenCreative speech tool. An agent-management connector alone cannot supply narration. Check for an official ElevenLabs CLI on PATH, in this project’s node_modules/.bin, or at an explicitly supplied trusted location. Do not search unrelated folders. Respect requests for offline checks only. If no connection is visible say “I can’t see a voice connection in this session.” Do not conclude they have no account.
2. If no connection is visible, the first question is “Do you already have an ElevenLabs account, or would you like to create one?” If the answer is already known, skip it. For a new signup, show the disclosure and optional signup link in welcome.md before the click. Never auto-open it. Have them sign up in their own browser and reply “Ready.” Do not push an upgrade. If they have an account, skip signup. Offer the direct connection first, with a website download as the alternative.
3. Explain the connection in one sentence. “I can help connect ElevenCreative so this assistant can request speech using your account. You’ll review access in your browser. Connecting won’t generate audio. Should I set it up?” Get permission before registering anything. Use the host's supported connection flow. For Claude's connector directory use Settings → Connectors → ElevenCreative → Connect if present. For a local assistant without the directory see below. Never assume a connection carries across apps.
4. The member signs in privately, picks a workspace and reviews permissions. If the host needs manual authorization, explain that single action. Have them reply “Connected.” Verify voice access through a read-only lookup. Refresh the tool list or resume in the same project if required. If unavailable, offer the website path from sound.md. Do not ask them to troubleshoot the connector indefinitely.

## Local connection details for the assistant

Verify the current [ElevenCreative endpoint and permissions](https://elevenlabs.io/docs/eleven-creative/mcp). Use only https://api.elevenlabs.io/v1/mcp-creative for the default workspace, or the official region-specific address when applicable. Check the installed client’s help, policy and existing registrations first. Never replace a connection. Tell the member the scope before changes. Use the native authorization prompt where available. If a local CLI is needed, handle it for them after permission.
- Claude Code with HTTP support: `claude mcp add --scope local --transport http elevencreative https://api.elevenlabs.io/v1/mcp-creative`. Use the client’s authentication UI if sign-in is pending.
- Codex with HTTP support: `codex mcp add elevencreative --url https://api.elevenlabs.io/v1/mcp-creative`. This may register for the user across projects. If required use codex mcp login elevencreative. Keep authorization in the host or browser.
- Existing signed-in official CLI: use its read-only voices search and user subscription get commands with narrow field projections. Only report availability, plan type and relevant limits. Do not run an onboarding test, change keys or log out.

## Before spending

Verify the exact voice names, model and current rate. Count text including punctuation and performance cues. Include every variation the tool generates. A connector may produce multiple takes. If the cost or permitted number of takes is unclear, use the website route instead. Show the actual lines beside the speakers and ask for approval of the total ceiling and take count for this request. No submission before approval. No repeat, upgrade or top-up without fresh approval.

Use the approved speech tool. For a signed-in official CLI prefer text-to-dialogue convert_with_timestamps when supported. Use actual voice IDs, save the decoded audio once and align cuts with the returned voice segments. When a tool returns only a Flow link, guide the member to download the audio into Voices. Once a real file exists, replace the temporary speech, preserve the other tracks, render and check the MP4. Report measured credit usage only if observable.

## Lessons from the two-speaker test

For an existing authorized official CLI, check the installed version's command help. The tested route used voices get --voice-id with a name projection and user subscription get with a character_count projection. Resolve voice IDs privately. Check available balance without printing account data. For the approved take, use text-to-dialogue convert_with_timestamps with ordered text and voice_id pairs and the selected model. Construct arguments as data, never interpolate user lines into a shell command. Save the one raw response in the film's Voices folder, apart from distributable files. Use the Blender helper read_dialogue to decode and align it. Do not demand the CLI for a website upload.

Before submission record the approved scope and mark the attempt in the film folder. If interrupted, inspect the existing take, provider history and usage first. Usage meters can lag. An unchanged first reading is not proof of zero cost. Recheck the read-only counter later. If still ambiguous report the estimate and uncertainty. Never repeat a billable call to resolve timing, a network timeout or an apparent zero charge. For accurate comparisons use the same lines, scene, effects and character assignments.
