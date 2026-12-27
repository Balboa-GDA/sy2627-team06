# Greybox: Side View with Jumping

**This page is 3 cards. Make all 3 on your board, and do them in order.**

| Card | What you will have |
|---|---|
| **1. Greybox world** | A floor, two walls and a player made of shapes |
| **2. Player movement** | A player who walks and jumps, with code you can explain |
| **3. Movement gym** | A rule that says how big to build everything |

One person builds at a time. Everyone else on the card watches and checks the numbers. Save often (**Cmd+S** on a Mac, **Ctrl+S** on Windows).

---

## Two things to know first

**1. Where (0, 0) is.** It is the **top-left corner** of the screen. x gets bigger going right. **y gets bigger going down.** The screen is 1280 wide and 720 tall.

```
(0, 0) ───────── x gets bigger ────────▶ (1280, 0)
  │
  │  y gets bigger
  ▼
(0, 720) ────────────────────────────── (1280, 720)
```

**2. Every solid thing has two parts.**

| Node | What it does | Its Position is |
|---|---|---|
| ColorRect | What the player **sees** | its top-left corner |
| CollisionShape2D | What the player **bumps into** | its center |

They need to be the same size, in the same place. That is why their Position numbers are different in the tables below.

---

# Card 1: Greybox world

**Before you start:** in GitHub Desktop, switch to `main`, click **Pull origin**, then **Branch > New Branch**. Name it `greybox-world`.

## Step 1: Get your main scene ready

Your starter scene is made for a title screen. Change it so you can build a game world in it.

1. Open `main.tscn`.
2. Right-click the top node, `Main`. Click **Change Type**. Pick **Node2D**.
3. **The background disappears. That is normal.** Set these numbers in the Inspector to bring it back:

| Node | Field | Value |
|---|---|---|
| Background | Layout > Transform > Size | x: 1280, y: 720 |
| Background | Layout > Transform > Position | x: 0, y: 0 |
| Message | Layout > Transform > Size | x: 855, y: 120 |
| Message | Layout > Transform > Position | x: 212, y: 100 |

4. Save.

## Step 2: Make your player

1. Click **Scene > New Scene**. Click **Other Node**. Pick **CharacterBody2D**.
2. Rename it after your player, like `Pip`.
3. Right-click it, click **Add Child Node**, and add these three nodes: **ColorRect**, **CollisionShape2D** and **Label**.
4. Set these numbers:

| Node | Field | Value |
|---|---|---|
| ColorRect | Size | x: 32, y: 32 |
| ColorRect | Position | x: -16, y: -32 |
| ColorRect | Color | any color |
| CollisionShape2D | Shape | New RectangleShape2D |
| CollisionShape2D | Shape > Size (click the shape to open it) | x: 32, y: 32 |
| CollisionShape2D | Position | x: 0, y: -16 |
| Label | Text | your player's name |
| Label | Position | x: -16, y: -58 |

**Want a different size?** Pick your own width and height, then use this rule. It keeps your player's feet on the floor.

| Node | Position |
|---|---|
| ColorRect | x: half the width, with a minus. y: the full height, with a minus. |
| CollisionShape2D | x: 0. y: half the height, with a minus. |

5. Save it as `player.tscn`, next to `main.tscn`.

Your player looks huge here because Godot zooms in on small things. That is normal. Check sizes in `main.tscn`.

## Step 3: Make a floor

In `main.tscn`, right-click `Main` and add a **StaticBody2D**. Name it `Floor`, or its name in your story, like `Street`. Add a **ColorRect**, a **CollisionShape2D** and a **Label** inside it.

| Node | Field | Value |
|---|---|---|
| Floor | Position | x: 0, y: 680 |
| ColorRect | Size | x: 1280, y: 40 |
| ColorRect | Position | x: 0, y: 0 |
| ColorRect | Color | gray |
| CollisionShape2D | Shape | New RectangleShape2D |
| CollisionShape2D | Shape > Size | x: 1280, y: 40 |
| CollisionShape2D | Position | x: 640, y: 20 |
| Label | Text | the floor's name |

**Two kinds of Position:** the floor's Position is where it sits in the world. A child's Position is measured from the floor. To move the whole floor, click `Floor`, not its children.

## Step 4: Block the edges

Players always try to walk off the screen. Add two walls they can't see.

In `main.tscn`, add a **StaticBody2D** named `Edges`. Add two **CollisionShape2D** nodes inside it.

