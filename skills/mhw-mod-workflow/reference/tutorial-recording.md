# Recording a Blender Porting Tutorial

How a full port was turned into a narrated video for complete beginners. Method only; the recorder scripts are not part of this repository. Tags as in [SKILL.md](../SKILL.md). The clicks themselves: [button-route.md](button-route.md).

## 1. Order of Work

1. **Finish and game-test the mod first.** Record a route that is known to work, and note the count that proves each step.
2. **Script, then the owner's OK.** One short sentence per line, numbered `chapter_line` (`05_03`). After the OK never renumber: a new line becomes `05_03b`. Audio files carry the same name.
3. **Practise the whole route once with the mouse**, not filmed. A route replayed by script hides traps: the chain window only showed its real behaviour when it was clicked `[measured]`.
4. **Record chapter by chapter**, each from the file the previous chapter saved.
5. **Check the recorded mod like a delivery** (section 3) before editing.
6. **Edit to the voice**: cut waits, show the first use of a button in normal speed, run repeats fast.

## 2. Recording Rules

- The owner says yes to each block of mouse and screen use, and closes private windows. Stop when a person moves the mouse.
- Own portable Blender with its own settings. The owner's open windows are never touched.
- Real mouse and keyboard only; no Python console on screen. A background Blender may read saved copies for counts.
- 1920x1080, 30 fps, one fixed window size, key and mouse display in a strip at the bottom. Curved mouse path, about 1 s still before a new button, 2 s after a result.
- Per chapter save three things: the video, the start time of every script line, and a list of places to cut or blur (file window paths, user name, notifications).
- After each chapter read the counts from the saved file and look at frames of the video.

## 3. What Went Wrong, so Check It

| Mistake in a recording | Result | Check |
|---|---|---|
| Test pose only half undone (elbow) | Broken forearm in every later chapter and in game | Pose is identity in every saved file ([button route](button-route.md) §4) |
| Parts hidden during the MRL3 Generator | Wrong pictures on legs and hair | One material per part |
| Box selection without X-ray | Only the front points were taken, the eye did not close | Point count |
| "All counts equal" taken as proof | The faults above still passed | Run the final check on the zip **and** compare its files and pictures with the tested build |

## 4. Voice and Subtitles

- Use an original voice or one you have the right to use. Do not clone a voice actor from game lines.
- Check the voice files automatically: number of files, silence, clipping, and a transcript against the script. Then listen to lines with dropped words: two of 271 were marked OK although words were missing `[measured]`.
- Take subtitle text from the script, not from speech recognition; use forced alignment only for the times. One short plain line, in the bottom strip so it covers nothing.

## 5. Handover to Another Helper

Write it before you run out of quota, not after. It needs: status, where every file is, the jobs left in order, expected counts, the rules, and a sentence saying who may start and when. Two helpers never use the same mouse or folder at the same time.
