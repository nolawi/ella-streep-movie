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
| Who talks | Ella and Streep (plus the barn cat for one joke) | _waiting_ |
| Length | 60 seconds, made from about 6 shots of 8 to 12 seconds each | ✅ |
| Shape | Tall phone video (9:16) for texting | _confirm_ |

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
| 2 | **Character designs** | Write the prompts for the Ella cartoon, Streep, and the cat. One "character sheet" each, showing every angle | Pick the version you like | About $1–3 in image credits |
| 3 | **Places** | Write prompts for 2–3 backgrounds: the stall, the arena at dusk, and the show ring | Pick the ones you like | About $1–2 |
| 4 | **Shot list** | Map all 6 shots: what we see, who talks, and how long each runs | Say OK | Free |
| 5 | **Voices** | Set up the two voices (see section 5) | Choose the voices | $0–5 |
| 6 | **Make the shots** | Write each video prompt and run it on fal.ai, one shot at a time | Watch each shot and say keep or redo | About $20–35 total |
| 7 | **Music and sound** | Make a soft music track | Nothing | Free (or Suno, about $10) |
| 8 | **Put it together** | Cut the shots, voices and music into one 60-second movie | Watch it | Free |
| 9 | **Share** | Upload to Google Drive and send you a link to text | Text it to the family | Free |

**Total expected cost: about $15–40**, mostly for the video step.

## 4. Tools (kept simple)

Based on the **AI Film Pipeline** guide (https://github.com/Gregory-Esman/ai-film-pipeline), changed to suit a cartoon:

- **Video: Seedance 2.0**, the model the guide recommends. It's the only step that needs a paid tool. There are two ways to pay for it:
  - **Recommended: fal.ai pay-as-you-go.** There's no subscription. It costs about $0.25–0.30 per second at 720p, so roughly $20–35 for 60 seconds plus retakes. You add credit once, and Claude can run the generations, so you don't have to click. _Needs: fal.ai added to this project's allowed network sites (currently blocked)._
  - **Alternative: ArtCraft Basic ($10/month)**, which covers about 63 seconds a month. You paste the prompts into it yourself. You can cancel after the project.
  - Higgsfield ($34–49/month) is the pricier pro version, and we don't need it.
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

## 7. What's still needed before step 1

- [ ] Your answers to the 4 questions in section 1
- [ ] Your OK on this plan

Before step 6 (making the shots):
- [ ] Video tool: either **fal.ai** (pay-as-you-go: add credit, make an API key, and allow `fal.ai` and `queue.fal.run` in Project settings → Cloud environment → Network access) **or** an **ArtCraft** account ($10/month)
- [ ] A choice of voice option (A, B or C)
- [ ] _Optional:_ a Suno account, only if you want a fancier song

Keys and passwords are **never** stored in this repo. A fal.ai key goes in the project's cloud environment as a secret.

## 8. What's in this repo

```
PLAN.md              ← this file: decisions and steps
CLAUDE.md            ← working rules for Claude (short)
script/              ← step 1: the script with dialogue
design/              ← steps 2–3: character and place prompts, plus chosen images
production/          ← steps 4–6: shot list, prompts, generation log
pipeline/            ← the AI Film Pipeline guide (reference copy, linked)
```