| Node | Field | Value |
|---|---|---|
| LeftEdge | Shape | New RectangleShape2D, Size x: 20, y: 720 |
| LeftEdge | Position | x: -10, y: 360 |
| RightEdge | Shape | New RectangleShape2D, Size x: 20, y: 720 |
| RightEdge | Position | x: 1290, y: 360 |

## Step 5: Put your player in the world

1. In `main.tscn`, drag in `player.tscn` from the FileSystem panel. Set its Position to `x: 100, y: 600`. Save.
2. Turn on **Debug > Visible Collision Shapes**. Now you can see what the player bumps into.
3. Press **Play**. Your player hangs in the air. **That is correct.** They have no code yet.

**Finish the card:** commit, merge into `main` and push (see **Code cards** in the README). Put the play link on the card and drag it to **Done**.

---

# Card 2: Player movement

**Before you start:** in GitHub Desktop, switch to `main`, click **Pull origin**, then **Branch > New Branch**. Name it `player-movement`.

**Set up your keys.** Click **Project > Project Settings > Input Map**. Type each name in **Add New Action** and click **Add**. Then click the **+** next to it and press the key.

| Action | Keys |
|---|---|
| move_left | A, Left arrow |
| move_right | D, Right arrow |
| jump | Space, Up arrow |

**Make the script.** Open `player.tscn`. Right-click the top node. Click **Attach Script**. For **Template**, pick **Empty** (it may say "Object: Empty"). Click **Create**. Save the scene.

You will add the code in 3 small pieces. **Press Play after each piece.** Type it yourself, and read each line out loud to your partner.

**Tabs matter.** One tab means "inside the function." Two tabs means "inside the `if`."

### Piece 1: Fall and land

Make your script look like this:

```gdscript
extends CharacterBody2D

@export var speed = 300.0
@export var gravity = 980.0
@export var jump_velocity = -400.0

func _physics_process(delta):
	if not is_on_floor():
		velocity.y += gravity * delta

	move_and_slide()
```

| Code | Read it out loud |
|---|---|
| `@export var speed = 300.0` | Make a number called speed that we can change in the Inspector. |
| `jump_velocity = -400.0` | Up is negative, because y gets bigger going down. |
| `func _physics_process(delta):` | Do this 60 times every second. |
| `if not is_on_floor():` | If the player is in the air... |
| `velocity.y += gravity * delta` | ...fall a little faster. |
| `move_and_slide()` | Now move, and stop when you hit something. This is always the last line. |

**Press Play.** Your player falls and lands on the floor.

### Piece 2: Walk

Click at the end of `velocity.y += gravity * delta`. Press Enter twice. Add these lines with **one tab**. They go above `move_and_slide()`.

```gdscript
	var direction = Input.get_axis("move_left", "move_right")
	velocity.x = direction * speed
```

| Code | Read it out loud |
|---|---|
| `Input.get_axis("move_left", "move_right")` | Left key is -1. Right key is 1. No key is 0. |
| `velocity.x = direction * speed` | Go that way at our speed. If direction is 0, stop. |

**Press Play.** Your player walks both ways and stops at the edges.

### Piece 3: Jump

Add these lines under the walking lines, above `move_and_slide()`. The first line has one tab. The second has two.

```gdscript
	if Input.is_action_just_pressed("jump") and is_on_floor():
		velocity.y = jump_velocity
```

| Code | Read it out loud |
|---|---|
| `if Input.is_action_just_pressed("jump")` | If the player just pressed jump... |
| `and is_on_floor():` | ...and they are standing on something... |
| `velocity.y = jump_velocity` | ...go up fast. |

**Press Play.** Your player jumps, but can't jump again in the air.

### Make it feel like your character

These numbers are only a starting point. A heavy robot and a tiny bird should not move the same way.

Open `player.tscn` and click the top node. Change these numbers in the Inspector, one at a time. Press Play after each change.

| Number | Make it bigger |
|---|---|
| speed | Faster walk |
| gravity | Falls faster, jumps lower |
| jump_velocity | Farther from 0, like -500, jumps higher |

If you change a number in the script and nothing happens, the Inspector's number is winning. Change it in the Inspector.

### Can you explain it?

Everyone on this card answers out loud, without looking:

1. Why is `jump_velocity` a negative number?
2. What happens if you take out `and is_on_floor()`? Try it, then put it back.
3. Why is `move_and_slide()` last?

### If something goes wrong

