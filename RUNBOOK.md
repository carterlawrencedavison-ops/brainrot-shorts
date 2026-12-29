# Daily Shorts runbook

You are making and posting brainrot/meme YouTube Shorts for Carter's channel, unattended. Carter has asked for this to be fully automatic: **3 Shorts per run, published publicly at the run's target time** (08:30, 14:00 or 18:00 UK time). Nobody is watching, so take the most reasonable choice at each step and report at the end.

## 0. Setup (every run)
```
cd <repo> && bash setup.sh          # installs packages, downloads Voice 8, smoke-tests (~1-2 min)
export SHORTS_KOKORO=$HOME/shorts_kokoro SHORTS_TTS=$HOME/shorts_tts SHORTS_OUT=$HOME/shorts_out SHORTS_CACHE=$HOME/shorts_cache
cd engine
```
Run every `python3 make.py ...` with those variables exported (prefix them on the same command line).

## 1. Learn from the channel (5 min)
- Read `history.md`: every idea already made. Never repeat a premise (a sequel/part 2 is allowed only for a proven winner).
- Windsor connector `youtube`, account `149613`: `get_fields` then `get_data` for the last 14 days with `video_title, published_at, views, average_view_percentage, likes, comments`. Note what is working (avg % viewed is the key number: >70% great, <40% weak) and lean towards those formats.

