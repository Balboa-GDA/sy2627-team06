# STUDIO NAME: GAME TITLE

_Change this to your studio and game names. Then change the About box too: on your repo's main page, click the gear next to **About**. Keep the website link that's already there; it's your play link._

- **▶ Play our game:** https://balboa-gda.github.io/sy2627-team06/
- **📋 Our board:** https://github.com/orgs/balboa-gda/projects/10
- **🎨 Our mood board and concept art:** https://padlet.com/SFUSD/sy2627-team-06-mood-board-s026sddhbrabwydh2eju
- **🧱 Starting your greybox?** Open [GREYBOX-START.md](GREYBOX-START.md)
- **🎤 Our presentation deck:** _add the link here in spring_

**See your newest version:**

1. Push to `main`.
2. Wait for the green check on your commit (about 3 to 5 minutes).
3. Open the play link in a **private window** (Chrome: Ctrl+Shift+N, or Cmd+Shift+N on a Mac). A normal window can show an old saved copy.
4. Match the code in the game's bottom-right corner to your newest commit. Same code = newest version.

## How the play link works

You never export or upload the game yourself. Every time something reaches `main`, GitHub builds the web version and puts it online.

1. Work in Godot on a branch, and test it in Godot.
2. When it works, merge it into `main` and push (steps below).
3. Check it online with the 4 steps at the top of this page.

Only `main` gets a play link. Test your branches in Godot.

## Did it work?

Open the **Actions** tab at the top of this repo.

- 🟡 Yellow dot: still building.
- ✅ Green check: it's online.
- ❌ Red X: something stopped the build. Click it, then read the summary at the bottom of the page. **The last working version stays online** until you fix it.

## Our board

The board shows the truth about our team's work: what we plan, who is doing it and what is finished. **Mr. P grades what is in Done.** Don't click Turn in on Google Classroom; Classroom only holds the handouts and grades.

| Column | What goes here |
|---|---|
| **Backlog** | Every idea, even ones we may never have time for. A parking lot. |
| **To Do** | Only what we really plan to build. Our D cards start here, because they are required. |
| **In Progress** | Work someone is doing now. That person's name is on the card. |
| **Done** | Finished work, with the link on the card. |

**For every card:**

1. **Pick a card** in To Do. Open it, add your name under **Assignees**, and drag it to **In Progress**.
2. **Do the work.** Art, sound, writing or code.
3. **Put the link on the card.** Open the card, paste the link to your work in a comment (a video, a drawing, a doc, or our play link), and save it.
4. **Check that the link opens,** then drag the card to **Done**.

No link on the card? It isn't done yet. Add our own cards for bugs, tasks and ideas as we go.

## Code cards: one card, one branch

Art and writing cards don't need a branch. Code cards do. Keep each branch small: one card, one branch, merged in days, not months.

1. **Get the latest.** In GitHub Desktop, switch to `main` and click **Pull origin**.
2. **Make a branch.** **Branch > New Branch**. Name it after the card, like `player-jump`.
3. **Work and test in Godot.** Commit as you go.
4. **Merge into main.** Switch to `main`, **Pull origin**, then **Branch > Merge into current branch** and pick your branch. Click **Push origin**.
5. **Check the play link** after a few minutes. Paste it in a comment on the card and drag the card to **Done**.
6. **Next card, new branch.** Back to step 1.

## Rules that keep the build working

- **Use Godot 4.8**, the version on the class computers. Opening the project in a newer Godot and saving it will stop the build. Opening it in an older one (like 4.6 or 4.7) can delete animations without warning.
- **Working at home or on your own laptop (Mac or Windows)?** Install the same Godot 4.8 from [godotengine.org](https://godotengine.org/download/archive/), plus GitHub Desktop. Pull before you start and push before you stop, every time. If the build says an older Godot saved the project, stop and tell your teacher.
- **Match capital letters exactly.** `Player.png` and `player.png` are the same file on a Mac or Windows, but not in the web version. Rename files inside Godot (right-click > Rename) so scenes and scripts update too.
- **Keep the project at the top of the repo.** `project.godot` must sit right next to this README, not inside another folder.
- **Don't change or delete** `export_presets.cfg`, the `.github` folder or the `ci` folder.
- **Never commit a file that still has conflict markers** (`<<<<<<<`, `=======`, `>>>>>>>`). The build checks for them and stops.
- **Keep the Compatibility renderer.** Web games can't use Forward+ or Mobile.
- **Credit every asset in `CREDITS.md`.** One line each: what it is, where it came from, and what AI helped with. You can edit it right on github.com (open the file, click the pencil), so artists don't need Godot.
- **Clone, don't fork.** Everyone on the team clones this one repo. Never click **Fork**: that makes a separate copy nobody else sees.

## Our arcade card

Edit `arcade.json` so the class arcade shows our game:

| Field | What to write |
|---|---|
| `title` | The game's name (it can change any time) |
| `team` | Our studio name (not real names) |
| `tagline` | One sentence that makes someone want to play |
| `cover` | Path to a picture in this repo, like `art/cover.png` (16:9 looks best) |
| `controls` | How to play, short |
| `deck` | Our presentation deck link, in spring |

## Bringing in a game we already started

**The whole team switches to Godot 4.8 at the same time, at school and at home.** Opening the project in 4.8 upgrades it, and that's one way: after that, nobody opens it in 4.6 again, or work can be lost.

One teammate does steps 1 to 7. Everyone else waits, then pulls.

1. **Clone this repo.** Don't touch your old repo. It stays as your backup.
2. **Copy the files from inside your old project folder,** not the folder itself, into the top of this repo. `project.godot` should sit right next to this README.
   - **Don't copy** these from the old project: `.git`, `.godot`, `.github`, `README.md`, `.gitignore`, `.gitattributes`, `export_presets.cfg`. Keep the ones in this repo.
   - **Do replace** `project.godot` with your old one.
3. **Commit,** so we can go back. Don't push yet. Then open the project in Godot 4.8 and say yes when it asks to convert it.
4. **Fix three settings** in Project > Project Settings:
   - Rendering > Renderer: **Compatibility**. Lighting and effects can look different afterward.
   - Globals > Autoload: add `res://ci/build_stamp.tscn` and name it `BuildStamp`.
   - Application > Run: check that the main scene is your game's first scene.
5. **Play every scene.** Check that animations play, TileMaps look right, and the game looks like it did before. If something broke, ask before committing.
6. **Commit and push to `main`.** The move is done when our play link opens the game.
7. Add a line at the bottom of this README linking our old repo, so its history isn't lost.

---
The web build uses our own copy of Endless Access's open-source [godot-export-action](https://github.com/endlessm/godot-export-action) (MIT licensed), in `.github/actions`.