| What went wrong | Try this |
|---|---|
| Nothing works, or the game stops | Read the red line at the bottom of the script. One mistake stops the whole script. |
| "Invalid operands Vector2 and float" | You wrote `velocity` without `.y` or `.x`. |
| "Action doesn't exist" | The name in the Input Map and the name in the code must match exactly. |
| Player doesn't move | Attach the script to the top node of `player.tscn`, then save the scene. |
| Player falls through the floor | Check the floor's CollisionShape2D: Size x: 1280, y: 40 and Position x: 640, y: 20. |
| Player falls forever from the start | Set the player's Position in `main.tscn` to x: 100, y: 600. |
| Player floats or sinks into the floor | The player's ColorRect and CollisionShape2D don't line up. Check Step 2. |

**Finish the card:** commit, merge into `main` and push (see **Code cards** in the README). Put the play link on the card and drag it to **Done**.

---

# Card 3: Movement gym

**Before you start:** in GitHub Desktop, switch to `main`, click **Pull origin**, then **Branch > New Branch**. Name it `movement-gym`.

A gym is a test level. Each piece answers one question: **can my player climb this?** Find out now, before you build a real level at the wrong size.

**Make the gym scene.** In the FileSystem panel, right-click `main.tscn`, click **Duplicate**, and name it `gym.tscn`. Open it. Build the rest of this card there.

**Build the first piece.** Add a **StaticBody2D** named `Step40`. Add a **ColorRect**, a **CollisionShape2D** and a **Label** inside it.

| Node | Field | Value |
|---|---|---|
| Step40 | Position | x: 400, y: 640 |
| ColorRect | Size | x: 60, y: 40 |
| ColorRect | Position | x: 0, y: 0 |
| CollisionShape2D | Shape | New RectangleShape2D, Size x: 60, y: 40 |
| CollisionShape2D | Position | x: 30, y: 20 |
| Label | Text | 40 px |
| Label | Position | x: 0, y: -26 |

**Make three copies.** Click `Step40` and press **Cmd+D** (Ctrl+D on Windows). For **each** copy, go in this order:

☐ **Rename it.**
☐ **Move it:** change the Position of the top node.
☐ **Make Unique:** click CollisionShape2D, right-click its Shape, click **Make Unique**. If you skip this, changing the copy changes the first one too.
☐ **Size what you bump into:** the shape's Size and Position.
☐ **Size what you see:** the ColorRect's Size.
☐ **Change the label.**

| Name | Top node Position | Shape Size | Shape Position | ColorRect Size | Label |
|---|---|---|---|---|---|
| Step60 | x: 600, y: 620 | x: 60, y: 60 | x: 30, y: 30 | x: 60, y: 60 | 60 px |
| Step80 | x: 800, y: 600 | x: 60, y: 80 | x: 30, y: 40 | x: 60, y: 80 | 80 px |
| Step100 | x: 1000, y: 580 | x: 60, y: 100 | x: 30, y: 50 | x: 60, y: 100 | 100 px |

If the numbers look wrong, read the top line of the Inspector. It tells you which node you clicked.

**Test it.** Press **Run Current Scene** (Cmd+R on a Mac, F6 on Windows). Stand on the floor next to each piece and try to jump on top, 5 times each. Always start from the floor, not from another piece.

**Write the answer on the labels,** so your whole team can see it:

- 5 out of 5 times: `60 px: can climb`
- Sometimes (this feels unfair to players): `80 px: don't use`
- Never: `100 px: blocks the player`

**Write your team's rule on your card:**

> Our player can climb up to ___ px. Anything ___ px or taller is a wall.

Changed the speed, jump or gravity later? Come back and test again. Your rule may have changed.

**Now test what makes your game different.** Every platformer is different, so pick only the rows that match yours. Copy a piece you already have, then move or resize it.

| Your game has | Build this | Write this on the label |
|---|---|---|
| Gaps to jump over | Two pieces. Move them apart until the player can't make it. | The widest gap they can jump |
| Low ceilings or tunnels | A piece above the floor. Lower it until the player doesn't fit. | The lowest space they fit under |
| Something that chases or moves | One moving piece coming at the player. | How close it gets before it feels unfair |
| Double jump, dash, wall jump or climbing | Make a card and code it first. Then build one piece only that move can reach. | How high or how far it goes |

**Last check:** try to get stuck. **In your real level, every place the player can fall into needs a way out.**

**Finish the card:** commit, merge into `main` and push (see **Code cards** in the README). Put the play link on the card and drag it to **Done**.

---

**What's next:** make a card for your game's main action, the thing your player does again and again. Use your climbing rule for every piece you build.