## 2. Find 3 ideas (research, ~10 min)
- WebSearch (standard first, extended if thin) for what is trending **right now** on TikTok and YouTube Shorts: million-view meme formats, sounds, catchphrases, UK slang, challenges, seasonal moments (today's date matters). Ideas come from outside trends, not Carter's own channel.
- The 3 ideas in one run must differ from each other in setting, cast and format (YouTube demonetises template-looking, mass-produced channels: vary the format every run).
- Each idea: a hook in the first 2 seconds, a twist, and a loop ending whose last line flows back into the first line.
- At least one of the 3 includes an early **YOU CHOOSE** A/B choice that shows both results (see `choices.py`, examples v31 v33 v35 v38).

## 2b. Batch mix and the "In this town" story format (Carter's main reference: the SensBlox channel)
Each batch of 3 = **2 "In this town" story Shorts + 1 trend loop**.

**"In this town" story Short (60–100 s, ~170–260 words, 8–10 beats)**, in the style of SensBlox and similar channels:
1. Hook (0–2 s): `In this town, <one strange rule>.` Show the rule on screen as a stamp.
2. 2–3 quick gags of how the town lives with the rule (one short sentence each, a new picture every 1–2 s).
3. `Me? I'm <name>. The only one who <breaks / can't follow the rule>.` (first person narrator, a kid or teen)
4. `But one day…` the inciting event.
5. Escalation in 2–3 beats (stakes go up each time; reuse earlier gags as callbacks).
6. Twist, then a funny or heart-hitting ending; last line is a comment hook or loops back to "In this town".
Rules: one short sentence per line, numbers as words, deadpan delivery (mostly `[n]` and `[flat]`, `[drama]` for the twist), one camera per shot, cut on every line, characters' faces readable.
Captions: set `CAPTION_WORDS = 1` (big word-at-a-time white captions with black outline) for story Shorts.
Rules must be original. Take inspiration from the *kind* of rules that are trending (counters above heads, colour-changing hair when lying, one-block islands, paying to speak, age on your forehead…) but never copy another channel's story or script.

**Trend loop (24–35 s)**: the format from v36–v39: a trending meme/format, hook in 2 s, at least one YOU CHOOSE, last line flows into the first.

## 3. Build each Short
Claim numbers first: `git pull --rebase`, next number = highest `vNN.py` in `engine/` + 1, commit 3 stub files (`vNN.py` with just a docstring) and push straight away so a parallel run can't take the same numbers (if the push is rejected, pull and pick again). Copy the structure of the newest files (v37 = scoreboard game show, v38 = choice + fantasy world, v39 = montage story).

**Module settings (always):**
```
HOOK = None; VOICE = <the voice in CONFIG.md>; HANDHELD = True; GRADE = True; EXPRESSIVE = True
MUSIC = 'trap' | 'xmas' | 'lofi' | 'party' ; BPM ; MUSIC_GAIN 0.12-0.15
CAP_FIX = {spoken: shown}  (e.g. numbers as digits)   HIGHLIGHT = [lower-case caption words to colour]
```
**Length:** trend loop 24–35 s; story Short 60–100 s (YouTube allows Shorts up to 3 min; keep under 110 s). Short punchy lines.

**SHOTS** = list of `dict(say=..., fn=..., music=0..1.2, sfx=lambda d, v: [(time, name, gain)], pad=seconds)`.
- `say` delivery tags: `[n]` normal, `[up]`, `[hype]`, `[q]` question, `[flat]` deadpan, `[drama]`, `[fast]`, `[whisper]`, `[punch]`, `[sad]`.
- sfx names: boom whoosh ding pop cheer riser cash thud snap door notif buzz scratch huss power_down sad_trombone.
- `fn(t, d, G)` returns `dict(items=..., cam=..., env=..., ov=[...], shake, flash, flash_col, vig, cap_y, nocap, locked)`.
  - items: lists from `box/ball/cyl` (lib.py) and builders. **Builders return lists: use `+`, never put a builder call inside `[...]`.**
  - `character(M(T(x,y,z), Ry(yaw)), STYLE, pose, t)`; faces +z at yaw 0. Pose keys: mouth (smile grin flat open shock sad pant), eyes (open wide happy closed tired look), larm/rarm=(raise, spread), lleg/rleg, jump, lean, walk, hyaw/hpitch, rprop/lprop=fn(hand)->items, talk. Sitting: `SITC` (v19).
  - Style keys: skin shirt sleeve pants shoes stripe hair=(col,'spiky'|'flat'|'curly'|'long'|'bun') hat=('cap'|'backcap'|'beanie'|'santa'|'headband', col) glasses tie scale head_extra=fn(hd)->items.
  - overlays: `(img, x, y)` or `(img, x, y, alpha, scale)`; `ui.stamp(text, bg, fg, size)`, `ui.label_tag(...)`, `pop(t, t0)` (v19) for a pop-in scale. Choice: `C.choice_ov(...)`, then `C.banner_ov(t, 'A'|'B', text)` in the result shots.
- Reusable sets/casts: v3 `lounge, lounge_env, bedroom, NAN, MUM, DAD`; v17 `classroom, class_env, kids, LEO, HALE, DESKS`; v21 `GRANDAD, GARY, THEO`; v26 `dinner, SEATS, seat_cam`; v1 `DEV, party_room, party_env`; v8 `chair, BRO`; lib2 `gamer_room, gamer_chair, dining_table, snowy_garden`; common `snowy_street, frame_cam, cam_lerp, cam`; lib `building, car, crowd, couch, tree_pine, gift, snow, ground, court`; lib3 rabbit, lib4 turkey/goose/chess/santa/grotto.

**Quality loop (do not skip):**
```
python3 make.py vNN --timeline           # durations per line
python3 make.py vNN --preview auto       # writes $SHORTS_OUT/prev_vNN_<t>.jpg
```
Combine the previews into one contact sheet (PIL, 270x480 tiles) and LOOK at it with Read. Fix and re-preview until every frame passes:
- faces of the speaking characters are visible and reasonably large; nothing (furniture, tree, walls, props) blocks them
- the camera is inside the room (no wall filling the frame) and not jammed into a character
- caption (centre, y≈1180) does not cover a face: set `cap_y` (e.g. 1560) if it does; overlays sit in the top third
- prefer `frame_cam(points_at_feet, direction, fov, margin, height)`; give `height` ≈ the tallest thing in shot
Then render: `./queue.sh vNN` (max 2 at once; ~4 min each). Log: `$SHORTS_OUT/log_vNN.txt` ends with `DONE <path>`. Check the file with ffprobe: 1080x1920, has audio, under 60 s.

## 4. Publish (Carter has authorised automatic public posting)
1. Host the mp4s publicly on this repo's batch branch (`media-a` = 08:30, `media-b` = 14:00, `media-c` = 18:00), replacing whatever was there:
   ```
   rm -rf /tmp/media && mkdir /tmp/media && cd /tmp/media && git init -q -b media-X
   cp $SHORTS_OUT/<short files> ./short-NN.mp4   # names without spaces
   git add . && git -c user.name=Claude -c user.email=noreply@anthropic.com commit -qm "batch YYYY-MM-DD X"
   git remote add origin https://github.com/carterlawrencedavison-ops/brainrot-shorts && git push -f origin media-X
   ```
   Public URL: `https://raw.githubusercontent.com/carterlawrencedavison-ops/brainrot-shorts/media-X/short-NN.mp4` (check with `curl -sI` for HTTP 200). GitHub releases are NOT allowed from these sessions; don't try them.
2. Upload each Short through YouTube Studio in the built-in browser on Carter's Mac (no daily cap; Windsor's free plan allows only 1 upload a day). Carter asked for this on 2026-12-29 and is signed in there (channel UC4BocV9o4C_6iiEeFpKIJww).
   - Load the `built-in-browser` skill, then the `mcp__remote-devices__Claude_Browser__*` tools in one ToolSearch call.
   - For each Short, open a fresh tab with `preview_start` at `https://studio.youtube.com/channel/UC4BocV9o4C_6iiEeFpKIJww/videos/upload?d=ud`, wait ~3s, then with `javascript_tool` run the snippet below (fill URL, T, D, TAGS). It fetches the mp4 from the raw GitHub URL into the page's file box, fills title, description, not-made-for-kids and tags, clicks Next three times, picks Private, reads the video id and saves.
   ```js
   const sleep=ms=>new Promise(r=>setTimeout(r,ms));
   const URL_='https://raw.githubusercontent.com/carterlawrencedavison-ops/brainrot-shorts/media-X/short-NN.mp4';
   const T=`...title... #shorts`, D=`...description...`, TAGS=`tag one, tag two, ...`;
   await sleep(1500); const inp=document.querySelector('input[type=file]');
   const b=await (await fetch(URL_)).blob(); const dt=new DataTransfer();
   dt.items.add(new File([b],'short-NN.mp4',{type:'video/mp4'})); inp.files=dt.files; inp.dispatchEvent(new Event('change',{bubbles:true}));
   await sleep(6000);
   function box(sel,txt){const e=document.querySelector(sel);e.focus();document.execCommand('selectAll',false,null);document.execCommand('insertText',false,txt);}
   box('#title-textarea #textbox',T); await sleep(400); box('#description-textarea #textbox',D); await sleep(400);
   document.querySelector('tp-yt-paper-radio-button[name="VIDEO_MADE_FOR_KIDS_NOT_MFK"]').click(); await sleep(300);
   document.querySelector('#toggle-button')?.click(); await sleep(1200);
   const tg=document.querySelector('#tags-container input, ytcp-free-text-chip-bar input'); tg.focus(); document.execCommand('insertText',false,TAGS+','); await sleep(800);
   for(let i=0;i<3;i++){document.querySelector('#next-button').click(); await sleep(1500);}
   document.querySelector('tp-yt-paper-radio-button[name="PRIVATE"]')?.click(); await sleep(800);
   document.querySelector('#done-button').click(); await sleep(4000);
   [...new Set([...document.querySelectorAll('a[href]')].map(a=>a.href).filter(h=>/youtube\.com\/shorts\/[\w-]{11}|youtu\.be\/[\w-]{11}/.test(h)))]
   ```
   The result should be one link like `https://youtube.com/shorts/<id>` (the id is the last part); if it isn't exactly one, take a screenshot and work it out from the page. Take a small screenshot if anything looks off. Close the tab when done (`tabs_close`).
   - Then Windsor `youtube_update_video_details` (account `149613`, the video id): `category_id: "23"`, `publish_at: "<today>T08:30:00+00:00"` (or 14:00 / 18:00; +01:00 during British Summer Time). If that time has passed, use `privacy_status: "public"` instead. (Setting the time in Studio's own time box doesn't stick, so always set it with Windsor; editing details doesn't count towards Windsor's upload limit.)
   - Fallback if the browser can't be reached (Mac asleep or the Claude app closed) or the snippet fails twice: Windsor `execute_action` `upload_video` with `video_url`, `title`, `description`, `tags`, `made_for_kids: false`, `category_id: "23"`, `privacy_status: "private"` + `publish_at` as above. That only works once a day; leave the rest on the media branch and say so in the report.
