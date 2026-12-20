# Connect ElevenLabs for voices

The ElevenLabs CLI lets Claude Code or Codex request voices from your ElevenLabs account. You sign in through your browser. You decide when to generate audio.

**New to ElevenLabs?** I’m an independent ElevenLabs affiliate and may earn a commission if you [sign up here](https://try.elevenlabs.io/wlybvu8eq2bx). Already have an account? Use it.

## Let your assistant do the setup

Open the extracted Reel 3D Studio folder in a local Claude Code or Codex session. Paste this if you want to connect before starting a video.

```text
Read ElevenLabs-CLI.md and SKILL.md. Check for the official ElevenLabs
CLI. If it’s missing, show me the install command for my computer
and ask before running it. Help me sign in through my browser.
Check whether Will and Laura are available, then stop.
Don’t generate audio or spend credits during setup.
```

Review the install request, then sign in privately when the browser opens. Return to the same chat and say **Connected**. When your assistant confirms which voices it can see, go back to the starter prompt in **START-HERE.txt**.

## Set it up yourself

Open Terminal on Mac or Linux, or PowerShell on Windows. Start with this check.

```sh
elevenlabs --version
```

If you see a version number, skip to **Sign in**. Otherwise choose **one** installation method from the [official CLI instructions](https://elevenlabs.io/docs/eleven-agents/operate/cli) and [platform guide](https://github.com/elevenlabs/skills/blob/main/text-to-speech/references/installation.md).

### Mac or Linux with Homebrew

```sh
brew install elevenlabs/tap/elevenlabs
```

### Windows with Scoop

If you already have the ElevenLabs bucket, skip the first line.

```powershell
scoop bucket add elevenlabs https://github.com/elevenlabs/scoop-bucket
scoop install elevenlabs
```

### Any system with Node.js and npm

```sh
npm install -g @elevenlabs/cli
```

If you have none of these tools, use the guided setup above or import recordings below. After installation, restart the terminal and your desktop assistant so both can find the command.

### Sign in

Run this first. If you’re already signed into the account you want, skip the login command.

```sh
elevenlabs auth status
```

To connect, run this command and approve access in your browser.

```sh
elevenlabs auth login
```

Return to the terminal and run `elevenlabs auth status` again. Keep the output private. Never paste a password, API key or sign-in URL into chat.

### Check the voices

These commands look up names without generating speech.

```sh
elevenlabs voices search --search Will --query "voices[].name"
elevenlabs voices search --search Laura --query "voices[].name"
```

Look for the exact names **Will** and **Laura**. If a name is missing, choose another voice you like. If a command fails, check that the terminal and assistant are using the same local project and account.

## Make your first take

Tell your assistant which voice goes with each character. Before recording, review the lines, voice choices, number of takes and estimated credits. Approve only what you want to generate. Sound effects are a separate choice.

## Prefer to import recordings?

Ask your assistant for the lines in order and a **Voices** folder. Generate the lines yourself on the ElevenLabs website or record them yourself. Put the MP3 or WAV files in that folder and tell your assistant which character each file belongs to. Ask it to time the animation to the recordings and save a new MP4.
