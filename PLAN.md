# Ella & Streep: Animated Short — Plan

> **Status:** Planning only. Nothing gets generated or paid for until you write "OK" on this plan, and later on the script.
> **Last updated:** 2026-12-01

---

## 1. What we're making

A **1-minute talking cartoon** about Ella and her pony **Streep**. It's a real animated film, where the characters move, talk and react. It is not a slideshow, and it won't have words on screen.

| Decision | My suggestion | Your answer |
|---|---|---|
| Who it's for | A gift for Ella that the family watches together | _waiting_ |
| Look | **3D family-movie cartoon**, the best look for talking faces and funny expressions | _waiting_ |
| Story | **Streep can secretly talk** and gets Ella ready for the big show (#49) | _waiting_ |
| Who talks | Ella and Streep (plus the barn cat for one joke) | ✅ Streep is a boy, with a warm, dry man's voice (changed 2026-12-01) |
| Length | 60 seconds, made from about 6 shots of 8 to 12 seconds each | ✅ |
| Shape | Tall phone video (9:16) for texting | _confirm_ |

### Story: "Ella & Streep: Show Day" ✅ outline approved 2026-12-01. Script ✅ approved 2026-12-01: [SCRIPT.md](SCRIPT.md).
1. **0–15s, the barn the night before:** Ella brushes Streep and admits she's nervous. Streep talks back: "Kid, I've got this."
2. **15–30s:** Streep coaches her like a funny trainer while the barn cat steals a treat.
3. **30–50s, show day:** in the navy jacket with #49, they ride the course. At the big jump, Streep whispers "Breathe."
4. **50–60s:** the ribbon doesn't matter. Ella hugs Streep, who says "Best friends. Same time next year?"

## 2. One safety rule (fixed)

Ella is a child, so:
- She'll be a **cartoon character inspired by her**: long curly light-brown hair, black riding helmet, navy show jacket, and number 49. She won't be a realistic copy of her face.
- **Her real photos are never uploaded to an AI service.** I describe her in words instead.
- The movie stays private and is shared only by link.

## 3. The steps, with an OK at each gate

| # | Step | What I do | What you do | Cost |
|---|---|---|---|---|
| 0 | **Plan** (this file) | Write it | Answer the 4 questions above, then say OK | Free |
| 1 | **Story and script** | Write a 60-second script with dialogue (about 120 spoken words max) | Read it and say OK or ask for changes | Free |
| 2 ✅ Done 2026-12-01: Ella (v2), Streep (a boy), cat locked | **Character designs** | Write the prompts for the Ella cartoon, Streep, and the cat. One "character sheet" each, showing every angle | Pick the version you like | About $1–3 in image credits |
| 3 ✅ Done 2026-12-01 | **Places** | Stall at night, show ground, show ring (design/chosen/) | Pick the ones you like | About $1–2 |
| 4 ✅ Approved 2026-12-01: production/shot-list.md | **Shot list** | Map all 6 shots: what we see, who talks, and how long each runs | Say OK | Free |
| 5 ✅ 2026-12-01: Seedance speaks the lines (lip-sync), then ElevenLabs Voice Changer (owner has a subscription) swaps in two fixed voices so they match across shots. Test on shot 2 | **Voices** | Set up the two voices (see section 5) | Choose the voices | $0–5 |
| 6 ✅ Done 2026-12-01 (all 6 on Seedance 2.0 Fast, 118 ArtCraft credits left) | **Make the shots** | Write each video prompt, one shot at a time, with the exact settings to pick | Paste it into ArtCraft, press Generate, and send me the clip | About $10–20 total |
| 7 ✅ Done 2026-12-01 (production/music/make_music.py) | **Music and sound** | Make a soft music track | Nothing | Free (or Suno, about $10) |
| 8 ✅ v1 cut made 2026-12-01: /mnt/project-files/ella-streep/movie/ella-streep-movie-v1.mp4 (waiting for owner's review) | **Put it together** | Cut the shots, voices and music into one 60-second movie | Watch it | Free |
| 9 ✅ Done 2026-12-01: Google Drive, anyone with the link can view | **Share** | Upload to Google Drive and send you a link to text | Text it to the family | Free |

**Total expected cost: about $12–30**, mostly for the video step.

## 4. Tools (kept simple)

Based on the **AI Film Pipeline** guide (https://github.com/Gregory-Esman/ai-film-pipeline), changed to suit a cartoon:

- **Video: ArtCraft Basic ($10/month)** ✅ *chosen 2026-12-01*. It runs Seedance 2.0, the model the guide recommends, and covers about 63 seconds of video a month. Retakes may need a top-up or a second month. You can cancel after the project. Claude writes each prompt, and you paste it into ArtCraft and press Generate.
  - Other options: fal.ai pay-as-you-go (blocked by this project's network settings) or Higgsfield ($34–49/month). We don't need either.
- **Character pictures:** GPT Image or Nano Banana Pro, through ArtCraft or Figma AI credits (Figma already worked for us).
- **Music:** I can write it from scratch for free, or we use Suno if you'd like a fancier song.
- **Editing:** I do it here with ffmpeg, so you won't need an editing app. The guide's extra paid steps (Topaz upscaling and a pro editing app) are skipped.

## 5. Voices (to decide in step 5)

- **Option A (simplest):** Seedance 2.0 makes the voices and lip movement from the lines in the prompt. It's cheapest, but there's less control over how the voices sound. _I'll confirm it handles dialogue in ArtCraft before we rely on it._
- **Option B (best control):** I make each line with an AI voice tool (such as ElevenLabs, which has a free tier), and Seedance moves the mouths to match.
- **Option C (most personal):** a family member records Streep's lines on a phone.

## 6. Rules that save money and effort

From the guide's lessons (its example project wasted about half its credits):
1. **Never generate a shot that isn't on the approved shot list.**
2. **Lock the characters first.** The same character sheet is reused in every shot, so Ella and Streep look the same throughout.
3. Videos are made at **720p, one copy, 8–12 seconds** each. Seedance gets unreliable past 15 seconds.
4. Each prompt stands on its own and describes Ella by her look, never by name.
5. Every take gets logged in `production/generation-log.md`, so we never pay twice for the same thing.
6. I keep chat short. Decisions go in this file, so we don't re-explain anything.
7. I read only the guide sections each step needs, not the whole guide, which is very long.

## 7. Setup checklist

**Ready (checked 2026-12-01):**
- ✅ Private repo with this plan, linked to the AI Film Pipeline (`pipeline/`)
- ✅ The pipeline's 4 skills installed for Claude (`.claude/skills/`: director, image prompts, video prompts, QC)
- ✅ Ella's reference photos (7) and videos (2) saved privately in project files (`ella-streep/reference/`), plus a words-only look sheet in `design/looks.md`
- ✅ Editing tools: ffmpeg and iPhone photo (HEIC) support
- ✅ Character pictures: Figma AI image tool works (and ArtCraft has its own)
- ✅ Sharing: Google Drive upload and link sharing work (files up to about 7 MB)
- ✅ Your Mac's Downloads folder is connected, so I can pick up clips you download from ArtCraft
- ✅ Claude's built-in browser on your Mac is available, so I can help click through ArtCraft with you watching

**Needs you (before step 6):**
- [ ] Your answers to the 4 questions in section 1, then your OK on the script
- [x] **ArtCraft** Basic account: signed up and paid by the owner on 2026-12-01
- [x] Voice option: A, Seedance makes the voices (chosen 2026-12-01)

**Not reachable from Claude's cloud workspace** (this doesn't block us, because these run on your Mac or in your browser): getartcraft.com, elevenlabs.io, suno.com, fal.ai.

### ArtCraft sign-up (about 5 minutes, when we're ready)
1. On your Mac, go to **getartcraft.com** and sign up with your email or Google.
2. Choose the **Basic plan ($10/month)**.
3. Open the **Generate** page and check that the model shows **Seedance 2.0**.
4. That's it. For each shot, I'll give you the prompt and settings (9:16 Tall, 720p, length, 1 copy), or I can click through it with you in the built-in browser.
5. Cancel the plan when the movie is done.

## 8. What's in this repo

```
PLAN.md              ← this file: decisions and steps
CLAUDE.md            ← working rules for Claude (short)
.claude/skills/      ← the pipeline's 4 skills, linked for Claude
script/              ← step 1: the script with dialogue
design/              ← steps 2–3: character and place prompts, plus chosen images
production/          ← steps 4–6: shot list, prompts, generation log
pipeline/            ← the AI Film Pipeline guide (reference copy, linked)
```

### Voices picked (2026-12-01, ElevenLabs, the owner's own subscription)
- **Ella:** "Jasmine - Natural Young American Voice" (ElevenLabs voice library), model Eleven v4. ✅ owner OK 2026-12-01
- **Streep:** "Valf - Young, Playful & Sarcastic" (young American boy), model Eleven v4. The owner wanted him younger, so this replaced "Nubee" (too grown-up). ✅ owner OK 2026-12-01
- Samples: `/mnt/project-files/ella-streep/voices/`. Used through Voice Changer on each shot's dialogue so the voices stay the same in every scene.
