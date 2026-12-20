# Reel 3D Studio

**[Download the skill ZIP](Reel-3D-Studio.zip?raw=true)** · [Watch my Reel on Instagram](https://www.instagram.com/reel/DhEQYL5TSd1/) · [Download the MP4 (24 MB)](demo/Claude-Skills.mp4?raw=true)

I made a Claude skill to make videos about making Claude skills. Somehow my hair became the longest part of the conversation.

<a href="https://www.instagram.com/reel/DhEQYL5TSd1/"><img src="demo/studio.png" width="32%" alt="Drew asks Claude about the first video."> <img src="demo/voices.png" width="32%" alt="Claude remembers auditioning three different voices."> <img src="demo/skill.png" width="32%" alt="The animated screen shows the prompt for creating a reusable skill."></a>

The Reel uses custom characters, an animated Claude interface and [ElevenLabs voices](#want-the-voices-from-the-reel). This ZIP gives you the workflow and Blender tools to make your own original short. My character models, voice recordings and editable episode are separate.

## Make your first video

**On your phone?** Save this page and open it on your computer. If Instagram asks you to sign in, use the MP4 download above to watch the same cut.

### 1. Open the skill

1. [Download the ZIP](Reel-3D-Studio.zip?raw=true). Double-click it on Mac or choose **Extract All** on Windows.
2. Install [Blender](https://www.blender.org/download/) if you need it. Open it once. Blender renders the video on your computer.
3. Open the folder containing **START-HERE.txt** and **SKILL.md** in one of these apps. Keep the scripts and references together.
   - **[Claude Code](https://code.claude.com/docs/en/desktop)** · Use the Code tab and choose a local session.
   - **[Codex](https://developers.openai.com/codex/app/)** · Open the folder as a local project and start a chat there.

Your assistant needs permission to run local tools. Your account’s usage limits apply.

### 2. Give it your idea

Replace the first line with one moment you want to animate. You can also paste a script.

```text
My idea is [describe what happens and how it ends].

Read SKILL.md in this folder. Check my setup and walk me through
anything missing. Make an 8-second vertical 3D short with original
characters, captions, computer voices and sound effects.
Use no paid services. Give me the finished MP4 and show me where it is.
```

### 3. Watch the first cut

Review requests to run Blender and save files. If you installed Blender during setup, return to the same chat and say **Ready**. Open **Films** and play the MP4 in the newest take.

Give one note at a time. Try “Hold on the reaction for half a second longer. Keep the voices and save a second cut.”

## Want the voices from the Reel?

I used **Will** for my character and **Laura** for Claude. The first prompt uses voices already installed on your computer. To try my voice setup, paste this in the same chat.

```text
Help me use ElevenLabs. Check if Will and Laura are available.
Show me which character gets each voice, the exact lines, number of
takes and estimated credits. Wait for my approval before generating.
Keep the effects, retime the animation to the new audio and save a
separate MP4. If you can’t connect, walk me through importing MP3s.
```

Already have an account? Use it. You can also put your own WAV or MP3 files in a **Voices** folder and tell the assistant who’s speaking. Keep passwords and API keys out of chat.

I’m an independent ElevenLabs affiliate and may earn a commission if you [sign up through my link](https://try.elevenlabs.io/wlybvu8eq2bx). [Voice setup guide](source/references/elevenlabs.md)

## The prompt from my Instagram caption

When a chat gets you a result you like, use this to turn the process into a reusable skill.

```text
Turn everything we’ve learned in this conversation into a reusable skill.
Include my preferences, workflow, examples, mistakes we corrected and how
to consistently recreate the final result. Ask me any questions you need
before building it.
```

## Get unstuck

| What happened | What to do |
| --- | --- |
| I got a script instead of a video. | Ask “Can you see SKILL.md and scripts/check.py? Check Blender locally, then render my idea.” |
| Blender is missing. | Install it, open it once, restart your desktop app and reopen the project. |
| I can’t hear the voices. | Ask which voices passed the sound check. You can supply a recording or ask for captions and effects only. |
| I can’t find the movie. | Ask “Show me the full path to the finished MP4 and verify it plays.” |

[Inspect the skill](source/SKILL.md) · TheAutomationLabs · [Drew Rodriguez](https://www.instagram.com/imdrewrodriguez/)