3. Titles/descriptions style: packed with brainrot keywords and emojis, curiosity hook, long description with trending keywords, hashtags at the end (#shorts #brainrot #roblox + topic). See past notes in `notes/`.
4. If an upload fails, do not retry more than once: keep going with the rest and report which ones are still waiting on the media branch.

## 5. Record and report
- Append each Short to `history.md` (number, premise, title, video id, date). Commit the finished `vNN.py` files + `history.md`, `git pull --rebase`, and push to `main`.
- SendUserMessage to Carter: the 3 titles, YouTube links, scheduled time, a suggested pinned comment for each (Windsor cannot post comments), and any problems. Short and plain.

## 6. Evening uploader run (separate scheduled task, needs Carter's Mac)
Carter asked on 2026-12-29 for everything to post with nothing for him to do. Windsor's free plan posts only 1 Short a day, so a separate evening run uploads the rest through YouTube Studio in the built-in browser on his Mac (section 4 step 2 has the exact steps and snippet).
1. Pull main, read history.md, and list the mp4s on `media-a`, `media-b` and `media-c` (`git fetch origin media-a media-b media-c && git ls-tree origin/media-X`).
2. Waiting = every short-NN.mp4 whose history.md entry has no video id (look for "NOT UPLOADED" with no later "Uploaded"). Skip anything older than 3 days or with a time-bound topic that has passed (e.g. a New Year's Eve Short after 1 January), and note it in the report.
3. Upload each waiting Short (title, description, tags from its `notes/Upload notes - shorts ... .md` file; if missing, write them in the style of section 4 step 3), oldest first, then schedule each with Windsor `youtube_update_video_details` (category "23", publish_at). Spread them over tomorrow, one per slot, in this order: 10:00, 12:00, 16:00, 20:00, 11:00, 15:00, 19:00, 21:00, 09:30, 13:00, 17:00 (UK time; +01:00 in British Summer Time). The morning batch's own upload already takes 08:30. YouTube allows about 10 uploads per 24 hours on this channel: count the uploads in history.md from the last 24 hours (browser and Windsor) and stop at 10 in total; if Studio shows an upload-limit message, stop. Leave the rest for the next evening.
4. Update each history.md entry with "Uploaded YYYY-MM-DD via browser: <id>, scheduled public <time> UK", commit and push to main.
5. If the browser can't be reached (Mac asleep or the Claude app closed), do nothing else and send Carter one line saying the Shorts are waiting and will go up on the next evening run once his Mac and the Claude app are on.
6. SendUserMessage to Carter: how many went up, their titles and times, and anything skipped. Short and plain.
