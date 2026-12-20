# Reel 3D Studio

**[Download the skill ZIP](Reel-3D-Studio.zip?raw=true)** · **[Download the setup video (1:01)](tutorial/Reel-3D-Studio-Setup.mp4?raw=true)**

Follow along on your computer. I’ll show you where to open the skill, what to paste into Codex and where to find your finished MP4.

[Watch my Reel on Instagram](https://www.instagram.com/reel/DhEQYL5TSd1/) · [Download the original Reel (24 MB)](demo/Claude-Skills.mp4?raw=true)

**Want the voices from my Reel?** I use **ElevenLabs** for expressive dialogue. I picked **Will** for my character and **Laura** for Claude.

I’m an independent ElevenLabs affiliate and may earn a commission if you [sign up for ElevenLabs here](https://try.elevenlabs.io/wlybvu8eq2bx).

**Already have an account?** [Connect it with the ElevenLabs CLI](source/ElevenLabs-CLI.md). You can also let the starter prompt walk you through setup, use your computer’s voices or bring your own recording.

<a href="https://www.instagram.com/reel/DhEQYL5TSd1/"><img src="demo/studio.png" width="32%" alt="Drew asks Claude about the first video."> <img src="demo/voices.png" width="32%" alt="Claude remembers auditioning three different voices."> <img src="demo/skill.png" width="32%" alt="The animated screen shows the prompt for creating a reusable skill."></a>

The Reel uses custom characters, an animated Claude interface and ElevenLabs voices. This ZIP gives you the workflow and Blender tools to make your own original short. My character models, voice recordings and editable episode are separate.

## Make your first video

**On your phone?** Save this page and open it on your computer. If Instagram asks you to sign in, download the original Reel above to watch the same cut.

### 1. Open the skill

1. [Download the ZIP](Reel-3D-Studio.zip?raw=true). Double-click it on Mac or choose **Extract All** on Windows.
2. Install [Blender](https://www.blender.org/download/) if you need it. Open it once. Blender renders the video on your computer.
3. Open the folder containing **START-HERE.txt** and **SKILL.md** in one of these apps. Keep the scripts and references together.
   - **[Claude Code](https://code.claude.com/docs/en/desktop)** · Use the Code tab and choose a local session.
   - **[Codex](https://developers.openai.com/codex/app/)** · Open the folder as a local project and start a chat there.

Your assistant needs permission to run local tools. Your account’s usage limits apply.

### 2. Paste this starter prompt

Copy the whole prompt below or open **START-HERE.txt** in the folder you unzipped. Replace the first line with your idea.

To follow the tutorial, use this first line.

> Make a cold brew ad for my café. Spin the cup.

[Download the full café ad (30 seconds)](tutorial/Drift-Cold-Brew.mp4?raw=true). I used a custom Blender scene and instrumental music for this example. Your version will look different.

The prompt starts with ElevenLabs. For another option, replace the voice instructions with “Use computer voices” or “Use my recordings.”

```text
My idea is [describe what happens and how it ends].

Read SKILL.md and help me make a 30-second vertical 3D video (9:16).
Start with ElevenLabs for voices. Help me connect the CLI if needed.
Show me the script, voices, model, number of takes and estimated
credits. Wait for my approval before generating audio or retrying.
Create original characters, animate the scene, add captions and
sound effects, and save the finished MP4 in Films.
Show me where to find it.
```

### 3. Review your voices

- **ElevenLabs (default)** · Confirm you want to connect. Your assistant checks the CLI and helps you sign in privately. Review the cast, lines, number of takes and estimated credits before approving audio. Each retake needs your approval too.
- **Computer voices** · Say “Use computer voices.” You can start without an ElevenLabs account.
- **Your recordings** · Put your MP3 or WAV files in **Voices** and tell the assistant who’s speaking.

### 4. Watch your first cut

Review the requests to run Blender and save files. Open **Films** and play the MP4 in the newest take. Try one note at a time, like “Keep the voices. Hold the logo longer. Save a second cut.”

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
