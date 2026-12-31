# 3kdb Manual

This is the full guide to 3kdb: what it is, how to use it, and how to add your own code. You don't need any coding experience. Read it from the top, or use the contents to jump to what you need.

**Other guides:**
- [setup.md](setup.md): the quick install steps
- [faq.md](faq.md): short answers to common questions and problems
- [github.md](github.md): updates, forks and sending in changes
- [tmux.md](tmux.md): optional, for playing on a server and switching between devices
- [ssh.md](ssh.md): connecting to a server, or your own PC, from another PC or a phone

**How to read this manual:**
- Anything in a grey box is something to type, paste or put in a file.
- Byron is the example player. Wherever you see `byron`, use your own character's name, in lower case.
- Words in angle brackets, like `<mob>`, mean "put your own word here". Leave out the `<` and `>`. So `kill <mob>` could become `kill rat`.

## Contents

- [What is 3kdb?](#what-is-3kdb)
  - [Words you'll see](#words-youll-see)
- [Installing 3kdb](#installing-3kdb)
- [Your first login](#your-first-login)
  - [Add your character](#add-your-character)
  - [Log in](#log-in)
  - [Run setup once](#run-setup-once)
  - [Try these first](#try-these-first)
- [The menu](#the-menu)
- [The screen](#the-screen)
- [Typing commands](#typing-commands)
- [Finding commands](#finding-commands)
- [Game rules you must know](#game-rules-you-must-know)
- [Getting around](#getting-around)
  - [Make sure the map knows where you are](#make-sure-the-map-knows-where-you-are)
  - [Walk to a place](#walk-to-a-place)
  - [Add a speedrun](#add-a-speedrun)
  - [Search the map](#search-the-map)
  - [Look up an area](#look-up-an-area)
  - [Look up a quest](#look-up-a-quest)
  - [Look up artifacts and world drops](#look-up-artifacts-and-world-drops)
  - [Update the map](#update-the-map)
- [Bots](#bots)
  - [Start a bot](#start-a-bot)
  - [Control a running bot](#control-a-running-bot)
  - [Check on a bot](#check-on-a-bot)
  - [Bot settings](#bot-settings)
  - [Run several areas in a row](#run-several-areas-in-a-row)
  - [Add your own steps](#add-your-own-steps)
  - [Rastafan Hell](#rastafan-hell)
  - [Serinth 1.0, 2.0 and the Lucanus set](#serinth-10-20-and-the-lucanus-set)
- [Deadman timer](#deadman-timer)
- [Fighting](#fighting)
  - [Strategies](#strategies)
  - [Mob kill actions](#mob-kill-actions)
  - [Corpse actions](#corpse-actions)
- [Guilds](#guilds)
- [Trackers and reports](#trackers-and-reports)
- [Crafting and professions](#crafting-and-professions)
- [Chat, logs and Discord](#chat-logs-and-discord)
  - [Chat window](#chat-window)
  - [Logging everything](#logging-everything)
  - [Sending chat to Discord](#sending-chat-to-discord)
- [Settings](#settings)
  - [Toggles](#toggles)
  - [Hide spam (gags)](#hide-spam-gags)
  - [Colours](#colours)
  - [Data panel](#data-panel)
  - [The room strip under the map](#the-room-strip-under-the-map)
  - [Hide the map](#hide-the-map)
  - [Bigger chat window](#bigger-chat-window)
  - [Phones](#phones)
  - [Sounds](#sounds)
- [Leaving the game](#leaving-the-game)
- [Making your own commands](#making-your-own-commands)
  - [Where your code goes](#where-your-code-goes)
  - [Pick an editor](#pick-an-editor)
  - [Your first alias](#your-first-alias)
  - [Aliases with your own words](#aliases-with-your-own-words)
  - [Your first action](#your-first-action)
  - [Actions that catch words](#actions-that-catch-words)
  - [Be careful with actions](#be-careful-with-actions)
  - [Variables](#variables)
  - [Making decisions](#making-decisions)
  - [Colour, hide or change text](#colour-hide-or-change-text)
  - [Check something every round](#check-something-every-round)
  - [Keep it fast in fights](#keep-it-fast-in-fights)
  - [Bot hooks](#bot-hooks)
  - [The deadman alias](#the-deadman-alias)
  - [Load your changes](#load-your-changes)
  - [If something doesn't work](#if-something-doesnt-work)
  - [Saving your code](#saving-your-code)
- [Keeping 3kdb updated](#keeping-3kdb-updated)
- [Where everything lives](#where-everything-lives)
- [Command reference](#command-reference)
  - [General](#general)
  - [Mapping](#mapping)
  - [Bot commands](#bot-commands)
  - [Combat](#combat)
  - [Corpses](#corpses)
  - [Trackers](#trackers)
  - [Crafting](#crafting)
  - [Professions](#professions)
  - [Chat (MIP)](#chat-mip)
  - [Eternal](#eternal)
  - [ROLM](#rolm)
  - [Chaos areas](#chaos-areas)
  - [Fantasy areas](#fantasy-areas)
  - [Science areas](#science-areas)
  - [Debugging](#debugging)
  - [Guild commands](#guild-commands)

---

## What is 3kdb?

**3Kingdoms** (3k) is a MUD: an online game played entirely with text. You read what's happening and type what you want to do.

**TinTin++** (`tt++`) is the program that connects you to the game. It's called a MUD client. On its own, it just shows text and sends what you type.

**3kdb** is a big collection of TinTin++ scripts that sits on top. It adds:

- a screen with a map, chat window, health bars and stats
- a map of the game that can walk you to places
- bots that can run through areas for you while you watch
- trackers for damage, experience and items
- tools for every guild, and for crafting
- a place for your own custom commands

### Words you'll see

- **Alias:** a short command you make that runs other commands.
- **Action** (or trigger): something that runs by itself when certain text appears.
- **Bot:** a script that walks an area and fights for you.
- **Speedrun:** a named place the map can walk you to, like `shop`.
- **Vnum:** a room's ID number on the map.
- **MIP:** the behind-the-scenes data feed 3kdb uses for your health bars and chat window.
- **Gag:** hiding lines of text you don't want to see.
- **Linkdead:** your character is still in the game, but you're disconnected.
- **Mob:** a monster or other creature in the game.
- **CoT:** Center of Town, the main hub of the game.
- **GXP:** guild experience.
- **VAF:** a game perk. Some 3kdb features need one, and the command list says when they do.
- **Repo:** short for repository. It's the `3kdb` folder and everything in it.

[Back to top](#3kdb-manual)

---

## Installing 3kdb

[setup.md](setup.md) has the full steps with fixes for common problems. The short version, once TinTin++ and git are installed:

```bash
cd ~
git clone https://github.com/jmitchell33/3kdb.git
cd 3kdb
tt++ startmenu.tin
```

Don't install TinTin++ with `apt-get`, because that version is very far behind. Use the instructions at https://tintin.mudhalla.net/install.php instead.

**Playing on a server you SSH into?** Run 3kdb inside **tmux**, so it keeps running when your connection drops and you can carry on from another device. It's optional. See [tmux.md](tmux.md). To set up SSH and connect, see [ssh.md](ssh.md).

[Back to top](#3kdb-manual)

---

## Your first login

### Add your character

1. On the menu, press **Enter** on `[ Add ]`.
2. Type your character's name and press Enter.
3. Type your guild and press Enter. No guild yet? Type `adventurer`.
4. Type your password and press Enter, or just press Enter to type it at each login.

The menu creates everything your character needs.

### Log in

Press **Enter** on your character. You'll see the screen fill up as 3kdb loads. Give it about 10 seconds to finish.

If the name isn't on the game yet, it asks `Would you like to create this character`. Check the spelling, then type `y` to create it, or `n` to cancel. Your saved password is used for you, and the game asks a few more questions. See [Step 5 of the setup guide](setup.md#step-5-log-in). Get to level 2 soon, because level 1 characters can be lost. 3k also only allows one character per player until level 50, so read `help characters` before making a second one.

### Run setup once

Do this once per character. Type each line and press Enter:

```text
setup_3kdb
setup_3kdb_hpbar
```

`setup_3kdb` changes some game settings so that 3kdb can read rooms and monsters properly. `setup_3kdb_hpbar` sets up your guild's health bar. Not every guild has one, so if the game says `There is no reason to...`, skip it.

**Bards:** 3kdb assumes you also have this setting on:

```text
bset auto_shield 1
```

### Try these first

```text
dblib
speedruns
botlist
strategies
```

[Back to top](#3kdb-manual)

---

## The menu

The menu is what you see each time you start:

```bash
cd ~/3kdb
tt++ startmenu.tin
```

**On the character list:**
- **Up / Down:** pick a character
- **Left / Right:** change guild, if you listed more than one
- **Enter:** log in
- **1 to 9:** log in directly. With 10 or more characters, or if the list doesn't all fit on your screen, type the number and then press Enter.
- **Page Up / Page Down:** move a screenful, if the list doesn't all fit
- **Tab:** jump to the Edit and Remove buttons
- **q:** close the program

**On the button row:**
- **Add:** add a character
- **Edit:** change a character's guild list. The first one listed is the default.
- **Remove:** take a character off the menu. Its files are kept.
- **Log in as guest:** play straight away with no character or password. The game doesn't save guests.
- **Quit:** close the program

You can also click names, guild arrows and buttons. Hold **Shift** to select text while the menu is showing.

The list shows as many characters as your screen has room for and scrolls as you move. `▲ 3 above   ▼ 5 below` under it shows how many are hidden. You can tap or click that row to page through the list, or use the mouse wheel.

**The menu also shows:**
- **Next reboot:** when the game will next restart. It appears after a character has logged in.
- **Linkdead timers:** how long until the game boots a character you left linkdead.

**Refreshing linkdead timers:** press **0** twice quickly. The menu logs each linkdead character in and drops it again, which restarts its timer.

Typing anything else at the menu runs it as a TinTin++ command.

[Back to top](#3kdb-manual)

---

## The screen

Once you're logged in, the screen has these areas. Their exact size depends on your window.

- **Chat window (top left):** tells, party, clan, guild and high mortal chat, kept apart from the game text. The header shows `TELLS PARTY CLAN GUILD HM`.
- **Status bar (below chat):** idle time, the deadman countdown, game uptime, time to reboot, lag, and combat status.
- **Game text (middle left):** the main game output. This is where you read what's happening.
- **Map (top right):** where you are. It follows you as you walk.
- **Data panel (lower right):** tabs for **General**, **Bot** and **Map**. It shows corpses, bot status, the XP tracker and active strategies.
- **HP bars (bottom):** health, spell points, guild points and enemy health.
- **Input line (very bottom):** what you're typing.

**Useful commands:**
- `mapFull` switches the map to full screen. Run it again to switch back.
- `hidemap` hides the map and gives its space to the data panel. `showmap` brings it back. See [Hide the map](#hide-the-map).
- `hidecaption` hides the data panel and stretches the map down into its space. `showcaption` brings it back. With both hidden, chat and game text use the full width.
- `hidechat` hides the chat window and `hideticker` hides the Idle/Deadman box, for more game text room. `showchat` and `showticker` bring them back. See [Hide the chat window](#hide-the-chat-window).
- `toggle halfchat` makes the chat window take the top half of the screen. `toggle bigchat` stretches it down to the HP bars and hides game text. See [Bigger chat window](#bigger-chat-window).
- `caption_view general` or `caption_view bot` switches data panel tabs.
- `caption-help` explains the data panel.
- `init_screen` redraws the whole screen if it looks wrong.
- `draw_all` redraws the panels.

**On a small screen or phone:** 3kdb redraws when you resize the window. When the window is 75 columns wide or less, it switches to a phone layout. `toggle phone_layout` turns that off, and `toggle phone` hides the side panels on any phone screen. See [Phones](#phones).

The start menu fits itself to your screen too. The logo shrinks to one line, and the character list scrolls, so the buttons always stay in view.

[Back to top](#3kdb-manual)

---

## Typing commands

**Run several commands at once** by putting `;` between them:

```text
say one;say two
```

**Press Enter on an empty line** to repeat your last command. This is handy in fights, but be careful with it.

**Up and Down arrows** go back through what you've typed.

**Page Up and Page Down** scroll back through the game text.

**Search what's on screen** with `grep`:

```text
grep hello
```

**Do maths** with `calc`:

```text
calc 100/5*25
```

**Walk with the keyboard** using Alt plus a letter:

- `Alt+i` north, `Alt+m` south, `Alt+j` west, `Alt+l` east
- `Alt+u` northwest, `Alt+o` northeast, `Alt+n` southwest, `Alt+,` southeast
- `Alt+k` look

**Use the mouse** with `qq`. It turns mouse clicks on or off, so you can click the data panel tabs. Run `qq` again to turn it off, which also lets you select text normally.

**Long help pages** stop with `More: 0-19(26) : [q,b,<cr>]`. Press Enter for the next page, `b` to go back, or `q` to stop. To stop the pauses, set a bigger page size. `help setmod` explains this and the other options:

```text
setmod ROWS 999
```

**Commands starting with `#`** go to TinTin++ itself, not the game. TinTin++ has its own help too:

```text
#help alias
```

[Back to top](#3kdb-manual)

---

## Finding commands

3kdb has hundreds of commands, so you won't remember them all. These find them for you.

**List commands by type:**

```text
dblib bot
```

The types are `eternal`, `rolm`, `crafting`, `mapping`, `chaos`, `fantasy`, `science`, `guild`, `misc`, `corpse`, `combat`, `profession`, `debug`, `trackers`, `bot` and `mip`.

**List your guild's commands** using 3 or more letters of its name:

```text
dblib bard
```

**Short filters work too.** 3 or more letters of a type list that type, so `dblib cra` or `dblib craft` lists crafting. Commands with those letters in their name show under it.

```text
dblib cra
```

**Search command names.** Anything that isn't a type or a guild lists every command with those letters in its name, the ones starting with them first:

```text
dblib bag
```

**Get details on one command:**

```text
dbinfo go
```

That shows its type, how to use it, what it does, and which file it's in.

**See what's changed in 3kdb lately:**

```text
dblog
```

That shows the 10 newest changes, with a `*` on ones you haven't seen yet. At login, 3kdb tells you when new ones have come in. `dblog more` shows the next 10, and `dblog all` shows them all. To find one, add words (`dblog hell bot`), or use `dblog file <part of a file name>`, `dblog by <name>` or `dblog since 2w`. `dblog show <hash>` gives the full write-up and the files it changed. `dblog new` checks GitHub for changes you haven't pulled yet. `dblog help` lists it all.

dblog asks GitHub in the background with `curl`, which comes with Ubuntu, so you can keep playing while it fetches. It saves the list in `vars/dblog_data/` and asks again at most every 10 minutes. If GitHub can't be reached, it shows the saved list and says exactly why, such as a firewall, a Wi-Fi login page or GitHub's hourly limit. It works without git too. In a downloaded folder, `dblog new` lists which of your files are different from GitHub's. See [dblog problems](faq.md#dblog-problems) for fixes.

Only changes that made it into the main 3kdb project show, so unfinished or dropped work never does, and a change that was undone hides along with the undo.

**The game has its own help** too:

```text
help
```

The [command reference](#command-reference) at the end of this manual lists 3kdb's commands in one place.

[Back to top](#3kdb-manual)

---

## Game rules you must know

3k has rules about scripts and bots, and 3kdb makes it easy to break them by accident. Read them yourself:

```text
help rules
```

In short, as those rules say:

- **Be present when you play.** Most scripting is allowed, but you must be able to answer players and wizards within a reasonable time while you're advancing your character. Leaving automation running while you're away is not allowed. Just hanging out doing nothing is fine.
- **Don't get in other players' way.** If your script steals a kill, corpse or equipment, stop, sort it out with them, and fix your script.
- **No anti-idling.** You must never have a trigger or timer that just keeps you from going idle.
- **Extra characters have rules too.** The menu makes it easy to have many characters, so read this as well:
  ```text
  help seconds
  ```

If you're not sure whether something is allowed, ask a wizard before you do it. The rules in the game always win over anything in this manual.

[Back to top](#3kdb-manual)

---

## Getting around

### Make sure the map knows where you are

The map has to match where you really are, or walking commands will go wrong. If it looks wrong:

```text
findhere
```

When it works, it says `YOU HAVE BEEN FOUND`. If several rooms look the same, these walk around until it knows for sure:

```text
findhere-auto
```

```text
findhere-auto stop
```

To set the map position yourself, without moving your character:

```text
mapgo cot
```

### Walk to a place

See where you can go:

```text
speedruns
```

The list is long, so you can filter it. The filters and the total are at the bottom of the list too.

- By type: `shop`, `mob`, `area`, `eq`, `item`, `misc`, `clan`, `crafting` or `deathtrap`.
- By realm: `chaos`, `fantasy`, `science`, `pinnacle` or `newbieland`. The realm comes from the area the map has for the speedrun's room, so guild and clan halls are left out.
- By any word from a speedrun's name or description (`speedruns vampires` finds `parisvampires`).

The first few letters of a filter are enough (`ch`, `fan`, `sci`, `sh`, `cl`), as long as no other filter starts the same way. You can mix them, and any word that isn't a filter is searched for:

```text
speedruns shop
speedruns fan mob
speedruns ch smurf
```

Walk there:

```text
go shop
```

Walk back to where you ran `go` from:

```text
go_back
```

If a bot is running, `go` pauses it first. With a bot loaded, `go_back` goes to the room the bot was paused in, even after more `go` trips or walking around in between.

`go` checks first that the map is in the room you are in, by the room name and exits the game sends. When they don't match it stays put and shows both rooms, because a walk from the wrong room ends up anywhere. Type `findhere` to put the map right (`findhere-auto` when more than one room fits), then `go` again. If the map is right after all, `go <speedrun> anyway` skips the check. The warning also shows with the `go_echo` toggle off.

The maze west of the Section Z arcade (The Rejected Game) spins while you are in it, so `go` to anywhere else is blocked in there and tells you how to get out. `go maze_exit` works: it walks to the way out one room at a time and fights each mob that blocks, because you can't walk past them. The map turns along with the maze by itself. If it is wrong anyway, `rotate`, `findhere` and `findhere-auto` all find your room again. Then `exit` steps out to the arcade, and your own `brief` setting comes back as soon as you are out. The other ways out are a port, or dying to a mob.

The Shadow Prison (in the Mystic Seal, `go shadowprison`) throws you to another part of it every 20 to 40 moves or so. The map is lost for a moment then, which is normal in there. Keep walking: it finds you again by the exits, mostly within 2 or 3 rooms, and a message says so. A `go` waits for that and then carries on by itself. When there is no way from the part you are in, it walks around until the next throw. `walkstop` stops it. To get out, type `go` and a place outside.

The Museum in Pinnacle (`go gallery`) moves its archways around from time to time, so the links on the map can't be trusted in there. From the Gallery Atrium on, the map finds you by the name of the room instead. Walk by the exits the game shows, and use `go` from the Atrium to leave.

Inside the Section Z game, `go` leaves by pausing the game, which doesn't work in a fight, so in a fight it waits until the fight is over. `go_back` takes you back in through the title screen with `unpause game`.

In the Catacombs, a statue can block the way down, which would break a speedwalk. So `go_back` to a Catacombs room walks to the area's start room, then goes one step at a time. If a statue blocks the way, it kills the statue and keeps going. It stops if the room's exits don't match the map, if a bot starts or stops, or if you `go` somewhere else.

In Carnegie Hall an usher stands in the way north of the lobby. `go` and `go_back` walk the hall one step at a time and kill the usher when it blocks the way, then keep going.

Three more areas are walked the same way, one step at a time, killing whatever blocks the way. In the Temple of Drackonus blood pool sharks stop you leaving a room, and the pool rooms with no exits shown need `swim <direction>`, which the walk sends for you (you get in with `dive pool`). In Underwood Disease Testing Center a patient pushes you out of the way in the halls. In Kilton Research a security guard at the security station won't let you by. If a step walk finds no path at all from where you are, it stops and says so.

O'Hare International Airport (the old man in the line and the ticket agent) and Alfonzo's Nightmare (the laughing students and Mr. Kargo) are walked the same way. In Dundee Poachers thick foliage sometimes stops a move ("more effort to cut through"), so the walk, a bot or a speedrun sends that move again instead of losing its place. The current in the Silicon Caverns ("You fight against the current") does the same most of the time, and is handled the same way. In Dragonball Z, Piccolo stands in the way into Korin's Tower until he is killed. On Snake Way, street sweepers push you off if you walk on past one, so the walk kills a sweeper in the room before the next step. If you're pushed off anyway, the walk waits until you land in the fountain in HFIL and goes on from there. On both Alien Ships (`go queen1` and `go amy1` for 1.0, `go queen2` and `go amy2` for 2.0) the aliens in the room north of the queen keep you out of the reactor, so the walk kills them and goes on. If another player is already in that room, you climb back up and the walk stops. The queen is left for you to fight, and she keeps you in until she is dead. In Crydee the Royal Guard keeps you out of the training quarters, dungeons and cells until he is killed. In the Hobgoblin Cave the hobgoblins at the entrance and the guard further in grab you or shove you back, so the walk kills them and steps on. The only way into Deep Mountain (Beloch's arena) is through the Drow Temple, where the temple guards at the junction stop you, so `go beloch`, `go deepmountain` and walks back out of Deep Mountain step through the temple and kill the guards first. On the tor in the Menhirs, dark clerics stop you going on, so the walk kills them first. In the temple in the Gamal Island volcano, ninja guards ambush you and stop the move, so the walk kills them and sends it again.

In Murus Faralain 2.0, with its Faunist Guild, crypt, tunnel and tower, the mobs hunt you from room to room, so the walk kills whatever attacks before the next step and doesn't pull a pile of them along. It walks on from a room where another player was already fighting, unless that player is on your whitelist. In the Symbearn Crypt (1.0 and 2.0) the traps in the corridor and the hall each stop a step once, so the walk sends that step again. It climbs out of the pit, jumps across and opens the ancient door by itself. If the door stays shut because you couldn't take the dagger, the walk stops and tells you what to do.

A bot whose start room is in one of these step walk areas (`+bot` or a bot cycle) walks there the same way, and the bot only starts once the walk gets to its start room. If the walk stops on the way, the bot isn't started, and in a bot cycle the next bot starts instead.

**How `go` and `+bot` find their way.** Both are meant to work from anywhere on the mud. The map finds the shortest way from the room you're in to the room you asked for, and three things make up that way:

- **Exits** are the plain moves and words between two rooms (`n`, `enter`, `climb wall`). They are sent all at once, so this part is instant.
- **Rides** are for anything that carries you and takes a while, like a shuttle, a boat, an elevator or a long fall. `go` normally sends all its moves at once, so the ones after boarding would fail while you're still on the boat. At a ride the walk stops, gets on, waits until you arrive, then walks the rest by itself. They are in `common/map/rides.tin`.
- **Step walks** (called `swalk` in the files) are for places where something can stop you on the way, like a guard, a slippery floor or wind. If one move is blocked, the rest would still go out and you'd end up lost. So the walk takes one step, looks at the room, kills what is in the way, and only then takes the next step. An area that works like this is called a step zone. They are in `common/areas/stepwalk.tin`.

In short: if something carries you, it's a ride. If you walk yourself but something can stop you, it's a step walk. You don't have to do anything for either. `ridestop` calls off a ride, and `walkstop` stops a step walk.

A **trip** goes somewhere, does something there and comes back, like `dcoffin` and `scoffin` or the `coffinDonate` and `coffinSell` strategies. It works from anywhere, with a bot running or not: the bot is paused, the fight is finished first, and every ride and step walk on the way there and back is waited for. The Section Z game is paused and unpaused for you, and it goes back into the Chaos Sewers through the bowl. Back in the same room the bot goes on by itself. Where the map has no way out and back, it says so and the bot just carries on. `tripstop` calls a trip off.

If something still blocks a plain walk halfway, like a locked door, a message says so two seconds later. It names the room you are in and the room the map has when those differ, and tells you to use `findhere`. Commands that were waiting for the walk to arrive, like the ones `getmarble` sends, are dropped then.

If a place can't be reached from somewhere, one of those three is missing. The top of both files explains how to add one.

In the drow maze under the Underdark, going down any of the four stairs past the mobs lands you in Hell. The maze is a step zone, so `go ud_freezer` (or a bot or another speedrun further in) kills everything above each stairs first and only then goes down. `go ud1` to `go ud4` take you to the four stairs. They stop when a mob is in the way, so you kill it and type the same `go` again, and they leave the mob at the stairs themselves alone. The Drider Guards in the shed that leads down there, and the drow on the landing under it, are killed on the way too, so `go dragonrealms` gets past them. `go udark1`, `go udark2` and `go udark3` take you to the three guard spots above the maze, straight from one to the next, and stop at a mob in the way like `go ud1` to `go ud4` do.

Rides (a truck, a shuttle, a boat) carry you somewhere and let you out a while later. A speedwalk would send the moves after boarding while you're still riding, so a walk that boards a ride stops there, waits for the ride to arrive, then walks the rest by itself. A bot start (`+bot`) waits for it too. `ridestop` stops a ride, also while it is still looking for the way in (like the Chaos TV), and drops the rest of the walk. Every ride says so when it boards, and `toggle go_echo` off hides that line with the other ride lines. If you play with the game's brief on, it is turned off while you ride and put back when the ride lands, gives up or is called off, since some rides watch for a line of a room's description. The D.C. Megatech bullet trains under the Houston Transportation Center, Atlanta, Detroit and the other cities are rides as well. One comes by every couple of minutes, so a walk only takes one when walking there is a lot longer or not possible, like to the Atlanta airport. If you step off by hand before it leaves, the ride is called off and the map stays at that stop. The Houston to Midway shuttle only comes when someone walks into its dock, so a walk waiting for it steps out and back in to call it. The elevators in D.C. Megatech are rides too. A walk or bot presses the button, waits in the hallway until the car comes (up to two minutes when it is on another floor), steps in and presses the floor, and the mail chute on floor 300 is the quick way back down. `+dcmegatech-all` clears every floor you can reach in one go. `+dcmegatech20-all` does the same in 2.0. The floors from 350 up open at a wall panel that takes a passkey from the Megatech quest, and the right panel is in a different room for each player: `megapanel` on that floor walks every room and stops at yours, `megapanel stop` ends it. The rides are listed in `common/map/rides.tin`. The same wait covers a few other slow or tricky moves: the Ravenloft mists (it kills the Nightmare that shows up when you don't wear the phylactery, then goes in), the Seahaven glacier climb and slide, the Wayhaven Dock ferries, and the Necropolis opening in Erah, which moves between the pathway rooms (it searches each one until the orb lights it up, so you need the Step 3 orb). It also covers the Midway and Houston shuttles in Science (it waits for the shuttle to dock before boarding), the Starcraft pod, the Ravenloft coach and the trapworks cart, the ship between Florin and the Cliffs of Insanity, the temple portal in the Overlands, the two Fallout Shelter doors, the Mystic Seal matrix, and in The Secret of Nimh the haze at the gate (it turns you into a mouse and drops you in the field) and touching your reflection to get back to the lane. The fall down the shaft in the cave above Pyron's tomb and the Gargoyle Den is one too. So is the Chaos TV, which wanders the streets of Chaos: a walk into Dexter's Laboratory (channel 3) or Dragonball Z (channel 1) goes to the Center of Chaos, walks the TV finder loop one room at a time until the TV is in the room, turns the knob to the channel and enters the screen (`tvsearch` stops the search). Going out by `enter door` or `enter vortex` lets you out wherever the TV is, and the walk goes back to the Center of Chaos and on from there. The Erratio Forest is through the TV too: the walk finds it showing the forest and squeezes in, and `enter gap` lets you out wherever the TV is, so the walk goes back to the Center of Chaos the same way. The Ice Cream Truck drives the same streets, so a walk into the Good Humor Truck finds it the same way and enters, and `out` lets you out wherever it is parked. The first word at the Alizarian Tower (`recite teleuteiu`) slows time for a while before it moves you, so the walk waits for it before the second word. The old ship from the beach dock east of Fantasy to Taslen (Desert Nomads and the desert areas) is a ride both ways: the walk boards, waits for the ship to dock on the far side and walks off. The bullet train between the Houston station and Mega-Tokyo is a ride both ways, and it boards at once when the train is already in. In Mega-Tokyo the Shintaro ultravator is a ride to the lobby, City Hall and Mayfair & Mayfair floors, and so is the teleporter in the Yoshiko building. The docks gate opens from the guard shack (`push green button`), so a walk to the docks goes through the shack. You lose your followers on the fall, and they wait for you at the top. A ride that never arrives stops the walk, and in a bot cycle the next bot starts instead. A bot whose start room the map can't reach isn't started either, and a cycle moves on the same way.

The Fallout Shelter doors want a color code that changes every few hours. The walk tries the saved code (`fdkey`) and, if it has changed, solves it again with `dsolve`, then goes on through. `go cooler` walks through both doors and down the west side of the core and stops in the room north of Mike Mckelly, so you choose when to go in. Core Guards stand in the core passages. The walk stops at each one so you can check for players and kill it yourself, then `go cooler` again.

The Mystic Seal matrix is behind a shield. Once it is down it stays down for a while, and the walk just touches the matrix. While it is up, the walk goes to Lally's Pub and says `zinfandel` to Marcus so he heads for the seal, then walks back and says `incantation` so he and Arlane open it. If Marcus isn't in the pub the walk stops, and a bot cycle moves on to the next bot. The earth elementals in the crevice and inside the Seal block some moves, and in the Titan ruins (`go seal_titans`) the titans bar the way up the path, so walks into and around the Seal and the Titan ruins go one step at a time and kill them. `go seal_exit` walks back out through the exit matrix, no port needed.

The death trap speedruns (`deathtrap1`, `deathtrap2` and so on, `speedruns deathtrap` lists them) walk you to the room just outside a death trap and stop there. Nothing deadly is sent. When you get there, a message names the trap and the command that would kill you, in case you really want to. If you do die in one, the NOTE in the chat window and Discord says which death trap it was. If the room doesn't look like the one on the map, it says so instead.

In the Taslen desert the wind ("Hot desert winds buffet you around") pushes you on into a room next door after a move, and most desert rooms look the same. The map keeps a list of every room you could be in and weeds it out with each room line, so it finds its place again after a push. `go` walks the desert one step at a time and waits a moment in each room so the map follows the wind before the next step. Dust devils can also blind you with sand. While blind there are no room lines, so a step walk waits, and when your sight returns it glances once and the map finds its place again from the exits. Some desert exits (like `ride turtle`) aren't in the room line, so only compass exits are compared there. The old ship stops at both docks, so a walk that starts on board gets off at whichever dock it reaches, works out which one it was, and takes the ship across again if that was the wrong side. Getting out of the hay storage room often fails, and `out` is sent again until it works.

Aegis Global's mobs are aggressive, so `go` and `go_back` walk carefully there, both into the building and out of it. They walk one room at a time. If a mob attacks, they stop and fight until the room is quiet, then take the next step. Outside the building it's a normal speedwalk again. A `go` to one of the Aegis speedruns (`aegis1` to `aegis7`, `troopers`, `aegis_passcard`, `aegis_bodyarmor`, `aegis_faceplate`) is still a plain speedwalk, even from inside the building, so you can rush through and leave the mobs be. The careful walk is for `go_back` (like the walk back after a donate trip) and for a `go` from inside Aegis to somewhere outside it.

Some rooms are marked `avoid` on the map so walks never go through them, like a trap or a beach that only leads to a dock. When the only way to a place goes through one of those, `go`, `go_back` and a bot's walk to its start room go through it anyway, just for that walk. The rooms allowed are listed in `map_pass_avoid` in `modules/map/maphelper.tin`, and they stay marked `avoid` for every other walk.

`curenow` walks to the doctor in the Disease Control Center above the Pinnacle Hospital, has him `diagnose` you and pays to cure whatever he finds, like rabies from the Laboratory Maze rats. He tells you the price first, and it costs coins. It checks again after each cure in case there was more than one, then walks back to where you were. With nothing to cure it just walks back.

### Add a speedrun

The room must already be on the map. Stand in it and type `infoPane` to see its vnum (room number).

**Just for you:** add a line to the bottom of `chars/<yourname>/aliases.tin`:

```text
.add_speedrun {mytarget} {misc} {13717} {My description};
```

- `mytarget` is what you type after `go`.
- `misc` is the type the `speedruns` filter uses: `shop`, `mob`, `area`, `eq`, `item` or `misc`.
- `13717` is the vnum.
- The last part is the description `speedruns` shows.

Log out and back in, then `go mytarget`. A name that's already in the list is replaced by yours.

**For everyone:** add the same line to `common/map/speedruns.tin`, in the group it fits. That file holds only `.add_speedrun` lines, because other clients read it too. The commands that use the list are in `common/map/speedrun_logic.tin`. Use a name that isn't taken (check with `speedruns`). If you mapped new rooms to get there, run `mapsave` so they're in the shared map too. Then send both files in a [pull request](github.md).

### Search the map

- `mapfind <text>` lists rooms matching your text.
- `mapsearch <text>` searches room names and notes.
- `mappath <text>` finds a path to a matching room and shows it.
- `ridestop` stops a ride (truck, shuttle, boat, or the search for the Chaos TV and the like) and drops the rest of the walk.
- `walkstop` stops a step walk (the careful walk that goes one room at a time) where you are. Type your `go` again to go on.
- `tripstop` calls off a trip that goes somewhere and comes back by itself, like `dcoffin`, `scoffin` or `curenow`.

### Look up an area

`adata` shows what 3kdb knows about an area: mob class range, alignment, reset and timer, rewards, how to walk there and back, notes, and which mobs the 3kdb bots kill there. On its own it shows the area you're standing in, with a reminder that `adata help` lists everything.

- `adata <name>` finds areas by name. One match shows its card, more show a list. `adata section z` shows Section Z. The area key that `go` uses works too, like `adata lastchancetruckstop`.
- `adata <size>` or `adata class <size>` lists areas whose mobs span that class. Sizes can be `1m`, `1.5m`, `620k`, `2b` or a plain `1000000`. `class 1m-5m` takes a range.
- `adata realm <realm>` lists one realm: chaos, fantasy, science, pinnacle or newbieland. A few letters will do, like `realm sci`.
- `adata align <word>` lists areas by alignment: `good`, `evil` or `neutral`. An area without one of its own goes by what most of its known mobs are.
- `adata mob good`, `adata mob evil` and `adata mob neutral` list the mobs themselves with their class and area, biggest first. Add a class, area, realm or part of a name to narrow it down: `adata mob evil 100k+`, `adata mob good 5k-20k`, `adata mob evil chaos`. Only mobs whose alignment was seen in game are in it. An area's card shows how many of each it has.
- `adata creator <name>` (or `by <name>`) lists the areas one wizard made.
- `adata mobinfo` shows how the mobs of the area you're in fight and what they carry. `adata mobinfo <area>` shows another area and `adata mobinfo <mob>` one mob. Not all of it was checked in game yet.
- `adata mob <name>` lists areas where the 3kdb bots kill that mob, and areas with no bot where that mob was found while walking them. adata shows them as `bot mobs` or `mobs`. Not every mob in the game is known. A size in place of a name, like `adata mob 15k`, lists the areas whose mobs span that class, the same as `adata class 15k`.
- `adata reward <text>` matches rewards, like `quest`, `stat boost` or `coins`.
- `adata find <text>` searches every field: notes, rewards, directions and mobs.
- `adata dungeons` lists areas that scale, and `adata bots` lists areas that have a 3kdb bot.
- `adata roaming` lists the areas whose way in moves around (the TV, the fairy and the bingo ball in Chaos, the cottage on stilts in Fantasy): what to look for, what to do with it, the `go` name and whether a bot runs there. Add a realm or any word, like `adata roaming fantasy`. `botlist roaming` lists the bots for them.
- `adata rides` lists every shuttle, boat, elevator and slow door the map can take: the room it leaves from, what to type, and where it goes. Add words to see fewer, like `adata rides mars`, `adata rides fantasy ferry` or `adata rides elevator`.
- `adata thief` lists the areas with a mob that steals, and who it is.
- `adata nobot` lists the areas that have no 3kdb bot.
- `adata unknown` lists the areas where 3kdb is missing something, and what. `adata unknown class` (or `directions`, `align`, `creator`, `mobs`) lists just those, and `adata unknown parts` the areas with a spot nobody has solved yet.
- A realm typed in full goes with any of these, like `adata fantasy 100k` or `adata chaos nobot`.
- `adata all` lists every area.
- `adata realms` shows the realms and how many areas each has, plus the bots that search a whole realm (like `findtv` in Chaos and `findevent` in Fantasy). `adata realm <realm>` lists those bots under its areas too.

Areas and mobs whose bot round was counted also have what they gave. Coins depend on your fleecing mskill, so each area says what level it was counted with (the Flc column in the lists). Less fleecing gives fewer.

- `adata coins` lists the areas with coins for one full bot round, most first, with the total. `adata coins 10k` shows 10k and up. `adata area coins` is the same list.
- `adata items` lists the areas whose mobs drop items to donate or sell, and how many.
- `adata bags` lists the bags you can get, how many daggers each holds and where they come from. It is the same list as `idata bags`.
- `adata mob coins` lists mobs by coins per kill. A `?` means nobody has counted that mob's coins yet. `adata mob coins 1k` shows 1k and up.
- `adata kills` lists the mobs of the area you're in with their class, coins and bonus eternal gxp. `adata kills <area or mob>` looks one up, and `adata kills 100k+`, `adata kills 50k-120k` or `adata kills 100k` (a tenth either way) go by class.
- `adata bonus` lists the mobs that gave bonus eternal gxp, with the total. The bonus is about 100 extra gxp on some kills of mobs over 100k class, not on every kill. The Bonus column adds up every kill counted so far, so 500 means five kills of that mob paid it, not 500 from one. In scaling dungeons it adds up every scaler that was run, so it does not show which scaler paid, and a high scaler does not mean you get the bonus. `ddata bonus` shows what each scaler paid.

Filters can be mixed, and an area has to match them all. A filter's text runs until the next filter word:

```text
adata realm chaos class 2m align evil
adata dungeons realm fantasy class 10m
adata mob clone soldier realm science
```

A name with no match tries mob names next, then any text, so `adata groma` finds Section Z. In a list, `bot` at the end of a line means a 3kdb bot runs there.

Every area is also in [areas.md](areas.md), to read outside the game, and general facts and tips are in [facts.md](facts.md). It lists them by realm, and each area has its own page in `docs/areas/`.

`arealist` shows the game's area list in narrow columns: the area, its realm (Several for areas in more than one), its `go` speedrun, whether a bot runs there (`yes` or `no`, `botlist` names them), whether `adata` has it (`yes`, or `no dirs` when it has no walk there and back), and whether `qdata` has a quest there and `ddata` has it as a dungeon (`yes` or `no`). A `-` means none. The list scrolls, so the bottom repeats the column names between two lines of `=`, says what each one means and counts the areas with each. Areas the game lists under another name than the map (Serinth 2.0 is Serinth: The 2nd Dimension on the map) still match, and an area with more than one version (The Tree of Life, Catacombs) shows the bots of every version. `arealist <word>` shows the game's card for one area with a `3kdb` line that also counts its rooms on the map. Filters pick rows from the whole list: a realm (`chaos`, `fantasy`, `science`, `pinnacle`, `newbieland`) or a column (`go`, `bot`, `adata`, `dirs`, `qdata`, `ddata`, or `nogo`, `nobot` and the rest for the ones without). A few letters are enough when no other filter starts the same way (`ch`, `sci`, `qd`). Mix them, and add words that must be in the area's name: `arealist ch nobot`, `arealist fan qdata`, `arealist sci castle`. With filters the bottom says how many areas were shown and counts the columns for those, and only the table shows, none of the game's own header or wrapped lines. The game's own options (`of:<realm>`, `by:<name>`, `-fixed`, `-unfixed`, see `help arealist`) go to the game as they are, and its answer shows with nothing from 3kdb added.

`toggle arealist` turns all of this off, so `arealist` shows only the game's own list. It's on by default.

### Look up a quest

`qdata` shows how to solve a quest, step by step: the commands to type, what the game says back and which mobs you'll fight. The numbers are the same as the game's `questlist`, and a line under `questlist` reminds you of `qdata`. On its own it shows the quests, marbles and scavenger hunt items in the area you're standing in. `qdata help` lists everything.

- `qdata <number>` shows one quest, like `qdata 2` for BBN Planet.
- `qdata <name>` finds quests by name. One match shows it, more show a list.
- `qdata list` lists every quest with its level, quest points and realm, like `questlist` does. A `*` after the name means newbies can do it too. Quests the site has no walkthrough for yet, and ones taken out of the game, say so.
- `qdata realm <realm>` lists one realm's quests, plus the ones that run across every realm. A few letters will do, like `realm sci`.
- `qdata level <level>` lists the quests made for that level or lower.
- `qdata newbie` lists the quests newbies can do.
- `qdata todo` lists the quests you still need and `qdata done` the ones you have solved, with a realm after it for just that realm. Type the game's `questlist` once first, 3kdb remembers it for your character (in `logs/<character>/quests.tin`).
- `qdata unknown` lists the quests with no walkthrough yet.
- `qdata marbles` shows the marble quest and every marble it knows. `qdata marbles <name>` shows one marble, by its color or by its area, like `qdata marbles agate` or `qdata marbles jaffa`.
- `qdata marbles todo` lists the marbles you still need: the ones with walkthroughs and where they are, the ones the site only knows by name, and areas the site says hold a marble it has no walkthrough for. `qdata marbles done` lists the ones you've returned.
- `qdata hunt <item>` shows one scavenger hunt item.
- `qdata find <text>` searches every walkthrough, like `qdata find jabberwocky`.

A name that isn't a quest tries marbles and hunt items next, then every walkthrough, so `qdata agate` shows the agate marble. Commands to type are white, game text is grey and mobs are red. The `adata` card for an area also lists its quests.

The game's `marbles` command lists only the marbles you've returned. When you type it, 3kdb remembers that list for your character (in `logs/<character>/marbles.tin`) and says how many marbles with walkthroughs you still need. After that, `qdata marbles` shows the ones you've returned in green, and a single marble says whether you've returned it. Type `marbles` again after handing more in. When Lena counts a marble you return, 3kdb fetches the list again by itself.

`getmarble <name>` walks to a marble from anywhere, like `go`, and once there sends what gets it, like `getmarble indigo` searching the box in the Mastermind room. When a key or a kill is needed on the way, it says so first. Some marbles take more than one stop, like a key from a mob in one room for a door in another. Then it says what it is waiting for, and goes on by itself when that line comes. `getmarble` on its own lists the marbles it knows. The full steps of each are still in `qdata marbles <name>`.

Every quest is also in [quests.md](quests.md), to read or search outside the game. Each quest has its own page in `docs/quests/`, and each marble and scavenger hunt item its own page in `docs/quests/marbles/` and `docs/quests/scavengerhunt/`, named like the game's files in `common/quests/info/`.

### Look up artifacts and world drops

`artdata` lists every guild artifact, grouped by guild, with what it does and any notes. `wddata` does the same for world drops. A word after either one keeps only the rows that have it somewhere, so `artdata necro` shows the necromancer ones and `wddata regen` the drops that give regen. `artdata help` and `wddata help` explain them. The details come from [wemudtogether.com](https://wemudtogether.com/artifacts-and-world-drops/), plus the items 3kdb watches for that the site doesn't list, marked with a note.

`idata` looks up items in 3kdb's own item data: about 4,400 weapons, armour, bags, light sources, potions, wands, scrolls, books, food, keys, quest items and more. `idata` on its own lists the first items in a table and `idata all` every one (number, name, kind, slot, WC for weapons or AC for armour, area, and a * for items examined in game), with the commands at the bottom. `idata <words>` lists the items whose name, area, mob or note has all the words, and shows the full card when only one fits. A slot word lists that slot (`idata boots`, and `sword` or `axe` takes the two handed ones too) and can go with other words (`idata ring cha`). `idata kills 100k` lists what drops from mobs of 100k class and up, biggest first (a range like `idata kills 50k-120k` works too), and `idata kills halo` what drops in one area or from one mob. `idata random` lists the identified items that are random drops, the ones that only show as a plain sword or ring until they are identified, and which area drops the most of those. Add a kind or words, like `idata random swords` or `idata random sword +2`. `idata <number>` shows that row of the last list. The card shows which slot the item takes (Light body for a cloak, Wielded for a weapon), an `equip` row that says to wear or wield it and which weapon skill it uses, resists spelled out (or damage for weapons) by type, the WC (weapons) or AC (armour), binding, the mob class, the area and mob, and how to get there: the area's `go` speedrun and the walk from the portal and back when 3kdb has data for that area. Items examined in game also show the wc and resists from the game, level, legendary, bound, condition, weight, set, special, the whole examine text, how often each was looted and the mob, area and room it came from. Items that had to be identified also show the name they had before identify. A word in braces in the game's name, like `{unyielding}`, is the same as the list's `(unyielding)`. A few items the game names differently from the list (Balangool gear with a Bright Orange Aura is the list's scaler 150 set) show the list's card. A card with a `checked` row is an item nobody has held yet since it was added, so its details can be out of date. `idata items` lists the potions, wands, scrolls and other things you don't wear, and `idata potions`, `idata scrolls`, `idata wands`, `idata books` and `idata food` list one kind. `idata heavy body` lists the armour that goes on the heavy body. Unknown is a real slot in the game's eq list, while Misc holds everything that fits no other kind. `idata help` explains it.

Every item is also in [items.md](items.md), to read or search outside the game. Each area has its own page in `docs/items/`, with random drops and items whose area isn't known on two pages of their own.

`idata wc 100` lists the weapons with WC 100 and up, and `idata ac 50` the armour with AC 50 and up, lowest first. A range works too (`idata wc 50-100`), and so do slots, words and realms with them: `idata sword wc 100`, `idata fantasy ring ac 10`. `idata wc` or `idata ac` with no number starts with the highest. The number is the one in the WC/AC column, all damage or resist types added up.

Long lists in `idata`, `adata`, `botlist` and `speedruns` stop after 100 rows, so they come up fast. The line at the bottom says how many there are in all, and `all` at the end of the same search shows every row: `idata all`, `idata sword all`, `idata fantasy all`, `adata bonus all`, `adata mob coins all`, `botlist all`, `speedruns fantasy all`. In `idata` the number of a row that wasn't shown still opens its card.

`idata cards` lists the items somebody has examined in game and `idata nocards` the ones nobody has. `idata unknown` lists the items with no area, mob or stats, and `idata unknown area` (or `mob`, `stats`) just one of those. A realm name keeps the items from that realm and `thief` the ones from areas with a mob that steals. All of them mix with a kind, a slot or words, like `idata fantasy nocards swords`.

`idata bop` lists what binds to you when you pick it up, `idata boe` what binds when you wear or wield it, and `idata legendary` the legendary items, which you can own only one of each. They work together with slots, words and realms (`idata legendary rings`, `idata boe fantasy`), and an item's card has a bind row.

`idata food`, `idata drink` and `idata alcohol` list what can be eaten or drunk and where it comes from. Realms and words work with them (`idata fantasy food`).

Three letters of a keyword are enough in `idata`, `adata`, `qdata` and `ddata`, as in `botlist` and `speedruns`: `idata alc`, `idata hel` (helmets), `idata fan swo` (swords from Fantasy), `adata unk dir`, `qdata mar tod`. A line above the list says how each short word was read. Words after `mob`, `find` or `by` are names, so they stay as you typed them.

`idata keys` lists the keys and passcards known so far, with the door or chest each one opens and where it comes from. Two areas can have a key with the same name (a steel key opens doors in three), and then one entry shows a line for each. Words keep only some of them (`idata keys serinth`), and a key's own card shows the same lines.

The Rod of Lordly Might changes its name with its damage type (PsiMace, GlacialAxe, DragonBlade and so on). `idata psimace` says it is the Rod and which rune makes it, and the Rod's own card lists every form.

### Compare your Rings of Hearts

A Ring of Hearts adds +1 or +2 to three mudwide skills (the ones `mskills` shows), but the game only names the skills, not how much you get. `rohscan` tries on each one you carry for a moment and shows them all in one list at the end, with the numbers. The ring you wore goes back on, and your other rings are left alone.

1. Pick what you're after with `rohwant`, the most wanted first, like `rohwant fleecing, crit`. Part of a name is enough. `rohscan skills` lists the names.
2. Pick what you never want with `rohavoid`, like `rohavoid metabolism`. A ring with one of those is never the best one.
3. Type `rohscan`. Skills you want are green, skills you avoid are red, and the best ring is marked.
4. Type `rohwear best` to put it on, or `rohwear 2` for another.

Both lists are saved with your character. `rohwant add reflex`, `rohwant remove reflex` and `rohwant clear` change them, and `rohavoid` takes the same words.

Rings in a storage box count too. Stand in the room with the box and type `rohscan box`. The rings come out, get scanned with your own and go back in. They show as box 1, box 2 and so on. `rohget 2` takes box 2 out for you, and `rohwear best` gets the best one out by itself. If you can't carry them all, it scans the ones you can.

`rohscan look` is quicker and only names the skills. `rohscan last` shows the list again, and `rohscan stop` ends a scan and puts everything back. It won't start in a fight or while a bot is running.

`skillscan` lists the mudwide skills you have points in, `skillscan all` every one, and `skillscan crit` those with that word in the name.

### Update the map

You only need these if you're adding to the map. `maphelp` lists them all.

- `mapon` / `mapoff` turns live mapping on or off.
- `mapexplore <area>` walks and maps every unvisited room in an area. `mapexplore stop` stops it.
- `mapname <name>` renames this room.
- `mapnote <note>` adds a note to this room.
- `maplm <label>` makes a landmark label for this room.
- `mapUndo` undoes your last map edit.
- `mapbackup` saves a dated backup of the map.
- `mapsave` / `mapload` saves or loads the shared map file.

The map file is part of the project, so saving changes to it can cause a [merge conflict](github.md#part-9-merge-conflicts) when you update. Make a backup first.

[Back to top](#3kdb-manual)

---

## Bots

A bot walks an area and fights for you. **You must stay at your computer and pay attention while it runs.** See [Game rules you must know](#game-rules-you-must-know).

### Start a bot

See all of them:

```text
botlist
```

The list is long, so you can filter it the same way as `speedruns`. The filters and the total are at the bottom of the list too.

- By type: `dungeon` (the start room is in a dungeon), `loop` (the bot starts over by itself when it's done) or `here` (the start room is in the area you're in).
- By realm: `chaos`, `fantasy`, `science`, `pinnacle` or `newbieland`. The realm comes from the area the map has for the bot's start room.
- By any word from a bot's name or description (`botlist tree` finds the Tree of Life and Treehouse bots).

The first few letters of a filter are enough (`ch`, `fan`, `sci`, `dun`, `lo`), as long as no other filter starts the same way. You can mix them, and any word that isn't a filter is searched for:

```text
botlist dungeon
botlist fan dun
botlist ch tree
```

A bot with "(Warning: mobs steal items)" behind its name goes where mobs rob you. `adata` starts those areas with a THIEF note that says who does it.

Before you start, check your map is right with `findhere`. Some bots are much too dangerous for new characters. Read the area's name, and check you're strong enough for it.

**Walk to the start and begin automatically** with `+` and the bot's name:

```text
+turkeys
```

**Check first and ask** with `-` and the bot's name:

```text
-turkeys
```

If you're not in the right room, you get three choices for 5 seconds:

- **1:** you're in the wrong room, so run there
- **2:** you're in the right room, but the map needs moving
- **3:** run the bot anyway

The map can't walk into the Chaos Sewers. If you start `+sewers` from outside, or the cycler gets to it, it takes you in through the bowl to its start room first, then starts by itself.

Every movie in the Chaos Cinemaplex (Hotel Transylvania, Anchorman, Pulp Fiction and the two upstairs) has an usher who wants a ticket for it. Any walk in (`go hotel`, `go anchorman`, `+hoteltrans`, `+anchorman`, the cycler, or a walk back after a trip) stops at the usher, steps back to the booth and buys that movie's ticket for 75 coins (`buy 5` for Hotel Transylvania, `buy 4` for Anchorman), then goes in and carries on. With no coins on you it gets 75 from the bank first. The game never sells you a second ticket for the same movie, so this costs nothing when you already have one.

Carnegie Hall 1.0 and 2.0 share one door, and with a Carnegie Hall Ticket on you it leads to 2.0. Only the scruffy looking man who wanders the streets out front sells one. `go carnegiehall20`, `+carnegie2` and `+carnegie-celeb` look for him, follow him when he walks off, buy the ticket (carry a few thousand coins) and go in. The ticket isn't used up, so a walk or a bot to 1.0 throws it away first. Typing `enter` yourself never touches it.

Bots that loop start their path again by themselves when they reach the end. If the path ends somewhere else than it started, the bot walks back to its start room first. A bot that leaves its area for good at the end, like `alphateam1`, finishes instead, or goes on to the next bot in a cycle. They take one step per room, the same as the first time round, so they stop for the first mob after the loop, and a slip in the sewers can't send them the wrong way.

The Section Z bots can start from anywhere. `+sectionz` and `+sectionz-fast` press start. `+sectionz-20` and `+sectionz-40` read your continues and code with `tagcheck` and run `set20` or `set40` for you, which uses a continue, but only when you have no paused game. With no continues left the bot stops (or the cycler moves on). If you stop a Section Z bot partway, starting it again carries on from the room you're in, as long as that room is on the bot's path. From outside the game it always tries `unpause game` first: a paused game is never used up, it stays until your next `pause game`, even after `ld`, a winch, dying, or running other bots. If that room is on the path it carries on from there, otherwise `+sectionz-20` and `+sectionz-40` stop and tell you, instead of spending a continue. Inside the game, off the path, they also stop and tell you: walk back onto the path, or `pause game` and `set20`/`set40` to start over. A stop, a death or a winch while the bot is still getting in stops it before any continue is used. After Brain the Section Z bots pick up the barrier shield (`toggle bop_gear`), visit the Developer, and finish in the arcade, so they work in a bot cycle. With `toggle sz_dev` off they skip the Developer, `pause game` out to the arcade and finish there.

`+findevent` walks Fantasy looking for the Kayos Wars event portal and stops at it, `+findevent2` also plunges in and runs the kayos stepper. When the portal shows up the bot stops and looks, and if the walk had already carried it past, it steps back the way it came one room at a time until it is in the portal's room. A walk with no portal on it (the portal only opens once the event has stabilized) starts again after 20 seconds, up to 5 walks. The kayos stepper ends out at the portal after the ship's briefcase, shows `bot_report` and finishes like any bot, so the next one in a bot cycle starts from there.

The Ant Hole centipedes have three bots, run in this order. `+pedes` walks to the 12 primal centipedes around the hub. Each one either tears a rift and leaves for a while or explodes, and the bot picks up anything left on the ground and walks on. Each one also has a thread barring the hub's ways up and down, so while any is alive you can't leave the hub level on foot (port out). Back at the hub the bot walks the loop again while a thread is left, up to 3 times. `+big_pedes` fights the big centipedes on the level below (they grow over a boot). `+swarms` goes down from the hub, kills Scythius and his two spawn, walks the whole level below (294 rooms) and fights the Hellswarms, Hellwasps, Swarms and Toxylia where it meets them, waits in the last room until nothing has come in for 10 seconds, then runs back to the hub and finishes. If a centipede came back meanwhile and bars the way out, the bot stays paused there and says which one. If a thread still bars the hub's down, it finishes without going down.

The treehouse ring bots (`+treehouse-blue`, red, green, white, purple) chop the tree with an axe. If you carry none, the bot first buys one at the Pinnacle Smithy (240 coins), keeps it and walks back.

### Control a running bot

- `.pause` pauses it.
- `.unpause` unpauses it.
- `.resume` returns to the room where you paused, then carries on after 10 seconds.
- `..` tells it to walk, if it has stopped and you don't know why.
- `.skip` leaves this room's mob alone and moves on.
- `.stop` stops and ends the bot.

### Check on a bot

- `bot_report` shows progress and what it has picked up.
- `3kdb` shares the bot's status on party chat.
- `caption_view bot` shows the bot tab on the data panel.

A running bot sorts some things out by itself:

- After its last step it still looks at that room and kills what is on its list there before it finishes.
- Paralyzed (the ooze in the Tomb of Rutha-Al), it waits until you can move again and then goes on.
- Some mobs get other names around Christmas, like the cubes and jellies in the Westersea sewer. The bots know both names, from `common/bot/holiday_names.tin`.
- When the mob it went for wanders off before the hit lands, the bot moves on as soon as the last fight is over.
- When a mob doesn't answer to its word three times in a row, the bot tries the other words of its name. If none works it leaves that mob out for the rest of the run.
- Put to sleep (the sandman in Taslen) or on the Vilanthia swim, the bot and your heartbeat send nothing until the game takes commands again.

### Bot settings

- `playercheck` turns the check for other players on or off.
- `autocollect` turns picking up items on or off. It only picks up items on the grab list in `common/itemlist.tin`, and never bags or the black stone from the Chaos Sewers.
- `whitelist` shows your VIP list, the players `playercheck` ignores. `whitelist+ <name>` adds one, `whitelist- <name>` removes one, and `whitelist-party` adds your party.

### Run several areas in a row

This is the bot cycler:

- `bcy+ <bot>` adds a bot to the list, such as `bcy+ smurfs`.
- `bcy- <bot>` removes one.
- `bcy` shows the next 30 bots, how many are left in the cycle and how long the next bot waits after one ends. `bcy all` lists every one.
- `bcy delay <seconds>` sets that wait, 8 seconds by default and 3 at the lowest. It is saved. `bcy delay default` puts it back to 8.
- `bcy loop on` makes the bots the cycle starts repeat their lap until one finds nothing to kill, even a bot that normally does one lap. `bcy loop off` gives each bot one lap. `bcy loop default` goes back to each bot's own setting. It is saved and counts from the next bot the cycle starts. Dungeon bots still do one lap with `on`, and a bot you start by hand keeps its own setting.
- `bcy loop <bot> <laps>` gives one bot its own number of laps, from 1 to 99, and wins over the setting for the rest. With `bcy loop off` and `bcy loop sewers 3` the sewers bot does 3 laps and every other bot 1. A lap that finds nothing to kill is always the last one. `on` and `off` work in place of the number, and `bcy loop sewers default` takes it off again. `bcy` shows the laps of every bot in a column on the right.
- `botclear` clears it.
- `nextarea` starts the next area.

### Add your own steps

The easiest way is [mob kill actions](#mob-kill-actions), a list of commands that fire when you start a fight, including when a bot starts one. Use `mka+` to add one.

For anything else, your character's `config.tin` can run commands before a bot starts or before each fight. See [Bot hooks](#bot-hooks).

### Rastafan Hell

Hell's Swirling Mists, through the Portal of Evil, is a stack of dark rooms whose exits are words like `yonder` and `thisway`. The words point a different way every Wednesday, by the mud's clock (`time`). 3kdb works them out as you walk, and saves them in `vars/boot.tin` so all your characters can use them.

- `+hell` starts the stepper from outside. It walks to the Portal of Evil, goes in, fights every devil on planes 1 to 4, then walks plane 5 to the mountain room and stops. `hellbot` starts it from inside the mists.
- `+hell2` does the same clear, then takes the way out: down the mountain past the Devil Guards, `disbelieve` until the mountain fades, past the Blood Beast and through the two portals. It starts and finishes at the Portal of Evil, so it can go in a bot cycle.
- The Drow Temple guards at the temple junction block the way to the Portal of Evil, so `+hell`, `+hell2` and `go hell` walk the temple one step at a time and kill the guards first. The bot only starts once the walk reaches the portal.
- Walks out from the mountain (`go` or a walk back) step through that same way out, killing the Devil Guards and the Blood Beast when they block and sending `disbelieve` again until it works.
- `hnext` takes one step toward the mountain, if you'd rather walk yourself.
- Inside the mists, `n`, `e`, `s`, `w`, `u` and `d` move by this week's words. `u`, `n` and `e` head down toward the mountain. They go back to normal as soon as you're in a room outside the mists, and `hellclear` does it straight away.
- `hell` shows the plane you're on and this week's words, and `hell-help` lists every command.
- The map follows you, and `findhere` and `findhere-auto` work there once the week's words are known.

Past the sign room on plane 4, monsters won't let you leave a fight. You can't quit, teleport or run. In the mountain room, type `scale mountain` to climb.

Past the mountain, `go barrakith` walks to the 8th plane and `go taramin` to the 9th, from anywhere, and `go hell` walks back out to the Portal of Evil. They step room by room and kill whatever blocks the way. The ferry on the way to Taramin needs the Death Shroud: the walk puts it on, rings the bell, boards, and takes it off again after the ride back. Without it the walk stops at the ferry and says so. `go deathshroud` walks to Adam in Heaven, who has it. If you have no key for the golden gates there, it gets one from the Saint first.

Hell keeps your soul, so `port` can't get you out and says so instead of trying. Leave with `go hell`.

### Serinth 1.0, 2.0 and the Lucanus set

The Lucanus set is 11 pieces dropped by 10 bosses in Serinth: The 2nd Dimension (the Skeletal Warrior Lord drops two). A boss can drop its piece even when `examine` doesn't show it, so it is always worth the kill. Sometimes `examine` does show it ("Byrontic is carrying: The Amulet of Lucanus"), and that can change from one minute to the next.

- `luc` checks your inventory and shows each piece, its boss, and whether it is wanted, carried or had. It works without the bot too, for players who walk to the bosses themselves.
- `+lucanus` goes after the wanted pieces only, from anywhere. It walks to the nearest boss that hasn't been killed lately, fights nothing on the way but the mobs that block it, kills the boss and takes its piece. Then it kills the other mobs in the boss's room (like the Warlord's skeletal warriors) before it walks on. What it has is kept between runs (and across a game reboot), so stopping and starting carries on where it left off. `luc reset` wants every piece again, to run the whole set again.
- `luc next` makes the bot leave the boss it's on and go to the next one. It comes back to that boss after the others. `luc skip <piece>` takes a piece off the wanted list (`luc` shows it SKIPPED and the bot leaves its boss alone), `luc have <piece>` marks one you already have some other way (shown HAVE), and `luc get <piece>` adds it back. Both take `all` too. `luc farm` (on or off, saved) has the bot go after every boss, the pieces you have included, for more copies. While it's on, `luc skip` takes nothing off. The bot never sits and waits for a boss to come back: it goes round the wanted bosses in turn, the one it saw longest ago first, and fights each one that is back. After a whole round with none of them there, or once every piece is had, it walks back to the tear (the Serinth 2.0 entrance) and finishes there. `luc help` lists them all.
- Another player who was at a boss first owns it: the bot backs off, counts that boss as visited for the round, and comes back to it last in the next round. The Keyloncia castle (Syrena) has two doors with guards: with a player at one, both bots go round and in by the other, and with players at both, they leave the castle for later (`+serinth2` skips it). A blocker that keeps you in its room (Sopem's skeletal warriors) is killed to get free, without any corpse actions for it. A blocker in the way with a player who got there first is fought alongside that player so the way opens sooner, with corpse actions off in that room, and the walk carries on once it dies. Each blocker fight prints a line saying why.
- When a Lucanus boss dies in Serinth 2.0, with a bot running or not, every piece it drops that you don't have yet is picked up and kept before any corpse action, the skipped ones included, and never worn (they bind when worn). A piece you already carry or wear is never touched, so your copy is safe. The new copy is left to your own corpse actions. A second copy pops (is lost) once you have it, even smuggled. To do something more with a fresh drop, set `luc_fresh_do` in your own character files to a command. It runs once for each piece that just left a Lucanus boss's corpse, with the piece's word and 1 (on you) or 0 (a corpse action bagged it). It never runs for a worn piece, a second copy, or a piece you take back out of a bag or smuggle. With `#var ser_rune_keep 1` the Runesword's ancient runes (Brytex, Koricu) and The Legendary Runesword (Sholitia) are taken out of the corpse and kept before any corpse action too (during the `+serinth2` and `+lucanus` bots). Set `ser_rune_do` in your own character files to a command to do more with one, it runs with `rune` or `sword` after it once the piece is kept.
- The greaves have a power of their own, like the ring and the amulet: `examine slot` and `examine switch` find it, `flip switch` uses it. With too few pieces of the set worn it does nothing ("the greaves need more energy than any single artifact could harness"), and 5 pieces are too few.
- Byrontic throws you across Dragon Isle. The bot walks back, waits a few seconds in the inner cave below his lair, then goes back in and fights on. Durantalist vanishes in smoke now and then: the bot waits in his room and fights him again when he's back. He robs you while he's there, and it all comes back on his corpse. The Sunset Pygmy in the Toric forest robs you too, when you fight it: its dark power takes the keeps off what you carry and steals one thing, which comes back on its corpse. It never attacks and only robs once fought, so `+serinth2` and `+lucanus` leave it alone and walking past it is safe.
- `.pause` works anywhere, at a boss too. A throw, a kill or a vanish doesn't start the bot again. The fight you're in carries on and its pieces are still taken, but the bot stays where it is until you type `..`. After a throw, `..` walks back first.
- `+serinth2` walks every room of the area from the tear and back and fights every mob, bosses included. Started again inside the area (after a lost connection or a death), it walks back to where it stopped and carries on. Start it at the tear, or from outside the area, for a new lap. The Lucanus pieces it finds are kept the same way, wanted or not. The wanted list (`luc get`, `luc skip`, `luc farm`) only steers `+lucanus`: changed during `+serinth2`, `luc` says so and saves it for the next `+lucanus` run. Byrontics moved out of his lair are fought where they are, and after a throw the bot walks back to the room you were thrown from (a rest first, if one is due). Hurinteon's door needs his silver key: when the door says you don't have it, the bot gets it from the loose board a floor below and tries again, and with no key there either it skips his workroom. With more than one of a boss in the room and its piece still wanted, both bots examine each one first and attack the one that shows the piece (a `LUCANUS:` line says what it's doing). Not everyone sees what a boss carries, and the bots still kill them all, so this only gets the piece sooner.
- `+serinth` is the Serinth 1.0 bot. It starts where the ferry lands and fights every mob of the main land, Sopem and the Raric vortex tower, then takes the time travelers at the Port of Porih to Devil's Isle and Dragon Isle and back. Like `+serinth2` it fetches Hurinteon's key only when his door refuses, keeps pushing through the energy field on Devil's Isle, and picks up where it stopped when started again inside the area. A fall on the rubble of Desaren's stairs skips the rest of the stairs.
- Sopem: `go sopem` (Serinth 2.0) and `go sopem1` (Serinth 1.0) walk in and sleep on the altar. When you wake, the long spike in the east wall is searched for and pushed by itself, and the floor drops you into the Foul smelling room. `go lord` and `go dorth` walk Sopem one room at a time and kill the skeletal warriors that block the way.

[Back to top](#3kdb-manual)

---

## Deadman timer

The deadman is your safety switch. **It's 15 minutes by default.** If you don't type anything for that long, it pauses your bot and runs any actions you've set up. Typing anything resets the countdown. You can see the time left on the status bar.

Keep it at 15 minutes while you run bots, so that a bot can't carry on for long if you've walked away. Don't try to get around it. See [Game rules you must know](#game-rules-you-must-know).

**Commands:**

- `deadman` shows the full help.
- `deadman <minutes>` sets the timer. To put it back to the default:
  ```text
  deadman 15
  ```
- `deadman off` turns it off, and `deadman on` turns it back on with your saved minutes. The status bar shows `OFF` while it's off.
- `deadman-list` shows the extra actions you can add.
- `deadman+ <name>` adds an action, such as `deadman+ ping`.
- `deadman- <name>` removes an action.
- `deadman-clear` removes them all.

> **Warning:** with the deadman off, nothing pauses your bot or scripts if you walk away. You're still responsible for everything your character does, so only turn it off when you're sitting at the computer, and turn it back on before you leave.

The timer and your actions are saved as soon as you change them, so they're still there the next time you log in.

To run your own commands when it fires, see [The deadman alias](#the-deadman-alias).

[Back to top](#3kdb-manual)

---

## Fighting

### Strategies

Strategies are guild attacks and tricks that 3kdb uses for you in combat. What's available depends on your guild.

- `strategies` shows which are active and which aren't.
- `strategy-list` lists them with descriptions.
- `strategy <name>` turns one on or off.
- `strategy-clear` turns them all off.

Your strategies, mob kill actions and corpse actions are saved for each guild, so `gswap` puts back the ones you used there (see [Guilds](#guilds)).

#### Every strategy

`strategy-list` only shows the ones for your guild. These are all of them. The ones under **Every guild** work for anyone, but most need the item, power or perk they use.

**Every guild:**

- `lucanus`: Automatically uses amulet and ring (push symbol, push diamond) early in each fight. Their pushes need more of the set worn to work
- `epowers`: Automatically use fry, shred, ewell. Fry hits every mob in the room, so `#var fry_hold {Byrontic}` (mob name starts, `|` between them) skips it while more than one of those is in the room.
- `quicken`: Use eternal quicken when it is ready in combat
- `rolm`: Automatically use owl & raven runes
- `rolm1`: ROLM Auto-Use Runes + Offhand Weapon
- `bplate`: Blood Plate: Automatically feed
- `tickler`: Bot: Leave mobs a round or two before they die
- `coffinDonate`: Bot: Donate Coffin When Full (after combat ends)
- `coffinSell`: Bot: Sell Coffin When Full (after combat ends)

**Marshal profession:**

- `rallycry-o`: RallyCry Offensive
- `rallycry-d`: RallyCry Defensive
- `rallycry-h`: RallyCry Healing
- `rallycry-s`: RallyCry Spirit

**Bard:**

- `hammer`: Hammer Smashed Face
- `rainbow`: Rainbow of Death
- `cloud`: Noxious Cloud
- `vortex`: Lightning Vortex
- `assault`: Martial Assault
- `cshot`: Called Shot
- `enrage`: Enrage
- `critic`: Caustic Critic
- `laugh`: Heartening Laugh
- `dharm`: Defensive Harmony when HP is low

**Breed:**

- `enhance`: Enhance

**Changeling:**

- `relinquish`: Relinquish at 33/66/99

**Cyborg:**

- `nano`: Use nano deconstructors

**Elemental:**

- `soulGems`: Trap the Soul: attempt to create soul gems when enemy is <4% health
- `blasts`: Before reset - create and give blasts to your current enemy
- `briefed_blasts`: Before reset - create and give blasts to your current enemy (briefed)
- `soulwave`: Soul wave - rejuvenate SP (Spirit & Time forms)
- `earthtap`: Earth tap - rejuvenate SP (Earth form)
- `thefourwinds`: The four winds - rejuvenate SP (Air form)
- `tidalwave`: Tidal wave - rejuvenate SP (Water form)
- `heatwave`: Heat wave - rejuvenate SP (Fire form)

**Fremen:**

- `agony`: Inflict pain (mind dmg)
- `stun`: Stun mobs with a poison pellet
- `voicehold`: Causes mob to stop fighting for a short time
- `voicefeeble`: Mind AC shred
- `spicebeer`: Drink spice beer
- `focus`: Concentrate your attacks on a single mob
- `suspend`: Pause bot and refocus your mind if vexed or worse
- `donate_water`: Donate Water When >100 corpses
- `donate_water1`: Donate Water When Coffin is Full
- `fai_water`: Fai Water When Coffin is Full

**Juggernaut:**

- `frenzy`: Before Reset: Use Frenzy
- `donateA`: Before Reset: Donate Airdrops
- `donateF`: Before Reset: Donate Frenzy
- `nukes`: Before Reset: Fire Nukes
- `mech_resummon`: Mech - Dismiss & resummon back into defend mode
- `enhance`: Enhance: If at max sps/stim but below max enhance, use an enhance
- `mechwarrior`: Switch from defend to assault (best used with mech_resummon strategy)
- `mechelectric`: Switch from default fire to electric (specifically designed for Aegis)

**Knight:**

- `second-wind`: Automatically use SecondWind
- `battlecry`: Automatically use Battlecry

**Mage:**

- `anchor`: Anchor Yourself During Combat
- `slow`: Slow Mob
- `atrophy`: Atrophy Mob (Nukes Special)
- `edrain`: Edrain Mob (Removes 1 lvl from Mob)
- `spelltap`: Spelltap Toggling
- `feeblemind`: Feeblemind (-int)
- `phantasmal`: Phantasmal Killer
- `phantasmal_mf`: Cast Monstrous Fortitude on Phantasmal
- `summon_haste`: Summoner: Haste Summons
- `summon_mf`: Summoner: Monstrous Fortitude
- `summon_tank`: Summoner: Summon Tanking
- `summon_cull`: Summoner: Cull Damaged Summons During MI
- `summon_select`: Summoner: Shoo unwanted summons
- `super_er`: Super: Explosive Release (-sat)
- `super_sub`: Super: Subjugate (-conc/rnd)
- `golem_defend`: Golem: Defend & Initiate Combat
- `golem_assist`: Golem: Assist
- `gstrength`: Giant Strength
- `no_ash`: No ASH Management
- `no_immersion`: Don't cast Mystic Immersion
- `sp_regen`: Pause the bot when SPs drop under 25% with no immersion, hmheal or eternal heal left, and resume it above 90%. With it off the bot never pauses for SPs.
- `mc_regen`: Pause the bot when mental cognition (MC) drops under 60, and resume it above 90. With it off the bot never pauses for MC. A character with their own numbers sets `mc_regen_at` and `mc_regen_to`, which the strategy list shows, in their character file (`chars/<name>/<name>.tin`) and uses them in their own heartbeat. Your spellbook is still studied out of combat either way
- `shoosummons`: Shoo summons away if room damage has caused you to attack them (summon tanking)
- `polymorph`: Polymorph other on your target while other mobs attack you, so they hit it instead. Nothing is cast with only one mob left attacking you, or when the ones attacking you have your target's name. A kill made by another mob still counts for corpsetrig and the bots. It is never cast in Murus Faralain (both versions), because the mobs it was cast on in 2.0 stopped fighting back and couldn't be killed. `pmo_need` (a regex of mob names) limits it to rooms with one of those mobs in it

Mages don't need to set their familiar's or golem's name in their character file. 3kdb learns the familiar's full name from its `<famlink>` lines (the familiar check's hidden `fcome` gets one about 20 seconds after login) and the golem's from `<name> (<type> Golem) assists <you> in the fight!`, and saves both with your other settings. The names mark your familiar with `[familiar]` in room lists and keep your golem and familiar out of the room's mob list. A name still set in a character file does no harm, the one the game shows replaces it. `toggle familiar_check` (on by default) also brings back a familiar a teleport or linkdeath left behind, see the toggle table.

With a familiar, the gem and golem materials come from `ffetch`. A failed fetch (the familiar is away) holds the next one until the familiar is back, or 10 minutes, and casts find familiar to bring it back. When it was a golem materials fetch, it goes out again as soon as the familiar is back. When the familiar says it doesn't have enough coins (a thief took them), no gem or materials fetch is tried again until a kill shows you have coins. With no familiar at all, `toggle shop_fetch` buys them at the guild shop during a bot instead, see the toggle table.

**Monk:**

- `palm`: Palm
- `pressure`: Pressure

**Necromancer:**

- `snare`: Vamp/Were: Snare
- `call`: Call Familiar
- `maim`: Were: Maim
- `scythe`: Reaper: Scythe
- `harvest`: Reaper: Grim Harvest
- `soulbind`: Reaper: Soulbind
- `blaze`: Reaper: Blaze
- `blaze_prime`: Reaper: Blaze Prime
- `rabies`: Were: Rabies
- `fury_prime`: Were: Fury Prime
- `fury`: Were: Fury
- `spirithowl`: Were: Spirithowl
- `bloodarc`: Lich: Bloodarc
- `bloodlet`: Vamp: Bloodlet
- `bloodfuse`: Vamp: Bloodfuse
- `rage`: Vamp: Rage
- `rage_prime`: Vamp: Rage Prime
- `illume`: Pure: Illume
- `skullfire`: Pure: Skullfire
- `corrode`: Pure: Corrode
- `psibleed`: Pure: Psibleed
- `shackle`: Pure: Shackle
- `diurnum`: Necro: Diurnum
- `nocturnum`: Necro: Nocturnum
- `iprime`: Invoke Prime
- `iprime1`: Invoke Prime MAXXXXX (requires any 2 of BGH, DM, or Assassin Proc'ing)
- `conjure`: Conjure Undead: Conjure and Nuke Them (Unholy Ground)
- `conjure1`: Conjure Undead: Conjure and Nuke Them (No Unholy Ground)
- `conjure2`: Conjure Undead: Conjure, Nuke, UA, Rapture (No Unholy Ground)
- `gemino`: Preserve Gemino Corpses
- `ug`: Unholy Ground
- `spark`: Lich: Spark
- `spark_prime`: Lich: Spark Prime

**Priest:**

- `bark`: Barkskin
- `haste`: Haste
- `pro`: Protection
- `vest`: Vestment
- `bene`: Beneficence
- `blade`: Blade Barrier
- `blessing`: Bless
- `poe`: Protection of Elements
- `power`: Protection of Power
- `invin`: Invincible

**Psicorps:**

- `bfuel`: Body Fuel
- `convert`: Convert
- `body_adj`: Body Adjustment
- `blur`: Blur
- `bear`: AA - Bear (+Con)
- `cat`: AA - Cat (+Dex)
- `owl`: AA - Owl (+Wis)
- `fox`: AA - Fox (+Cha)
- `bull`: AA - Bull (+Str)
- `eagle`: AA - Eagle (+Int)
- `rpain`: Recall Pain
- `ragony`: Recall Agony
- `demoralize`: Demoralize
- `bblast`: Brilliant Blast once per fight
- `fshroud`: Flaming Shroud, lasts Int/2 rounds
- `burst`: Burst
- `sever`: Sever the Tie

### Mob kill actions

These are commands to fire when you start a fight. `mka` runs your list, then attacks.

- `mka <mob>` runs your actions and attacks that mob. On its own, `mka` attacks the first mob it finds in the room.
- `mka-help` shows the help.
- `mka-all` shows the available actions.
- `mka-check` shows your current list.
- `mka+ <name>` adds an action, and `mka- <name>` removes one.
- `mka++ <name>` raises its priority, and `mka-- <name>` lowers it.
- `mka-on` / `mka-off` turns them on or off.
- `mka-clear` clears your list.

### Corpse actions

These run after a kill, such as looting or using the corpse. They have their own similar list.

- `corpsetrig-help` shows the help.
- `corpsetrig-all` shows your list and the available actions.
- `corpsetrig+ <name>` adds an action, and `corpsetrig- <name>` removes one.
- `corpsetrig++ <name>` raises its priority, and `corpsetrig-- <name>` lowers it.
- `corpsetrig-kb` switches between your killing blows only and all kills.
- `corpsetrig-on` / `corpsetrig-off` turns them on or off.
- `corpsetrig-clear` clears your list.

`delay`, `delay5` and `delay10` pause the bot and run the actions after them 2, 5 or 10 seconds later, then the bot walks on. You can use more than one. If a laggy connection makes the bot walk past mobs it should fight, a delay in your list gives the game time to catch up after a kill. Lag isn't the only reason a bot skips mobs, so check the mob is one the bot targets and your map is right too.

To loot without `getAll`, add `glance`, `delay` and `lootGrab` in that order. `lootGrab` only picks up items on the grab list in `common/itemlist.tin`, and never bags or the black stone from the Chaos Sewers, which grafts to your hand.

[Back to top](#3kdb-manual)

---

## Guilds

Each guild has its own commands, such as attacks, buffs and trackers. To see yours, use 3 or more letters of the guild's name:

```text
dblib bard
```

Guilds with health bars are set up by `setup_3kdb_hpbar`. Some guilds also have `maint`, which keeps chosen defenses up. Use `maint-help` to find out more. For mages, maint comes back on by itself after a linkdeath. After a reboot it stays off and says so, because your spells and contingencies are gone. Type `maint` then and it sets them up again, greater or normal, whichever you have.

**Changing guild:** swap in the game as normal, and 3kdb follows:

```text
gswap mage
```

It reloads its scripts once the game confirms, and remembers your guild for next login. You can only swap to a guild if you have the perk for it in the game. You can also pick a guild on the menu if you listed more than one.

Each guild keeps its own setup, so swapping back puts yours back:

- **Strategies, mob kill actions and corpse actions** are saved for each guild. After a swap you get the lists you last used in that guild. A guild you've never set up starts with only the entries that work for every guild.
- **Reflexes, ktrig, panic and repeat** are kept by the game for your character, not your guild, so they'd follow you into the new guild. Before swapping, 3kdb reads them (hidden) and saves them for the guild you're leaving. After the swap it clears them and sends the set it saved for the new guild. The first time you swap into a guild there's nothing saved yet, so 3kdb leaves them alone and tells you. Set them up by hand, and your next `gswap` saves them.

If 3kdb has no scripts for the guild you name, only the game swaps and 3kdb says so. `.gswap <guild>` reloads 3kdb for another guild without swapping in the game, which helps if the game swapped but 3kdb missed it.

**3kdb's guild folders:** adventurer, angel, bard, bladesinger, breed, changeling, cyborg, elemental, eternal, fremen, gentech, jedi, juggernaut, knight, knights-zorb, mage, monk, necromancer, priest, psicorps and sii.

**Eternal commands** are in their own group, so you can see them with `dblib eternal`.

[Back to top](#3kdb-manual)

---

## Trackers and reports

- `3kreport` is the kill report. Capitals don't matter, so `3kReport` works too. `3kreport 10` shows your last 10 kills, and `3kreport <mob>` filters by mob. `3kreport-clear` clears it. The bottom of the report says when it clears itself. At 1000 kills it clears itself and tells you, since a report that grows all session can get big enough to crash tt++. `toggle report_cap` turns that off.
- `dstats` is the damage report, and `dreset` resets it. It needs the numbers perk. DAMAGE TAKEN at the bottom shows how hard melee and each type of special hit you: average, total, best and hits.
- 3kdb checks for the numbers perk at each login, including coming back from linkdeath, by sending `numbers` and hiding the answer. If the game doesn't answer, it finds the perk from your first `You hit ... for N damage.` line instead. `toggle numbers` turns it off: 3kdb sends `numbers off` to the game and acts like you don't have the perk, so no `dstats`, and it aims at mobs by their short name. Turning it back on sends `numbers on`. Typing `numbers on` or `numbers off` yourself flips the toggle to match, and nothing you type is hidden. `numbers-info` shows where it's at.
- `defstats` is the defense report, and `defstats_reset` resets it. It shows the attacks on you (melee swings with the misses included, specials, and what you dodged or blocked with a shield), the specials by damage type, and what each of your defenses did. It counts the fight text, so it doesn't need the numbers perk. With the perk on, it also shows how hard melee and each type of special hit, and the five mobs with the hardest specials. Those are raw hits, before your guild and gear reduce them, so not the HP you lost. Hiding the `[DMG INC]` lines (gag group `combat_inumbers`) changes nothing here, they are still counted.
- `istats` is the item tracker, and `istats_reset` resets it. It counts what your special items do, like the hits of Isleth the Widowmaker and Zephyrak's Sword of Wrath.
- `rounds` is the combat round tracker. Turn it on with `toggle rounds`. It shows your rounds all time, this session, and how many each guild level took. It reads your guild level from `score`, and `recover` checks `score` by itself, for any guild. `rounds note <text>` adds your own line to the log, `rounds check` reads `score` again, and `rounds-help` explains it all. 3kdb also reads `score` (hidden) at every login and return from linkdeath, and typing `score` yourself always shows it. It keeps its own count, so nothing that clears `total_rounds` touches it. The count is saved every round to `logs/<your system username>/rounds/`, so a crash or linkdeath loses at most one round.
- `reset_xp` resets the XP tracker on the data panel.
- At each login, and coming back from linkdeath, 3kdb sends `i` (corpse, cooler and freezer counts), `score` (coins, guild level, the necro tier) and, 10 seconds later, `who2` (the players online list). The `i` and `score` are hidden, however much you carry, and the `who2` list shows. `toggle hide_login_inventory`, `toggle hide_login_score` and `toggle hide_login_who` pick which are hidden. `toggle login_inventory`, `toggle login_score` and `toggle login_who` stop one from being sent at all. With `login_inventory` off the cooler is still examined, and a freezer and its corpse count are remembered from last time. With `login_score` off coins show 0 until the next coins check, and the necro hpbar's `Cr[]` shows the next circle % until a `score`. With `login_who` off, players in a room are still spotted. The `profs` 3kdb sends at login to load your profession's scripts is hidden too (`toggle hide_login_profs`), and once everything at login has been sent, 3kdb sends one `look` (`toggle login_look` turns that off) and then shows `==========  3kdb has finished loading  ==========` under the room. Necros: the `repower` 3kdb sends by itself (at login, after each repower and when a soulbind breaks) is hidden with `toggle hide_repower`, even when your familiar passes it on, and a `repower` you type always shows. `toggle repower_check` stops 3kdb sending it, for players with their own hpbar. Its description in `toggle-list` says what stops working then.
- After each kill, 3kdb checks `xp` and `coins` (and `(cstats` for Eternals with `toggle 3kreport` on) to track what the kill gave. `toggle kill_stats` turns those checks off. Kills still count, but the XP tracker, bot stats and `3kreport` show 0 xp and coins earned while it's off. Mages still check `coins`, since their familiar fetches need it. Turning it back on starts counting from your xp at that moment.
- To keep those checks but not see them, `toggle hide_kill_xp` hides the xp lines, `toggle hide_kill_coins` the coins lines, and `toggle hide_kill_eternal` the Eternal `HP: ... Energy: ... G2L:` line. They're all off to start. Only the checks after a kill are hidden, so an `xp`, `coins` or `(hp` you type still shows.
- To turn off one kind of tracking but keep the rest, `toggle xp_tracking` stops the `xp` check, `toggle coins_tracking` the `coins` check, and `toggle eternal_tracking` the Eternal `(hp` check. They're all on to start. With one off, the kill still counts and what that check measured shows 0 for the fight. Mages still check `coins`, since their familiar fetches need it. Turning one back on reads the value again first, so nothing from while it was off gets counted as one kill. `toggle 3kreport` is separate: it only stops the Eternal `(cstats` check.
- `reset_gxp` resets guild experience tracking.
- `.reps` is the reputation tracker. After a rep message it checks `reps -short` once to see how much changed. `toggle reps` turns that off: nothing is sent or tracked, and the rep messages just show.

Some guilds have more. Check `dblib trackers` and `dblib <your guild>`. For example, necromancers can turn on `toggle circle_tracker` to add their Next Circle progress to the health bar, and `circle_tracker` shows a table of guild experience by Comtrance mode and power. `gs` has no Next Circle % once you're a tier, so the tracker turns itself off when you drink the chalice or `score` shows a tier. For a tiered necro the health bar's `Cr[]` shows the tier, and `rounds` reads it from score's `Circle:` line and logs the chalice like a recover. When a necro does `read runes` at the well, `rounds` also tracks the tier message (msg 1 to 11): each new message is logged with how many rounds the last one took, counted from the read it was first seen to the read that showed the next. A message isn't a tier, so the tier's own count goes on too, and messages that came and went between two reads are just skipped.

[Back to top](#3kdb-manual)

---

## Crafting and professions

`dblib crafting` and `dblib profession` list everything. The main ones are:

- **Mining:** `miner-on`, `mine-list`, `mine <deposit>`, `minefor-list`, `minefor <jewel>`, `miner-off`
- **Smelting:** `smelter-on`, then `autosmelt <preset>`
- **Blacksmithing:** `forge-on`, `forge-off`, `killforge`
- **Farming:** `farmer-on`, `farmer-off`
- **Gems and jewels:** `gem-lookup help`, `jewel-lookup help`, `make-gem help`
- **Mining deposits:** `deposit-lookup help`
- **Assembling:** `assembler`, `stashlist assemble`
- **Transmuting:** `transmute_ratios`, `transmuter-stats`, `transmute_burn`
- **Reforging:** `ref <item> <ACtype>`, `refg <item> <ACtype>`

3kdb reads your profession at login and loads the matching scripts.

[Back to top](#3kdb-manual)

---

## Chat, logs and Discord

### Chat window

Tells, party, clan, guild and high mortal chat all show in the chat window. They're also saved to `logs/<your system username>/chatlogs/`, one file per day.

To hide someone from the chat window:

- `blacklist` shows your list.
- `blacklist+ <name>` adds someone. For example, `blacklist+ bink` hides what Bink says, and the NOTE when Bink dies, from your chat window.
- `blacklist- <name>` removes someone, like `blacklist- bink` to see Bink's chat again.
- `blacklist-clear` empties the list.

Blacklisted messages and deaths are still logged, and still go to Discord if you've set that up.

`th` shows your tell history.

### Logging everything

```text
toggle sessionlog
```

This saves everything you see to `logs/<your system username>/sessions/`, one file per day, and stays on for this character. `sessionlog on` and `sessionlog off` start or stop it for now. Old days are compressed if you have `zstd` installed. Read those with `zstdless` or `zstdgrep`.

### Sending chat to Discord

This posts your chat into your own Discord server.

**1. Make a webhook in Discord.** In your server, go to **Server Settings**, then **Apps**, **Integrations**, **View Webhooks**, **New Webhook**. Name it, pick a channel, and copy its URL. **Treat this URL like a password**, because anyone who has it can post to your channel.

**2. Install what the script needs.** On Ubuntu:

```bash
sudo apt update
sudo apt install -y python3 python3-requests
```

**3. Add the URL to your character's private file:**

```bash
nano ~/3kdb/chars/byron/private.tin
```

Find the lines for the channels you want, and remove the `#NOP -- ` from the front. Replace the example URL with yours. For example:

```text
#var webhook[url][general] https://discord.com/api/webhooks/long_token;
```

Every post goes to `general`, and also to its own channel when that one is set.

| Channel | What goes there |
|---|---|
| `general` | Everything |
| `tells`, `clan`, `guild`, `party`, `high_mortal` | That kind of chat |
| `worlddrops`, `artifacts` | World drops and guild artifacts found |
| `zodiac` | Portal and fracture hours, and a zodiac room that opens |
| `farsight` | Eternals: a mob you can see has reset |
| `reforger` | You gained a reforge charge |
| `death` | A player died |
| `eternal_levels`, `mage_levels` | Someone reached a new eternal level or mage guild level |
| `explorer` | You moved up the explorer list |
| `sally` | Sally's missions in Erah reset, and the warning before it |
| `event` | The Kayos event |
| `junk_divvy` | Bards: the junk drawer was cashed out |

Save with `Ctrl+O`, Enter, then `Ctrl+X`.

**4. Turn it on in the game:**

```text
#read chars/byron/private.tin
toggle discord_post
```

`.reload` works too, in place of the `#read`.

If posts don't appear, look for errors in `logs/<your system username>/discord/discordPost.log`.

`private.tin` is never uploaded by git, so your URLs stay private as long as you keep them in that file.

[Back to top](#3kdb-manual)

---

## Settings

### Toggles

Toggles turn small features on or off. They're saved for each character.

```text
toggle-list
```

That shows them all, whether each is on, and what it does. The bottom line counts them and how many are on or off. To flip one:

```text
toggle mission
```

To find one, add a word. It matches part of a name or description, and `on` or `off` lists by status. The bottom line then says how many of all the toggles matched:

```text
toggle-list notify
```

To put every toggle back to how it started, use `toggle-reset`. It lists what would change first, and nothing happens unless you type this within 30 seconds:

```text
toggle-reset confirm
```

Some toggles only matter in one area, like `capsules` in Section Z or `portal_notify` in Celestial Zodiacs. When you arrive in such an area, its toggles show last in the area banner, under the speedruns and bots, with whether each is on or off and what it does, so you can change one before you start. Areas with no toggles of their own show none.

Some toggles let other 3kdb players ask you for things with a soul, like `jc <name>` for an hmheal or `tap <name>` to have you follow and assist. They're the `emote_` toggles: `toggle-list emote` shows yours. `emotes` lists every soul, who answers it and the toggle that goes with it. Every one has a toggle and they're all on to start with. Nobody answers while their deadman has timed out.

#### Every toggle

**Starts** is how a new character has it. Some toggles are only for one guild. Every character sees them all in `toggle-list` and can set them, but they only do something for that guild: `circle_tracker`, `emote_aid`, `emote_graft`, `emote_preserve`, `emote_rapture`, `hide_repower`, `recover_parser_off` and `repower_check` for necros, `emote_defend`, `emote_identify`, `emote_laugh`, `emote_lore`, `emote_songs`, `emote_soothe` and `emote_tune` for bards, `emote_invigorate`, `emote_radiance` and `emote_wine` for priests, `emote_water` for fremen, `emote_cbs` for gentechs and `emote_strength` and `maint_align` for mages. Fremen also have guild toggles of their own (`fblock`, `audible`, `litany`, `quasibrief`, `showdodge`), which `toggle` passes to the game.

| Toggle | Starts | What it does |
|---|---|---|
| `3kreport` | on | Eternals: checks (cstats after a kill for the kill report (mob class and damage taken). Only that check, xp_tracking, coins_tracking and eternal_tracking turn off the others |
| `area_ptells` | on | Party tells when you find quest items: the Erah necropolis key, orbs, journal, dynamite and necklace, and Section Z white capsules |
| `arealist` | on | Adds 3kdb's columns to the game's `arealist` (speedrun, bot, adata, qdata, ddata), the filters like `arealist ch nobot`, and a 3kdb line on `arealist <word>`. Off: `arealist` is only the game's own list |
| `artifacts` | off | Grabs guild artifacts off the floor (not in Pinnacle) and puts them in your chat window and Discord |
| `bell_tell` | on | Rings the terminal bell for tells. Off: tells make no sound, unless sound_tell is on |
| `beloch_echo` | on | Shows a BELOCH LIFE DOWN banner each time Beloch shakes off a killing blow |
| `beloch_fight` | off | Deep Mountain Arena: when Beloch storms out (your challenge or anyone's), attacks him. Only Beloch, challenge_all brings out the other fighters. It never challenges Beloch by itself, and does nothing outside the arena |
| `bigchat` | off | Turning it on turns halfchat off. Stretches the chat window and the Idle/Deadman box down to the hpbar and hides game text. It's still logged and in your scrollback, and turning bigchat off shows it. Good for catching up on chat. Does nothing while hidechat is on |
| `bop_gear` | on | Picks up and keeps gear that binds to you when you take it (BOP), with a bot or without. In Alpha Team and Alien Ship 1.0 and 2.0, Elemental Planes, Ravenloft (The Glass Gloves), Ravenloft Castle (Pledge of Valyn), Section Z (barrier shield) and Zelligar's Castle it takes every piece. In Abbey, Aiden's Crypt, the Ant Hole, both Catacombs, Celestial Zodiacs, CowVille, Detroit, Duke Nukem, Fallout Shelter, Halo, Hell, Jag's Bar, Neutral Dragon Realms, both Pandaemoniums, all three Portals of Life, Simpsons, Symbearn Crypt, both Lands and the Whorehouse it takes one of each kind per login, so copies don't fill you up |
| `capsules` | off | Section Z: swallows another blue or orange capsule when one wears off |
| `capsules_green` | off | Section Z: swallows another green capsule when one wears off |
| `capsules_white` | on | Section Z: picks up and keeps white capsules |
| `chatlog_says` | on | Puts players' says in your chat window. Only names on the players online list (the who2 at login, then people logging in) count, so mobs' says stay out |
| `cheflog` | off | Chef logs every dish (ingredients, times, chef progress, and effects when chefeat is on) to logs/cooking.csv (chefauto, chefpick and chefreport read it) |
| `coins_tracking` | on | Checks coins after each kill for the coins earned in bot stats and 3kreport. Off: no check, coins earned show 0. Mages still check, their familiar fetches need it. Turning it back on checks coins again first |
| `circle_tracker` | off | Necros: sends gs (hidden) each combat round and adds a Next Circle % line to the hpbar. Details with circle_tracker. Turns itself off at tier I and up (chalice or score) |
| `corpse_echo` | off | Tells you when a corpse comes out of your bag, coffin or freezer |
| `cult` | off | Jumps into the next cult game by itself |
| `death_notify` | on | A NOTE in your chat window (and Discord general) when any player dies: who died, to what and where, from the death channel, the guild channels, the Grim Reaper or buzzards taking the corpse, a necromancer dying again, or divine judgment (a burst of them is one NOTE). Players on your `blacklist` are left out |
| `delivery_echo` | on | Shows SPECIAL DELIVERY!!!! with the item when a psicorps delivery lands on the ground in front of you |
| `delivery_get` | off | Sends get all when a psicorps delivery lands in front of you, so it grabs everything else on the floor too |
| `discord_post` | off | Sends your chat over to Discord |
| `dmg_total` | on | Adds a [TOTAL] line after each round where you hit 2 or more monsters |
| `dog_care` | off | Looks after your dog: feeds and pets it, digs in each new room. Vets also heal it when it's low and incite it at full vet commands |
| `dungeons_clear` | off | At a dungeon entrance, checks dungeons and runs dungeons clear all when one can reset now, before your preferred scaler is set |
| `eat_pride` | on | Eats another Pride of the Kwik-E-Mart (from Apu's store in Simpsons 2.0) when the last one wears off. If your last i showed a Celestial Satchel of Balance, it gets the pride from the satchel first |
| `emote_aid` | on | Necros: someone clubs you like a baby seal, you aid them |
| `emote_capsules` | on | Someone begs you, you give them your blue and orange capsules (Section Z) |
| `emote_cbs` | on | Gentechs: someone eeps at you, you cbs |
| `emote_corpse` | on | Someone says 'Greetings, Comrade!' to you, you hand them corpses |
| `emote_decline` | on | When one of your emote_ toggles is off, tells or says no to whoever asked (hmheal, (heal, corpses, rally, dungeon clear). Off: their soul is ignored quietly. The on cooldown tells still go |
| `emote_defend` | on | Bards: someone eeps at you, you defend them |
| `emote_dungeon_clear` | on | Someone does the alien emote at you, you run dungeons clear all |
| `emote_eheal` | on | Someone gives you the Anti-Christ pose, you (heal them |
| `emote_follow` | on | Someone taps your shoulder, you follow and assist them |
| `emote_graft` | on | Necros: someone gives you a low-five, you daemon graft them, and graft them again when it wears off |
| `emote_heal` | on | Someone gives you the Jesus Christ pose, you hmheal them |
| `emote_identify` | on | Bards: someone brandishes their weapon at you, you identify everything in the room |
| `emote_invigorate` | on | Priests: someone pulls your leg, you cast invigorate on them |
| `emote_laugh` | on | Bards: someone acks at you, you do a heartening laugh |
| `emote_lore` | on | Bards: someone whispers you lore `<item>`, you lore that item for them |
| `emote_preserve` | on | Necros: someone does blaw (Breakin the law) at you, you preserve the corpses in the room |
| `emote_radiance` | on | Priests: someone tugs your sleeve, you cast radiance on them |
| `emote_rally` | on | Someone offers you a toke, you rally them |
| `emote_rapture` | on | Necros: someone brandishes their weapon at you, you rapture them |
| `emote_songs` | on | Bards: someone does rock at you, you say your songs, then perform the one they pick with `say select <song>` |
| `emote_soothe` | on | Bards: someone grovels before you, you soothe them |
| `emote_strength` | on | Mages: someone gives you a low-five, you cast giant strength and strength on them |
| `emote_tune` | on | Bards: someone gives you a low-five, you perform invigorating tune for them |
| `emote_water` | on | Fremen: someone tugs your sleeve, you offer them 200 water |
| `emote_wine` | on | Priests: someone moans Braaaainnnnnsssss! to you, you make wine (createbw wine) and give it to them |
| `esearch` | off | sra sends esearch instead of search, which tells you more about a room. Needs a place in the top 5 explorers or top 5 questers, for anyone else esearch is just a normal search |
| `eternal_levels` | on | Puts the game's [BOOM!] line in your chat window (and Discord general) when anyone reaches a new eternal level |
| `eternal_tracking` | on | Eternals: checks (hp after each kill for the G2L each fight gave in the kill report. Off: no check, the fight shows 0 G2L. Turning it back on reads G2L again first, so the next kill counts from there |
| `ewell_echo` | on | Shows EWELL IS ACTIVE when the brilliant sphere flashes. Does nothing while the combat_generic gag hides the sphere's line |
| `event_notify` | on | A NOTE in your chat window (and Discord general) for the Kayos event: when it is detected and where, 5 minutes before the portal opens, when it is up, 5 minutes before it ends, and when it is over |
| `explorer_rank` | on | A NOTE in your chat window (and Discord general) when your place on the explorer list goes up. Checks with a hidden explorer every 10 minutes out of combat |
| `familiar_check` | on | Mages from guild level 8: every 10 minutes out of combat, 20 seconds after login or linkdeath, checks your familiar is with you (hidden fcome) and casts find familiar to bring it back if a teleport or linkdeath left it behind. Right after a rolm port or crystal matrix teleport it casts find familiar straight away |
| `farmlog` | off | Auto-farming logs every round, harvest and death to logs/farming.csv (farm_learn.py and farmreport read it) |
| `farmtools` | off | Auto-farming reads the soil every growth round (looks, then the tools for your farming level, goblins from 25) before it pours, and logs the readings when farmlog is on |
| `farsight_ctell` | off | Eternals: farsight_notify, and ctells your clan too |
| `farsight_notify` | off | Eternals: NOTE in your chat window (and Discord) when a mob you can see resets |
| `fixmob` | on | While your bot runs, a mob stuck half dead ([Dead(unkillable)]) still fighting after 8 seconds gets fixmob. If it still won't die, a party tell says to contact a wizard and which room, and the bot moves on. Off: the bot waits for the stuck kick |
| `fracture_ctell` | off | Zodiacs: fracture_notify, and ctells your clan too |
| `fracture_notify` | off | Zodiacs: NOTE in your chat window (and Discord) when timecheck shows a fracture (grimoire) hour |
| `go_echo` | on | Says 'here we go!' when go finds the room, and shows how rides, walk backs and the Taslen desert map are getting on. Off hides those lines only (warnings like a stopped walk still show). The rides, walks and map following still work the same, since speedruns and bots need them |
| `graft_yes` | on | Says yes when the daemon asks if you choose to graft with it |
| `halfchat` | off | Makes the chat window and the Idle/Deadman box take the top half of the space above the hpbar, so game text still gets the bottom half. Turning it on turns bigchat off. Does nothing while hidechat is on |
| `hide_kill_coins` | off | Only hides the coins lines from the coins check 3kdb sends after each kill. The check still runs, so coins earned are still counted. coins_tracking off stops the check. A coins you type still shows |
| `hide_kill_eternal` | off | Eternals: only hides the HP/Energy/G2L line from the (hp check 3kdb sends after each kill. The check still runs, so G2L per kill is still counted. eternal_tracking off stops the check. One you type still shows |
| `hide_kill_xp` | off | Only hides the xp lines from the xp check 3kdb sends after each kill. The check still runs, so xp earned is still counted. xp_tracking off stops the check. An xp you type still shows |
| `hide_login_inventory` | on | Hides the inventory listing from the i 3kdb sends at login, however much you carry. The i still runs, so corpse, cooler and freezer counts still fill in. login_inventory off stops the i. An i you type still shows |
| `hide_login_profs` | on | Hides the profs list 3kdb sends at login, whatever professions you have. It still runs, so your profession's scripts still load. A profs you type still shows |
| `hide_login_score` | on | Hides the score 3kdb sends at login. The score still runs, so coins, guild level and the necro tier still fill in. login_score off stops the score. A score you type still shows |
| `hide_login_who` | off | Hides the who2 list 3kdb sends at login. It still runs, so the players list still fills in. login_who off stops it. A who2 you type still shows |
| `hide_mip_unhandled` | on | Hides the UNHANDLED MIP line for flags the game sends that 3kdb does nothing with. Off shows them, handy to spot new ones the game starts sending |
| `hide_repower` | on | Necros: hides the repower list 3kdb sends by itself (at login, after each repower and when a soulbind breaks). It still runs, so the hpbar and strategies still know which powers are ready. A repower you type always shows |
| `hidecaption` | off | Hides the caption panel under the map, and the map stretches down into its space. With hidemap on too, chat and game text get the full width |
| `hidechat` | off | Hides the chat window so game text gets more room. Chat is still logged and tracked, and the one row TELLS/PARTY/CLAN/GUILD/HM header still shows and lights up (hidechat_header hides that too). Same as hidechat/showchat |
| `hidechat_header` | off | With hidechat on, hides the TELLS/PARTY/CLAN/GUILD/HM header row too. Turning hidechat off turns this off too |
| `hidemap` | off | Hides the map to give its space to the side panel. go and bots still work |
| `hideticker` | off | Hides the Idle/Deadman/uptime/reboot/round box so game text gets more room. Deadman, idle and the timers still run. Same as hideticker/showticker |
| `input_echo` | on | Keeps your last command on the input line, highlighted, after you send it. Any key but enter clears it |
| `kill_stats` | on | After each kill, checks xp, coins and (cstats (Eternals with 3kreport) for the xp tracker, bot stats and 3kreport. Off: kills still count, xp and coins earned show 0. Mages still check coins for their familiar |
| `knight_shield` | on | When bash fails (There is no reason to 'bash' here) outside a song, removes your shield and wears the knight shield again |
| `level_notify` | on | A NOTE in your chat window (and Discord general) when anyone in the mage guild gains a guild level, from the [[MAGE]] has become ... level line |
| `login_dblog` | on | At login, says how many new 3kdb changes came in since dblog last showed the list. Off: dblog doesn't check at login, typing dblog still works |
| `login_inventory` | on | Sends i at login to count the corpses in your inventory and spot a cooler or freezer. Off: no i at login, the cooler is still examined, a freezer and its corpse count are remembered from last time, and corpses already in your inventory count from your next i. hide_login_inventory hides it instead |
| `login_look` | on | Sends one look at login, just before 3kdb says it has finished loading. Off: no look |
| `login_pinnacle_map` | on | Puts your map in Pinnacle at login, and coming back from linkdeath at the Pinnacle entrance. Off: the map stays where it was, type findhere if it's lost |
| `login_score` | on | Sends score at login for coins, guild level and the necro tier. Off: no score at login, coins show 0 until the next coins check and the necro Cr[] shows the next circle % until a score. toggle rounds can still send one score if it has no guild level. hide_login_score hides it instead |
| `login_who` | on | Sends who2 at login to fill the list of players online. Off: no who2 at login, players in a room are still spotted by name and the dblog notice still shows. hide_login_who hides it instead |
| `maint_align` | on | Mages with maint on and protection from good or evil picked: when a bot starts, or you walk into an area, switches to the side its mobs need (bot list in common/areas/mob_align.tin, else the area's alignment). As each fight starts it also follows that mob's own alignment when known (common/areas/mob_alignments.tin). Neutral, mixed or unknown mobs and areas keep what you have. It swaps at once, in a fight too |
| `map_click_walk` | on | Clicking a room on the map walks you there. Off: clicks on the map do nothing |
| `map_follow` | on | While you follow someone, moves your map with you each time they lead you to another room |
| `map_area` | on | Shows the area's name in the room strip under the map |
| `map_cmds` | on | Adds a Cmds line under the room name in the map panel: every way out of that room and what to type for it, like portal, touch stone, e: push button, e or n,u. The way into a death trap is marked |
| `map_notes` | on | Shows the speedruns that end in the room in the room strip under the map, or the map's own note for a room with none |
| `map_room` | on | Shows the room's name in the room strip under the map |
| `map_vnum` | off | Shows the room number in the bottom right corner of the map |
| `mip_image` | off | Shows the MIP image line the game sends when you look at a monster (the AAB flag, like `~A Tiny Sparrow`). Nothing uses it |
| `mission` | off | Asks for a mission when you find a mission giver |
| `mission_accept` | on | Accepts every mission you're offered. Bots that need a mission still accept their own |
| `numbers` | on | Numbers vaf perk: 3kdb checks for it at login (or from your first damage line), then loads dstats and aims at mobs by the name in that line. Off: sends numbers off to the game and 3kdb acts like you don't have the perk. Typing numbers on/off in the game flips it too. See numbers-info |
| `party_bot_replies` | on | While your bot runs, answers party members who ptell 3kdb bot status, path-find, tao or help. Off: no answer. Corpse requests still work |
| `party_nofollow` | on | The party member you follow can make you send a command with a nofollow: ptell. Bots like sopem use it, so leave it on for them |
| `party_whitelist` | on | Keeps your whitelist matched to your party as people join and leave, and answers whitelist room and whitelist me ptells. Off: the whitelist is left alone |
| `phone` | off | On a phone, held upright or sideways, hides the map and caption panel so chat and game text get the full width. Off: a phone shows them like a PC does, just narrower (phone_layout still covers upright). Does nothing on a PC |
| `phone_layout` | on | On a phone held upright, shrinks the chat window to 5 rows and hides the map and caption panel. Off: an upright phone gets the PC layout, just smaller. Does nothing on a PC |
| `pol_torch` | on | Lights and keeps the torch the Wisewoman gives you in PoL |
| `portal_ctell` | off | Zodiacs: portal_notify, and ctells your clan too |
| `portal_notify` | off | Zodiacs: NOTE in your chat window (and Discord) when timecheck shows a portal (tome) hour |
| `puppy_rescue` | off | While the puppies bot runs, rescues each puppy in the Puppy Mill pen for 1000 coins, which raises your Pinnacle Pound reputation (about 200 each). Off: the puppies are looted by your corpse actions |
| `recover_parser_off` | off | Necros: recover also sends parser off |
| `repower_check` | on | Necros: 3kdb sends repower at login, after each repower and when a soulbind breaks, to read which repower powers are ready. Off, for players with their own hpbar: never sent, so the hpbar's Prime, Bfuse, Maim, Di/Nocturnum, GH, BA, Soulbind, Skullfire, CU, UG and Souls stop updating, and after your next repower the strategies stop using invoke prime, diurnum/nocturnum, bloodfuse, unholy ground, soulbind, bloodarc and grim harvest, since they only use powers repower showed as ready |
| `reforge_notify` | off | Reforgers: NOTE in your chat window (and Discord) when you gain a reforge charge |
| `report_cap` | on | Clears the 3kreport kill report after 1000 kills and tells you why. Off: it keeps every kill until you type 3kreport-clear, and a long session can get it big enough to crash tt++ |
| `reps` | on | Reputation tracking: after a rep message checks reps -short once and shows the REPS REPORT. Off: sends nothing and doesn't track, rep messages just show |
| `rewield` | on | Wields your weapon again when you're disarmed, picking it up off the floor first and keeping it again after. It knows the Rod of Lordly Might, Isleth the Widowmaker and lightsabers. For any other weapon it tells you to wield it yourself. Bots that need it, like the zodiac ones, still rewield |
| `rolm_runes` | on | Rod of Lordly Might: touches the angel rune for evil mobs or the demon rune for good ones, for the bot's mobs when a bot starts and again for each mob you fight whose alignment is known (common/areas/mob_alignments.tin). Off leaves the rune alone. Does nothing without the rod wielded or an attuned rune |
| `rolm_runes_echo` | on | Rod of Lordly Might: says what rolm_runes did, like which rune it touched for a bot or a mob, that it was already set, or that no rod is wielded |
| `rounds` | off | Counts your combat rounds and how many each guild level took, saved to logs/ every round. See rounds |
| `sally_notify` | on | A NOTE in your chat window (and Discord general) when Sally's missions in Erah reset at midnight US Eastern, and a warning 1 hour before it. `sally_warn <minutes>` changes the warning time |
| `shop_fetch` | off | Mages with no familiar (under guild level 8, or away and not coming back): during a bot, the gem under 90% or a golem summon with no materials pauses the bot, walks to the guild shop, buys them, walks back and resumes. With a familiar ffetch does it instead, so only one of the two ever runs. Without a bot it says what you need. At most one trip every 10 minutes, and none in the Chaos Sewers or inside Section Z |
| `sound_bot` | off | Plays a sound (common/sounds/bot.wav) when a bot finishes and doesn't loop |
| `sound_chat` | off | Plays a sound (common/sounds/chat.wav) for each channel line, like party, clan and guild |
| `sound_tell` | off | Plays a sound (common/sounds/tell.wav) for tells in place of the terminal bell. Off: tells ring the bell as before |
| `specials` | on | Counts the special attacks of mobs for defstats, dstats and 3kreport. Off: each game line is handled faster, those reports only count melee and what you dodged or blocked, and damage you take is one row. Gags still hide specials |
| `sessionlog` | off | Saves everything you see to a log file, one per day |
| `sz_dev` | on | Section Z: after Brain the bots visit the Developer and finish in the arcade. Off: they pause game out to the arcade and finish there |
| `teleport` | on | Pulls the rope when someone offers you a teleport |
| `titan_challenge` | off | Deep Mountain Arena 2 (go titans): challenges the next titan a few seconds after the last one died, until you turn it off, leave or go idle. The first challenge is yours |
| `tskill` | on | Sends tskill when the game tells you a skill is ready to train |
| `worlddrops` | off | Pauses the bot when a world drop shows up |
| `worlddrops2` | off | Grabs world drops right away, even off the floor (not in Pinnacle, and not ones you dropped). Doesn't check your bags or pause the bot |
| `worlddrops_notify` | on | Puts a NOTE in your chat window when you find a world drop |
| `xp_tracking` | on | Checks xp after each kill for the XP tracker, bot stats and 3kreport. Off: no check, kills still count but xp earned shows 0. Turning it back on reads your xp again first, so xp from while it was off isn't counted |
| `xpbar` | off | Adds a line under the hpbar with your level, a bar of how full it is and the xp left. The game sends the numbers by itself during fights, so no command is sent. Works for every guild. See xpbar2 for the rest of the line |
| `xpbar2` | on | The end of the xpbar line: xp per hour over the last 30 minutes, how long the next level takes at that pace and what your last fight gave. Off = the line stops after the xp left. Only matters with xpbar on |

### Hide spam (gags)

```text
gags
```

That lists the groups you can hide, such as combat spam and blank lines.

- `gag+ <group>` hides a group.
- `gag- <group>` shows it again.
- `gag-all` hides them all.
- `gag-clear` shows them all.

A hidden line still does its work: actions, bots and trackers read it as before, it just isn't shown. `gag-` and `gag-clear` take every gag of the group away again.

#### Mob specials

3kdb knows the special attacks of mobs in 214 areas. You see their lines as they happen, unless `combat_area` or `combat_generic` hides them:

- `gag- combat_area` and `gag- combat_generic` show them.
- `gag+ combat_area` hides them.
- `defstats` shows how many you took, by damage type where the text gives it away. Hidden ones are counted too.
- `toggle specials` turns the counting off. 3kdb then checks less text on every line, which makes big fights faster. `defstats` and `dstats` still work: melee, dodges, blocks and damage are counted as before, but specials are left out and all damage you take is one row. The gag groups still hide the lines.

The gags are in `common/gags/`. There's a small file for each area (`common/gags/area/`) and guild (`common/gags/guild/`), and the specials are in `modules/defense_tracker/specials/`, also one file for each area. A new file needs a `#read` line in the `index.tin` next to it. `gags_area.tin` and `gags_combat_guild.tin` are copies for clients like dankclient, which look for those names. After changing an area or guild file, run `python3 scripts/gag_lists.py` to update them.

`gag+ hpbar` hides your guild's hpbar line. For mages it also hides the summon status under it (`  --> Chain devil:mf100%, ...`), however many lines it wraps onto, while 3kdb still reads your summons from it.

### Colours

- `themes` lists the colour themes.
- `themes <name>` previews one.
- `theme <name>` switches to it, such as `theme bright`. You may need to run `ld` and log back in to see all of it.
- The themes are `default`, `bright`, `halloween`, `ocean`, `forest`, `ember` and `mono`.
- Your theme is saved in `vars.tin` for each character, so it stays after `ld`. Don't set `theme[name]` in your character file, or it replaces the saved one at every login.
- `colors` shows the available colours.

### Data panel

- `caption-help` explains the panel.
- `caption` shows the panel's items, with the ones you can add.
- `caption+` adds an item, and `caption-` removes one. Your picks are saved for each character.
- Besides the default items there are extra ones you can add: `corpses_plain` (where your corpses are, like `C: 36`, without the skull line), and separate `bot_status`, `playercheck`, `loop` and `bot_stats` lines for a running bot. Adding `corpses_plain` takes `corpses` off and the other way round, since both show your corpses. Take off `bot` if you use the separate bot lines.
- `caption-layout joao` loads a whole layout at once: no skull line, labeled Bot Status, Playercheck and Loop lines, and the HA, IMMORTALITY and EMBIGGEN epowers. `caption-layout default` puts the standard panel back.
- `caption-style labeled` shows RUNNING and PAUSED on the Bot tab, and a warning sign when playercheck is off. `caption-style default` goes back.
- Eternals: `caption-epowers` lists every epower and which ones show. `caption-epower+ HA` adds one and `caption-epower- fry` takes one off, by full or short name. `caption-epowers all` shows every one, `caption-epowers none` empties the list, and `caption-epowers default` goes back to the standard ones. `caption- eternal` hides the whole line, and the epowers are still tracked and used.

### The room strip under the map

Under the map are up to four lines about the room you're in:

- **Area:** the area's name and how many rooms the map has for it, like `Pirate Ship (7 rooms)`.
- **Room:** the room's name.
- **Notes:** the speedruns that end in this room, or the map's own note when no speedrun does. Picking a room on the full map shows the same.
- **Cmds:** every way out of the room and what to type for it. Words that lead into or out of an area come first, like `portal`. Then come other words (`touch stone`, `board shuttle`, or `leave` inside a ride) and directions that need a command first (`n: unlock door, open door, n`). The plain directions come last (`n,u`). The way into a death trap has `(death trap)` behind it.

Each line has its own toggle, all on by default: `map_area`, `map_room`, `map_notes` and `map_cmds`. The strip shrinks with each one you turn off, and goes with all four off.

### Hide the map

The map shows by default. If you'd rather have more room for the data panel:

```text
hidemap
```

The panel moves up to fill the space. Only the picture of the map goes away, so `go`, `findhere` and bots all still work. The room name and notes strip goes too, because it sits inside the map.

Your choice is saved for each character, so it stays hidden until you bring it back:

```text
showmap
```

`toggle hidemap` does the same thing, and `toggle-reset` shows the map again. `mapFull` still opens the full screen map while it's hidden.

The data panel can be hidden the same way with `hidecaption` (or `toggle hidecaption`), and `showcaption` brings it back. With the map showing, the map stretches down the whole right side for a bigger view. Hide both, and the right side goes away: the chat window, the status bar and the game text use the full width of the screen.

### Hide the chat window

For more room for game text, the chat window can be hidden:

```text
hidechat
```

Only the window goes. Chat is still logged, tracked and posted to Discord like before, and the one row TELLS / PARTY / CLAN / GUILD / HM header stays at the top and still lights up when something comes in. To hide that header too, also type `toggle hidechat_header`. `showchat` brings the window back and turns `hidechat_header` off again. `halfchat` and `bigchat` do nothing while it's hidden.

The round in that box counts the whole fight: when a mob breaks off and comes back (it vanishes, flees, or throws you out of the room), the game starts its own count again, but the box and the kill report add the rounds from before. Fights with other mobs in between (on the walk back after a throw) don't lose them: the last 5 fights that broke off are remembered until their mob comes back or dies.

The Idle/Deadman box under the chat (idle, deadman, uptime, reboot, round and mob) can be hidden the same way:

```text
hideticker
```

Deadman, the idle timer and everything in the box keep running, it's just not drawn. `showticker` brings it back. Both are saved for each character, and `toggle hidechat` or `toggle hideticker` do the same thing.

### Bigger chat window

There are two sizes. For a chat window that still leaves room to play:

```text
toggle halfchat
```

The chat window and the status bar under it take the top half of the space above the HP bars, and game text gets the bottom half.

For the biggest chat window:

```text
toggle bigchat
```

The chat window and the status bar under it stretch down to just above the HP bars, and game text is hidden while it's on, so this is for catching up on chat. Nothing is lost: game text still goes to your session log and scrollback, and triggers and bots work as normal. Type it again to go back to the normal size, and everything that came in shows up in the game text. Both work with the map and data panel hidden too, and then the chat window is full width. Turning one on turns the other off. Type either one again to go back to the normal size.

### Phones

3kdb checks the screen size every time it changes. 75 columns wide or less counts as a phone held upright, and 20 rows tall or less as a phone held sideways. Anything bigger is a PC, and on a PC these two toggles do nothing.

`toggle phone_layout` (on by default):
- **On:** a phone held upright gets the phone layout: a 5 row chat window and no map or data panel.
- **Off:** a phone held upright gets the PC layout, just smaller.

`toggle phone` (off by default):
- **On:** a phone held either way hides the map and data panel, so chat and game text get the full width.
- **Off:** a phone shows the map and data panel like a PC does, just narrower. A phone held upright still gets the phone layout while `phone_layout` is on.

| Screen | Both at their defaults | `phone` on | Both off |
|---|---|---|---|
| PC | normal layout | normal layout | normal layout |
| Phone held upright | phone layout | phone layout | PC layout, smaller |
| Phone held sideways | PC layout, smaller | no map or data panel | PC layout, smaller |

Neither one changes your settings. Back on a bigger screen, everything shows the way you had it, including a map or data panel you hid yourself. Switching between your PC and your phone with tmux is covered in [tmux.md](tmux.md).

### Sounds

- `beepon` / `beepoff` turns the terminal beep on or off.

[Back to top](#3kdb-manual)

---

## Leaving the game

There are two ways to leave, and they aren't the same. Use `ld` unless you mean to log out fully.

**`ld`** saves your settings and disconnects, leaving your character linkdead in the game with its equipment. You go back to the menu, which shows a timer.

```text
ld
```

Without the linkdead perk, the game boots a linkdead character after 24 hours. With it, only a reboot does.

**`swt <character>`** saves and leaves this character linkdead like `ld`, then the menu logs in the character you name for you. It has to be on the menu's character list. If it isn't, you stay on the menu with a message.

```text
swt byron
```

**`quit`** logs your character out fully, and you can lose equipment. You go back to the menu.

```text
quit
```

To close the program from the menu, press `q`. In plain TinTin++, type `#end`.

**In tmux**, leaving tmux with `Ctrl+b` then `d` isn't leaving the game. 3kdb keeps running and your character stays logged in. See [Leave and come back](tmux.md#leave-and-come-back).

[Back to top](#3kdb-manual)

---

## Making your own commands

This is where 3kdb becomes yours. You can add commands and automatic responses to your character without touching anyone else's code.

### Where your code goes

Every character has its own folder at `chars/byron/`. These are the files you'll use:

- **`aliases.tin`:** your own commands
- **`actions.tin`:** things that run when certain text appears
- **`config.tin`:** steps to run before bots and fights
- **`heartbeat.tin`:** things to check every round
- **`tickers.tin`:** things to run on a timer
- **`miphp.tin`:** your own custom health bar
- **`private.tin`:** passwords, webhook URLs and secrets, never uploaded by git

3kdb loads these for you at each login. **Keep your own code in these files** rather than changing `common/` or `modules/`. Then updates are far less likely to clash with your changes.

**Leave these alone:**
- `vars.tin`, because the game rewrites it all the time
- `guild.tin`, because the menu and `gswap` write it

### Pick an editor

An editor is a program for changing text files. Any of these will work, so use whichever you like.

**nano** is already in your terminal, and it's the simplest to start with:

```bash
nano ~/3kdb/chars/byron/aliases.tin
```

Use the arrow keys to move. Press `Ctrl+O` then Enter to save, and `Ctrl+X` to exit.

**VS Code** is free from https://code.visualstudio.com. It's the most popular choice if you plan to do a lot of editing. To open the whole folder:

```bash
cd ~/3kdb
code .
```

On Windows, also install its **WSL** extension. VS Code has no TinTin++ colouring built in, but setting the language to C++ works decently.

**Notepad++** is a free Windows editor from https://notepad-plus-plus.org. To reach your files from Windows, run this and open the `chars` folder in the window that appears:

```bash
cd ~/3kdb
explorer.exe .
```

**Windows Notepad** works too:

```bash
cd ~/3kdb/chars/byron
notepad.exe aliases.tin
```

**On Windows**, keep your files inside Ubuntu, in `~/3kdb`, and not in a Windows folder.

### Your first alias

An alias is a short command you make up. Let's make `hi` say hello.

**1. Open your aliases file:**

```bash
nano ~/3kdb/chars/byron/aliases.tin
```

**2. You'll see this.** Your code goes between the two `#class` lines, in the gap:

```text
#class {player_aliases} {kill}
#class {player_aliases} {open}

#NOP -- Player specific aliases;

#class {player_aliases} {close}
```

**3. Add your alias in the gap:**

```text
#alias {hi}
{
    say hello everyone;
};
```

**4. Save the file.** In nano, press `Ctrl+O`, Enter, then `Ctrl+X`.

**5. Load it in the game:**

```text
.reload
```

For a small change like this, you can load just this file instead with `#read chars/byron/aliases.tin`.

**6. Try it:**

```text
hi
```

You should see `You say: hello everyone`. That's your first alias.

**Why the file has those `#class` lines:** they group your aliases together. When the file loads, `kill` removes the old copies, `open` starts the group, and `close` ends it. Keep your code between `open` and `close`.

**Every command ends with `;`.** Forgetting it is the most common mistake.

### Aliases with your own words

`%1` means "the first word typed after the alias", `%2` the second, and so on. `%0` means all of them.

```text
#alias {greet}
{
    say hi there %1;
};
```

Now `greet bob` makes you say `hi there bob`.

**Several commands** just go on separate lines:

```text
#alias {prepare}
{
    look;
    inventory;
    score;
};
```

**Doing something later** uses `#delay`, with the number of seconds:

```text
#alias {getready}
{
    look;
    #delay {2}
    {
        say two seconds later;
    };
};
```

**Pick a name that isn't already used.** If yours matches a 3kdb alias, it replaces it. Run `dblib <name>` first to check.

### Your first action

An action watches the game text, and runs when it sees a match. Let's show a big message when you say hello.

**1. Open your actions file:**

```bash
nano ~/3kdb/chars/byron/actions.tin
```

**2. Add this between the `open` and `close` lines:**

```text
#action {^You say: hello everyone}
{
    #echo {<ffa>--- MY ACTION WORKED ---<088>};
};
```

**3. Save it, and run `.reload` or `#read chars/byron/actions.tin` in the game.**

**4. Run `hi`.** You should see your message appear.

**What the parts mean:**

- `#action` starts it.
- The first `{ }` is the text to look for.
- `^` means "at the very start of the line".
- The second `{ }` is what to do.
- `#echo` shows text to you only. Nobody else sees it, and it never sets off your actions. Use `#showme` only when you want the line to set off actions, such as testing one.
- `<ffa>` sets a colour, and `<088>` puts it back to normal. Run `colors` to see your options.

### Actions that catch words

`%*` matches any text and `%w` matches one word. Each one you use is saved as `%1`, `%2`, and so on.

```text
#action {^You say: pick %*$}
{
    #var last_pick {%1};
    #echo {<afa>You picked: $last_pick<088>};
};
```

Now `say pick gold ring` shows `You picked: gold ring`.

`$` at the end of the pattern means "at the very end of the line".

### Be careful with actions

- **Match as exactly as you can.** A loose pattern can fire on chat, so someone could set off your action just by saying something. Using `^` helps a lot.
- **Don't make loops.** If your action says something that sets off the same action, it will run forever. If it happens, type this and press Enter to remove all your actions, then fix the file and run `.reload` or `#read chars/byron/actions.tin`:
  ```text
  #class {player_actions} {kill}
  ```
- **Only one action fires per line of text.** If 3kdb already has an action on the same line, yours may not run. To fire first, add a priority as a third `{ }`. Lower numbers go first, and the default is 5:
  ```text
  #action {^You say: first}
  {
      #echo {<ffa>I go first<088>};
  } {1};
  ```
- **Follow the [game rules](#game-rules-you-must-know).** No anti-idle triggers or timers, and don't let an action take other players' kills or loot.

### Variables

A variable stores something so you can use it later. `#var` sets it, and `$name` uses it.

```text
#var my_target {rat};

#alias {setkill}
{
    #var my_target {%1};
    #echo {<ffa>Target is now: $my_target<088>};
};
```

Now `setkill goblin` remembers `goblin` until your next reload or login.

3kdb keeps your stats in variables too, such as `$my[hp][current]`, your current health.

### Making decisions

`#if` runs code only when something is true, and `#else` handles the other case. It works in aliases and actions.

```text
#alias {checkhp}
{
    #if {$my[hp][current] < 100}
    {
        #echo {<faa>HP is low: $my[hp][current]<088>};
    };
    #else
    {
        #echo {<afa>HP is fine: $my[hp][current]<088>};
    };
};
```

To compare words, use double quotes on both sides:

```text
#alias {guildcheck}
{
    #if {"$guild" == "bard"}
    {
        #echo {<afa>You are a bard<088>};
    };
};
```

### Colour, hide or change text

These go in `actions.tin`, between the `open` and `close` lines.

**Colour a line:**

```text
#highlight {^You say: bright} {<ffa>};
```

**Hide a line:**

```text
#gag {^You say: secret};
```

**Change a line:**

```text
#substitute {^You say: oldword} {You say: NEWWORD};
```

### Check something every round

Your `heartbeat.tin` runs over and over during play, every couple of seconds or more often. The file has the right layout already, with notes in it. Put things inside the section it marks, so the deadman can stop them when you're away. For example:

```text
#alias {_player_heartbeat}
{
    #if !$idle_flag
    {
        #if {$my[hp][current] < 500}
        {
            #echo {<faa>Low health!<088>};
        };
    };
};
```

This example shows its message again and again while your health is low, which is why anything in this file needs care. You could use your own command in place of `#echo`, such as drinking a potion, but check the file's notes first for how to run something only once per round. **Replace** the file's existing `_player_heartbeat` with your version instead of adding a second one, because only the last one counts.

### Keep it fast in fights

3kdb has about 2,700 aliases. Each time one is used, TinTin++ goes down the whole list until it finds it, which takes about 0.4 ms. You never notice that for a command you type. But an alias that an action or the heartbeat runs many times in a big fight adds up, and the client can fall behind the game.

If your alias **runs by itself many times in a fight**, give it priority 1. TinTin++ looks at those first, so finding it takes almost no time. The priority is a third `{ }` at the end:

```text
#alias {counthit}
{
    #math hits_taken {$hits_taken + 1};
} {1};
```

- **Commands you type don't need it.** If every alias had priority 1, none of them would be found first.
- **It works the same as before.** The priority only changes how soon TinTin++ finds the alias.

### Bot hooks

Your `config.tin` has two aliases you can fill in:

```text
#alias {.pre_bot_check}
{
    #NOP -- Runs when a bot begins;
    #echo {<ffa>Bot starting<088>};
};

#alias {.pre_fight_check}
{
    #NOP -- Runs right before fighting a mob;
    #NOP;
};
```

### The deadman alias

To run your own commands when the [deadman timer](#deadman-timer) fires, add this to `aliases.tin`:

```text
#alias {_player_deadmanActions}
{
    #echo {<faa>Deadman fired!<088>};
};
```

It's optional. If you don't have this alias, the deadman just skips it.

### Load your changes

After saving a file, load it in the game with:

```text
.reload
```

That reloads your character's files and your guild's scripts. For something simple, it's quicker to load just the file you changed:

```text
#read chars/byron/aliases.tin
```

Remember that your files only change what's in the game when you reload or log back in.

### If something doesn't work

- **The game says `There is no reason to...`:** the game doesn't know that word, so your alias didn't load. Run `.reload` or `#read` the file, and check the name.
- **Check whether your alias loaded.** This shows it if it exists:
  ```text
  #alias {hi}
  ```
- **Look for a missing `;` or `}`.** Every `{` needs a matching `}`.
- **See exactly what's happening:** `debug` turns on detailed output, and `debugoff` turns it off.
- **Still stuck?** Comment things out by putting `#NOP -- ` at the start of a line, and add them back one at a time.

### Saving your code

Your character's folder stays when you update with `git pull` or `git-sync`. To keep a backup, or to share your code, see [github.md](github.md).

[Back to top](#3kdb-manual)

---

## Keeping 3kdb updated

**If you only cloned it:**

```bash
cd ~/3kdb
git pull
```

**If you have a fork, and the helpers installed:**

```bash
cd ~/3kdb
git-sync
```

Run `ld` and log back in, or run `.reload`, to load the new code. If only one file changed, you can `#read` that file instead. If you've changed project files, [github.md](github.md#keep-your-changes-and-still-update) explains how to keep your changes.

[Back to top](#3kdb-manual)

---

## Where everything lives

- **`startmenu.tin`:** the menu you start from
- **`chars/`:** one folder per character
- **`common/`:** code shared by every character
- **`common/guilds/`:** code for each guild
- **`common/bot/bots.tin`:** the bot list, only `.add_bot` lines, because other clients read it too. The commands that use it are in `common/bot/bot_logic.tin`
- **`common/bot/bots/`:** one file per bot
- **`common/map/`:** the map, and the speedrun list
- **`modules/`:** bigger features, like the map, crafting and trackers
- **`logs/`:** your chat and session logs
- **`vars/`:** the saved reboot times, door combos, Rastafan Hell's exit words and dblog's list of changes, shared by all your characters
- **`scripts/`:** helper scripts, such as the Python one that posts to Discord and `dblog.sh`, which `dblog` uses to ask GitHub.
- **`docs/`:** these guides, `areas.md`, every area `adata` knows about (one page each in `docs/areas/`), `facts.md`, general facts and tips, and `quests.md`, every quest `qdata` knows about (one page each in `docs/quests/`)

[Back to top](#3kdb-manual)

---

## Command reference

These are the commands listed in `dblib`, as of when this manual was written. Run `dblib` in the game for the newest list, and `dbinfo <command>` for details. Commands for a guild only work while you're in that guild.

### General

- `findhere`: finds where you are on the mud to correct map. It goes by the room's name, description and exits.
- `go`: map run to speedrun. Pauses a running bot first, and inside the Section Z game waits for a fight to end. Usage: `go <speedrun>`
- `setup_3kdb`: Recommended mud prefs and first-run 3kdb client setup.
- `dblog`: recent 3kdb changes from GitHub, 10 at a time. dblog more, dblog all, dblog <words>, file, by, since, show <hash>, new. dblog help explains. Usage: `dblog [more|all|<count>|<words>|file <part>|by <name>|since <when>|show <hash>|new|help]`
- `dung_reset`: announce dungeon resets. Usage: `dung_reset <mj/sz/aegis/dungeonname>`
- `speedruns`: displays all available speedruns, filtered by type, realm or any word.
- `emotes`: lists the souls (tap, jc, acp, club and the guild ones) that make other 3kdb players do something for you, which guild answers, and the toggle they need on.
- `ld`: go linkdead saving certain variable values.
- `swt`: save variables and go linkdead on this character like ld, then log in to another one from the startup menu. Usage: `swt <character>`
- `th`: check tellhist.
- `exa`: examine & search stuff. Usage: `exa <thing>`
- `cwho1`: list currently online clan members.
- `calc`: perform mathematical calculations. Usage: `calc <mathproblem> - Ex: calc 100/5*25`
- `dwitch`: duplicate witch then dove them & attack first witch.
- `sra`: search the room for hidden things. It examines and searches the room's own items (sent by the game over MIP) and every word of the description, ten words at a time with no waiting between them, then searches the words each answer mentions. A big room goes in batches of 80 words with a 3 second pause between them, up to 400 words in all. It also sends plain `search` ten times, since some hidden ways only show that way and only after a few tries. If you are one of the top 5 explorers or questers, `toggle esearch` makes it send `esearch` instead of `search`, which tells you more. At the end it lists what answered, the lines that hint at something to try (pull, push, enter...) and the words that gave nothing. `sra <words>` searches only those words, `sra items` only the room's items, `sra last` shows the report again, `sra stop` stops, and `sra wait <secs>` sets how long a batch of words gets to answer before it moves on (10 seconds, raise it on a slow link).
- `roomnouns`: strip filler words from the room description and list the nouns left. Usage: `roomnouns' or roomnouns <text>`
- `gags`: setup gags for a variety of things around the mud.
- `gag+`: turn on one gag group by list name. Usage: `gag-plus then group name from gags output`
- `gag-`: turn off one gag group by list name. Usage: `gag-minus then group name from gags output`
- `gag-all`: enable every gag group in the list.
- `gag-clear`: disable every gag group in the list.
- `.gswap`: reload 3kdb's scripts for another guild without swapping in the game, and switch to that guild's saved strategies, mob kill actions and corpse actions. gswap runs it for you after a swap. Usage: `.gswap <guild>`
- `gswap`: swap guild in game (needs the gswap perk), then load its scripts once the game confirms and save it for next login. Strategies, mob kill actions and corpse actions are kept per guild. Reflexes, ktrig, panic and repeat are saved for the old guild before the swap and the new guild's set is sent after it. Usage: `gswap <guild>`
- `prys_exit`: gets you out of Prysmyia's room in the Ant Hole. `go` from in there uses it by itself.
- `cdsing`: MP3 CD: sing the song of the scene you are in, which takes you to the next one.
- `dcup`: Hockey Hall of Fame: duplicate Mike Bolt, kill the copy and keep the cup, the original lives.
- `beepon`: turn on terminal beep on events (toggle beep).
- `beepoff`: turn off terminal beep on events (toggle beep).
- `qq`: toggle mouse capture for clickable UI (toggle mouseActive).
- `recover`: recover, then a hidden score updates your saved score info and logs it if toggle rounds is on. Necros: also resets circle_tracker if on and sends parser off if toggle recover_parser_off is on.
- `toggle-list`: 3kdb current toggles list.
- `toggle`: turn a toggle on or off, see toggle-list. Usage: `toggle <name>`
- `toggle-reset`: set every toggle back to its default, asks first. Usage: `toggle-reset then toggle-reset confirm`
- `themes`: list color themes or preview one. Usage: `themes or themes <name>`
- `theme`: switch to a color theme. Usage: `theme <name>`
- `colors`: show the available colors.
- `.reload`: reload your character files and guild scripts after editing them.
- `caption_view`: switch the side panel tab. Usage: `caption_view <general/bot/map>`
- `sessionlog`: log the whole game session to logs/&lt;user&gt;/sessions/&lt;char&gt;_&lt;date&gt;.log, old days zstd compressed - toggle sessionlog keeps it on for this character. Usage: `sessionlog on|off`
- `grep`: search session scrollback buffer. Usage: `grep <pattern>`
- `do_action`: run all queued actionStack entries then clear stack.
- `add_action`: queue one action table row on actionStack if name not already queued. Usage: `add_action braced table row same shape as actionStack items`
- `remove_action`: remove queued row from actionStack by matching name field. Usage: `remove_action braced table row or same name token as add_action`
- `beep`: bell if beepon flag set.
- `bagall`: bag all loose items.
- `unbagall`: remove all from bag to room.
- `useHeal`: use healing items from heal list.
- `i`: inventory summary helper.
- `los`: send lineofsight to MUD.
- `stashlist`: stash list helper with assemble hooks.
- `inputswitch`: switch input to named session. Usage: `inputswitch <session>`
- `reset_standings`: reset party standings table.
- `setsplit`: reapply split layout after resize.
- `init_screen`: full screen redraw and layout.
- `draw_all`: redraw hpbar chat caption and room strips that are toggled on.
- `hidechat`: hide the chat window for more game text room, chat is still logged and the TELLS/PARTY header row stays, saved per character.
- `showchat`: show the chat window again after hidechat.
- `hideticker`: hide the Idle/Deadman/round box for more game text room, deadman and the timers still run, saved per character.
- `showticker`: show the Idle/Deadman box again after hideticker.
- `caption-help`: caption panel commands help.
- `caption`: show data caption panel.
- `caption+`: add an item to the General tab of the caption panel, saved per character. Usage: `caption+ <item>`
- `caption-`: take an item off the General tab of the caption panel, saved per character. Usage: `caption- <item>`
- `caption-layout`: load a whole caption panel layout - joao has no skull line, labeled Bot Status, Playercheck and Loop lines and HA, IMMORTALITY and EMBIGGEN epowers. Usage: `caption-layout <joao/default>`
- `caption-style`: Bot tab icons - labeled shows RUNNING, PAUSED and a warning sign for playercheck off. Usage: `caption-style <labeled/default>`
- `deadman`: idle deadman arm disarm and timers. Usage: `deadman help for syntax`
- `deadman-help`: show deadman client help.
- `deadman-list`: list deadman presets.
- `deadman+`: add deadman named preset. Usage: `deadman+ <n>`
- `deadman-`: remove deadman preset. Usage: `deadman- <n>`
- `deadman-clear`: clear all deadman presets.
- `quest_newbie`: newbie quest helper.
- `cove_gems`: cove gems pickup run.
- `aoeon`: armour of elements on.
- `aoeoff`: armour of elements off.
- `aoeimmolate`: send immolate corpse once.
- `firebat_west`: walk west into firebat hunting loop.
- `firebat_return`: walk back out of firebat loop.
- `qt_firebat_west`: qtrance west into firebat loop.
- `qt_firebat_return`: qtrance return from firebat loop.
- `cow_run`: gather cow herds speedwalk from southwest corner.
- `dsolve`: fallout shelter door solver start with door room number. Usage: `dsolve <door number>`
- `stopdsolve`: stop fallout shelter door solver.
- `fdkey`: send saved door combo after dsolve same door number. Usage: `fdkey <door number>`
- `.fly`: Guild fly powers (necromancer, mage, bard and juggernaut). Other guilds get a line saying none is set.
- `.fly_amulet_on`: takes off what you wear around your neck and wears the Amulet of Flying, for places where the guild's own flying isn't enough (like entering the sphere in Azziruth's Lair). Without the amulet it uses `.fly`. Get the amulet with `go flyamulet`, then `search nest` and `get amulet`.
- `.fly_amulet_off`: takes the Amulet of Flying off and puts your old neck item back on, or runs `.land` when `.fly_amulet_on` had to use `.fly`.
- `.land`: Land from guild fly powers. Other guilds get a line saying none is set.
- `zodiac_stones`: Celestial Zodiac Stone Reference.
- `zodiac_times`: Celestial Zodiac Spawn Times.
- `zodiac_balance`: sell zodiac souls and orbs split between the shrines to even out Aeonos and Zephyrak rep. Usage: `zodiac_balance [plan]`
- `.scalers`: table of your preferred scaler for every scaling dungeon.
- `.set_scaler`: set your preferred scaler for one dungeon or all of them, 0 clears it. Usage: `.set_scaler <key|all> <scaler>`
- `.clear_scalers`: clear every dungeon scaler preference back to 0.
- `.reset_scalers`: rebuild the dungeon scaler list from scratch, clears all preferences.
- `toggle dungeons_clear`: at a dungeon entrance, check `dungeons` and run `dungeons clear all` when one says it can reset `now`, before your preferred scaler is set. Off by default.
- `megapanel`: D.C. Megatech floors 300 to 450: walks every room of the floor you are on and looks for the wall panel that takes your passkey. Usage: `megapanel` or `megapanel stop`
- `3kdb_dungeon_data`: dungeon mob class sizes by scaler with filters. Usage: `3kdb_dungeon_data <dungeon|scaler n|class size|town name|jumps|fixed|bonus|help>`. `ddata bonus` lists the scalers where kills were seen paying 100 eternal gxp on top of the normal amount, and how often
- `ddata`: short form of 3kdb_dungeon_data. Usage: `ddata help`
- `3kdb_area_data`: area info for every realm: class range, alignment, directions, bot mobs and notes, with filters you can mix. Usage: `3kdb_area_data <name|size|class|realm|align|creator|mob|reward|find|coins|items|mob coins|kills|bonus|dungeons|bots|realms|help>`, nothing for the area you are in
- `adata`: short form of 3kdb_area_data. Usage: `adata help`
- `arealist`: the game's area list in columns: area, realm, its go speedrun, whether a bot runs there (yes or no, botlist names them) whether adata has it (yes, or no dirs when it has no walk there), and whether qdata has a quest there and ddata has it as a dungeon (yes or no), with a key, totals and the filters at the bottom. Filters by realm or column mix with words: arealist ch nobot, arealist fan qdata. arealist <word> shows one area with its rooms on the map. The game's own options (of:, by:, -fixed) go to the game untouched. Usage: `arealist [word]`
- `3kdb_quest_data`: how to solve each quest in questlist, step by step, plus every known marble and scavenger hunt item, with searches. Type marbles in game and qdata marbles todo lists the ones you still need. Usage: `3kdb_quest_data <number|name|list|realm|level|newbie|marbles|hunt|find|help>`, nothing for the area you are in
- `qdata`: short form of 3kdb_quest_data. Usage: `qdata help`
- `artdata`: lists every guild artifact with its guild, what it does and notes. A word after it keeps only the rows that have it. Usage: `artdata [word]` or `artdata help`
- `wddata`: lists every world drop with what it does and notes. A word after it keeps only the rows that have it. Usage: `wddata [word]` or `wddata help`
- `idata`: looks up gear in 3kdb's own item data plus what was learned in game, with resists or damage, eq slot, binding, area, mob, room, how to get there and the full examine. On its own it lists the first items, all at the end of a search shows every row, and wc 100 or ac 50 finds weapons and armour by their number. Usage: `idata`, `idata <search> all`, `idata wc|ac <number or range>`, `idata <words>`, `idata <slot>`, `idata kills <class, area or mob>`, `idata random <kind or words>`, `idata keys <words>`, `idata <number>` or `idata help`
- `skillscan`: lists the mudwide skills (mskills) you have points in, with how far each can go. Usage: `skillscan`, `skillscan all` or `skillscan <word>`
- `rohscan`: what each Ring of Hearts you carry gives your mudwide skills, with the +1 or +2, and which is the best for you. Usage: `rohscan`, `rohscan box`, `rohscan look`, `rohscan last`, `rohscan skills`, `rohscan stop` or `rohscan help`
- `rohwant`, `rohavoid`: the mudwide skills you want, and never want, on a Ring of Hearts. Usage: `rohwant <skill, skill>`, `rohwant add <skill>`, `rohwant remove <skill>` or `rohwant clear`
- `rohwear`: wears a Ring of Hearts by its number in rohscan, or the best one, also out of the box. Usage: `rohwear <number>`, `rohwear box <number>` or `rohwear best`
- `rohget`: takes a Ring of Hearts out of the box in the room by its number in rohscan box. Usage: `rohget <number>` or `rohget best`
- `curenow`: walks to the Disease Control Center doctor above the Pinnacle Hospital, pays to cure any disease he finds, then walks back.
- `getmarble`: walks to a marble from anywhere and sends the commands to get it, and says what to do first when a key or a kill is needed. `getmarble` alone lists the marbles it knows. Usage: `getmarble <name>`

### Mapping

- `maphelp`: echo map helper quick reference.
- `mapon`: start live mapping: saves your brief setting, then brief off and static off. Each new room gets its name, description and area when you step in, and a mapped room with a wrong name is renamed when its description matches.
- `mapoff`: stop live mapping: your brief setting back, static on.
- `mapsearch`: search map rooms by name and note text. Usage: `mapsearch <text>`
- `findhere2`: narrow findhere by walking one exit direction. Usage: `findhere2 <direction>`
- `findhere-auto`: findhere, then walk the exits that narrow it down until the room is found. Usage: `findhere-auto [steps] / findhere-auto stop`
- `mapexplore`: walk and map every unvisited room of an area, then save. Usage: `mapexplore [area] / mapexplore stop`
- `loadmap`: load mapper and maphelper then goto cursor vnum.
- `rotate`: Rejected Game: line the map and the inductor or crack path up with the room you are in. `go maze_exit` then walks you out.
- `hidemap`: hide the map and give its space to the side panel, go and bots still work, saved per character.
- `showmap`: show the map again after hidemap.
- `mapgo`: move the map cursor to a speedrun without moving you. Usage: `mapgo <speedrun>`
- `mapsave`: save common/map/3k_shared.map.
- `mapload`: load common/map/3k_shared.map.
- `mapname`: rename the current room. Usage: `mapname <name>`
- `mapnote`: set the current room note. Usage: `mapnote <note>`
- `mapsym`: set the current room symbol. Usage: `mapsym <char>`
- `maparea`: set area name for the current room. Usage: `maparea <name>`
- `mapexit`: make an exit direction run a command. Usage: `mapexit <exit> <command>`
- `mapdig`: new exit and room, optional second arg links back. Usage: `mapdig <dir> [new]`
- `mapdelete`: delete an exit, unlinks and removes the room. Usage: `mapdelete <exit>`
- `mapunlink`: unlink an exit from its destination. Usage: `mapunlink <exit>`
- `maplink`: link an exit to a room vnum. Usage: `maplink <exit> <room#>`
- `mapinsert`: insert a room. Usage: `mapinsert <room#>`
- `mapm`: move the map cursor one step. Usage: `mapm <dir>`
- `infoPane`: get current room info.
- `draw-map-side`: draw the map below the chat window instead of beside it.
- `draw-map-top`: draw the map in its usual place at the top right.
- `notelist`: list every map room that has a note.
- `voidlink`: link exit to vnum and insert void between. Usage: `voidlink <dir> <vnum>`
- `hmavoid`: mark CoT portal exits avoided for pathing.
- `hmfollow`: clear avoid flags on CoT portal exits.
- `mapFull`: toggle fullscreen vtmap and area list.
- `mapUndo`: undo last map edit step.
- `mapbackup`: write dated backup map file under common map.
- `mapf`: pass through to map flag subcommand. Usage: `mapf flag name then on or off`
- `mapvnum`: echo current map cursor vnum into curvnum.
- `maplm`: create landmark label for current vnum. Usage: `maplm landmark label text`
- `mapfind`: list rooms matching pattern in desc name and note. Usage: `mapfind pattern text`
- `mappath`: map find path to pattern then path show. Usage: `mappath pattern text`
- `mapicons`: echo unicode icon palette for map symbols.
- `go_back`: map run back to vnum saved by go alias (with a bot loaded, the room the bot was paused in). In the Catacombs it walks one step at a time and kills statues that block the way. In Aegis Global it walks one step at a time and waits out every fight. In the Mystic Seal it walks one step at a time and kills the elementals that block the way. In the Fallout Shelter core it stops at each Core Guard for you to kill.

### Bot commands

- `whitelist`: show your VIP list, players the bot's playercheck ignores.
- `whitelist+`: add a player to your VIP list. Usage: `whitelist+ <name>`
- `whitelist-`: remove a player from your VIP list. Usage: `whitelist- <name>`
- `whitelist-clear`: clear your VIP list.
- `whitelist-party`: add your party to your VIP list.
- `whitelist-room`: add the players in this room to your VIP list.
- `bot_report`: displays the progress and spoils of the current bot.
- `playercheck`: toggles the playercheck.
- `autocollect`: toggles picking up items on the grab list (`common/itemlist.tin`).
- `botlist`: displays all available bots to run, filtered by type (dungeon, loop, here, roaming, thief, nothief), realm or any word.
- `chaosfind`: walks Chaos until you stand next to the roaming thing that leads to an area, without going in. `chaosfind` alone lists them with numbers to pick from. Usage: `chaosfind [number or name]`
- `roamstop`: stops the search for a roaming way in outside Chaos, like the cottage on stilts that `go geloescottage` looks for or the buggy that `go dunebuggy` looks for. In Chaos it is `tvsearch`.
- `.stop`: stop and kill the bot.
- `.pause`: pauses the bot.
- `.unpause`: unpauses the bot.
- `.resume`: returns to the room that was paused and resumes the bot.
- `..`: tells the bot to walk if it stopped and you don't know why.
- `.skip`: leave the mob in this room alone and walk on, the bot fights the next mob it finds.
- `3kdb`: share current bot status on party line.
- `bcy`: the next 30 bots in the cycler, how many are left, and the wait before the next bot. Usage: `bcy`, `bcy all` (every bot), `bcy delay <seconds>` (3 or more), `bcy delay default` (back to 8) `bcy loop on`, `bcy loop off` or `bcy loop default` sets whether the cycle's bots repeat their lap, and `bcy loop <bot> <laps>` does it for one bot.
- `bcy+`: add bot to cycler list. Usage: `bcy+ <botalias> - Ex: bcy+ smurfs`
- `bcy-`: remove bot from cycler list. Usage: `bcy+ <botalias> - Ex: bcy- smurfs`
- `botclear`: clears bot cycler.
- `nextarea`: start next area in the bot cycle list.
- `cycle`: run bot cycler step.
- `ba-necro`: preset necro bot area list.
- `scales`: print dragon scale colors already collected for ignore list.
- `addscale`: mark a dragon color to skip after smuggle scale. Usage: `addscale color name`

### Combat

- `strategy-list`: 3kdb available strategies.
- `strategy-clear`: clear strategies.
- `strategy`: run named strategy. Usage: `strategy <n>`
- `strategies`: list or manage strategies.
- `mka-help`: mob kill action help.
- `mka-on`: enable mob kill actions.
- `mka-off`: disable mob kill actions.
- `mka-all`: setup mob kill actions.
- `mka-check`: list queued mob kill actions with priorities.
- `mka-clear`: clear all mob kill action queue entries.
- `mka+`: add preset or custom action repeat once to confirm unknown name. Usage: `mka+ action name`
- `mka-`: remove action by name or list index number. Usage: `mka- name or index`
- `mka++`: raise priority of named action one step. Usage: `mka++ action name`
- `mka--`: lower priority of named action one step. Usage: `mka-- action name`
- `mka`: fire queued actions then kill target or first room mob. Usage: `mka optional mob name`

### Corpses

- `corpsetrig`: show or edit corpse_trig queue. Usage: `see corpsetrig-help`
- `corpsetrig-help`: corpse trigger help.
- `corpse_trig`: run queued corpse actions after a kill.
- `corpsetrig-all`: show active queue and guild-filtered preset list.
- `corpsetrig-on`: enable corpse_trig firing.
- `corpsetrig-off`: disable corpse_trig firing.
- `corpsetrig-clear`: clear all queued corpse actions.
- `corpsetrig+`: add preset or custom action to queue. Usage: `corpsetrig+ action name`
- `corpsetrig-`: remove action by name or slot number. Usage: `corpsetrig- name or number`
- `corpsetrig++`: raise an action priority in queue. Usage: `corpsetrig++ action name`
- `corpsetrig--`: lower an action priority in queue. Usage: `corpsetrig-- action name`
- `corpsetrig-kb`: toggle killing-blow only versus all blows.
- `dcoffin`: goes to the morgue from anywhere, donates the coffin and comes back. A running bot goes on by itself.
- `scoffin`: the same, but sells the coffin.
- `dcoffin1`: like `dcoffin`, and also donates what is in the freezer and the cooler.
- `dcoffin2`: donate coffin variant two.
- `check_corpses`: refresh corpse inventory state.
- `corpse_select`: unwrap deslab or uncooler next corpse by priority.
- `cooler_rotate`: move corpses into cooler with trace glyph necro uses qtrance. Usage: `cooler_rotate count or repeat digit`
- `check_box`: parse colossal box into corpses key count. Usage: `check_box storage table key`
- `corpse_select_necro`: necromancer corpse picker.

### Trackers

- `3kreport`: 3kdb kill report - reports all kills - filter last # of kills or by mob name. Usage: `3kreport' or 3kreport <#/mob>`
- `3kreport-clear`: 3kdb kill Report - clear data.
- `summonDmg`: mage summon damage report.
- `summonDmg-clear`: mage summon damage report - clear data.
- `summonDmgVaf`: mage summon damage report - requires numbers vaf perk.
- `reset_gxp`: general guild gxp tracking reset.
- `reset_xp`: xp tracker reset - kills and xp shown in the caption when no bot is running.
- `dstats`: damage tracking report, dealt and taken - requires numbers vaf perk.
- `dreset`: reset damage tracker.
- `numbers-info`: shows toggle numbers, if 3kdb found the numbers vaf perk and if dstats is loaded.
- `truckDmg-clear`: reset truck damage tracking.
- `mountDmg-clear`: reset mount damage tracking.
- `supportDmg-clear`: reset support mech damage tracking.
- `defstats`: defense report - attacks on you, specials by damage type and what your defenses stopped, with the numbers perk also how hard they hit.
- `istats`: item tracker extraordinaire.
- `istats_reset`: reset item tracker.
- `rounds`: combat rounds all time, this session and per guild level, plus each necro tier message from read runes. Turn on with toggle rounds. Usage: `rounds`, `rounds note <text>` or `rounds check`
- `rounds-help`: what the round tracker does and its commands.
- `defstats_reset`: reset the defstats counts.
- `spellDmg-clear`: clear spell damage tracker.
- `fdmgStats`: fremen damage approximation report - no numbers perk needed.
- `fdmgTable`: fremen damage band breakdown - optional source arg. Usage: `fdmgTable <source>`
- `fdmgReset`: reset fremen damage approximator.
- `3kreport-config`: configure kill report options.
- `3kreport+`: add kill report filter.
- `3kreport-`: remove kill report filter.
- `.reps`: reputation tracking.

### Crafting

- `jewel-lookup`: displays information about jewels (use jewel-lookup help for details). Usage: `jewel-lookup help`
- `forge-on`: forge on: activates the blacksmith forge.
- `forge-off`: forge off: deactivates the blacksmith forge.
- `ln`: list nontrivial recipe mouldings in enchanters shop (recipes that provide cxp).
- `smelter-on`: smelter on: activates the enchanting smelter.
- `gem-lookup`: displays information about gem recipes (use gem-lookup help for details). Usage: `gem-lookup help`
- `make-gem`: Badger's gem maker v6.9 (use make-gem help for details). Usage: `make-gem help`
- `miner-on`: mining on. Usage: `miner-on' then mine or minefor`
- `miner-off`: mining off.
- `mine-list`: prints ore deposit names for mine after miner-on.
- `minefor-list`: prints jewel names by ore tier for minefor after miner-on.
- `stashlist assemble`: this is a mud command with auto assemble added for frags/essence/hearts.
- `deposit-lookup`: displays information about mining deposits (use deposit-lookup help for details). Usage: `deposit-lookup help`
- `mine`: run ore deposit bot path by name after miner-on. Usage: `mine <deposit>`
- `minefor`: run jewel mining queue after miner-on. Usage: `minefor <jewel or comma list>`
- `autosmelt`: smelter auto-smelt preset after smelter-on. Usage: `autosmelt <preset>`
- `assembler`: interactive assemble helper for crafted items.
- `killforge`: unload blacksmith forge class.
- `build_golem`: start golem build sequence for named corpse. Usage: `build_golem <corpse name>`
- `fill_golem`: fill golem parts from held corpses.
- `fill-moulding`: examine moulding and unstash best quality you have.
- `farmer-on`: turn farmer script on.
- `farmer-off`: turn farmer script off, stop farming and remove everything it loaded.
- `farm`: farmer commands and auto farming, after farmer-on, type farm alone for the list. Usage: `farm <option>`
- `farmhelp`: farmer help, after farmer-on. Usage: `farmhelp <topic>`
- `farmapm`: show or set the commands a minute auto-farming averages by resting between plants, after farmer-on, 0 turns rests off, saved per character. Usage: `farmapm <number>`
- `farmcook`: loads farmer and chef, then loops farming what you can cook (`farm chef`), cooking it all in the chef kitchen (`chefauto`) and farming again, until `farmcook stop`, idle, or two kitchen visits that cooked nothing. `farmcook cxp` farms (`farm chefcxp`) and cooks (`chefauto cxp`) only what still gives chef progress. Usage: `farmcook [cxp|stop]`
- `borrow-tomes`: borrow a volume of every crafting tome. Usage: `borrow-tomes <1/2/3>`
- `buy-tomes`: buy a volume of every crafting tome. Usage: `buy-tomes <1/2/3>`
- `box-tomes`: get a volume of every crafting tome from your box. Usage: `box-tomes <1/2/3>`

### Professions

- `transmute_burn`: transmute crafting mats (type 'transmute_burn' for more help).
- `transmute_burn2`: This will attempt to transmute all items except ore.
- `refk`: buys a knife then reforges it and disposes of it.
- `refs`: buys a sword then reforges it and disposes of it.
- `ref`: reforge item Actype to defense. Usage: `ref <item> <ACtype>`
- `refg`: reforge item Actype to defense on ground. Usage: `refg <item> <Actype>`
- `refk1`: reforger knife buy reforge dispose step one.
- `refk2`: reforger knife buy reforge dispose step two.
- `transmute_ug`: upgrades items to the next quality tier. Usage: `transmute_ug <jewel> <quality> Note: requires curly braces around <quality>`
- `transmute_ratios`: show transmuter ratios for jewels.
- `transmuter-stats`: transmuter color tracking.
- `.scrounge`: trappers: scrounge an item in your material order. Usage: `.scrounge <item>`
- `.scrounge-pref`: trappers: show your scrounge material order.
- `.scrounge+`: trappers: raise a material's priority. Usage: `.scrounge+ <metal/wood/hide>`
- `.scrounge-`: trappers: lower a material's priority. Usage: `.scrounge- <metal/wood/hide>`

### Chat (MIP)

- `blacklist`: block names from MIP chat window, their chat and their deaths (still logged and Discord). Usage: `blacklist / blacklist+ name / blacklist- name / blacklist-clear`, like `blacklist+ bink`
- `sayhist`: check your say history.
- `chatlog emotes`: turn logging emotes to the chat log on or off.
- `mipon`: enable MIP capture class.
- `mipoff`: disable MIP capture class.

### Eternal

- `dupe`: duplicate items. Usage: `dupe <item>`
- `dc`: duplicate mobs. Usage: `dc <mob> or 'dc`
- `rd3`: reset dungeons for yourself or other players. Usage: `rd3 <mj/sz/aegis/dungeonname>`
- `ewell`: redirect all damage incoming to a mob until it explodes. Usage: `ewell <mob> or 'ewell`
- `rload`: reload unique items. Usage: `rload <cup/cooler/freezer/glimmering/feather/item>`
- `imm`: immunity to all damaging attacks upto a max of 90 rounds.
- `prot`: shrinks oversized hits compared to your max HP. Usage: `toggle with prot on or prot off, stacks up to 120 rounds, full rules on mud info protection`
- `fry`: room or single target damage with damage type equal to your mobs weakest AC. Usage: `fry <mob> or 'fry' for all targets`
- `refresh`: refresh a room that was previously defiled.
- `unload`: unload a room completely.
- `et-res`: resurrect another player or yourself. Usage: `et-res <playername/myself>`
- `tp1`: teleport yourself or party to CoT or teleport to another players party. Usage: `tp1 <myself/party/playername>`
- `tp2`: teleport present party to party member. Usage: `tp2 <playername>`
- `summ1`: summon party to you or a player to CoT. Usage: `summ1 <party/playername>`
- `summ2`: summon another players party to CoT. Usage: `summ2 <playername>`
- `em`: increase your stats upto a max of 50 percent for 1 hour.
- `hw`: xp bonus upto to a max of 32 percent for 1 hour.
- `caption-epowers`: list every epower and which ones the caption shows - all shows every one, none empties it, default goes back to the standard ones. Usage: `caption-epowers or caption-epowers <all/none/default>`
- `caption-epower+`: show an epower in the caption, full or short name. Usage: `caption-epower+ <power>`
- `caption-epower-`: take an epower off the caption, it is still tracked. Usage: `caption-epower- <power>`

### ROLM

- `rolm`: switch rolm damage by damage type or weapon type. Usage: `rolm <dmgtype/wpntype>`
- `setport`: sets an anchor to your current room, the map remembers it for `port`.
- `port`: teleport to saved anchor point.
- `dove`: stops all combat in room.

When a bot starts with the rod wielded (in any of its forms, like PsiMace), it sets the angel or demon rune for you: angel for evil mobs, demon for good ones. The side each bot wants comes from the alignment of its mobs, in `common/areas/mob_align.tin`. A bot that isn't listed there uses the alignment of the area it starts in (from `adata`, even when you start it from somewhere else), but only when that names one side, like Good, Slightly Evil or Neutral Good. The first time, it checks `examine runes` to see if the rune is attuned, with that output hidden (typing `examine runes` yourself still shows it). It never touches a rune you haven't attuned, or one that is already on the right side.

It also follows each mob you fight, with or without a bot: when the mob's alignment is known (`common/areas/mob_alignments.tin`, one list per area), the rune flips to angel for an evil mob or demon for a good one as the fight starts. A mob that isn't known yet uses the side of the running bot, or of the area you are in when no bot runs. A known neutral mob leaves the rune as it is. Mages with `maint_align` on get the same choice for protection from good or evil. Touching the rune is instant and costs nothing.

A `ROLM rune:` line says what it did: which rune it touched and for which bot or mob, that the rune was already on the right side, that no rod is wielded, that the bot has no side, or that the rune isn't attuned. `toggle rolm_runes` turns the rune switching on or off, and `toggle rolm_runes_echo` turns that line on or off. Both are on to start.

### Chaos areas

- `charge_hat`: make waerlys velvet hat - charge capacitor - requires 23 lint.
- `makering-blue`: make a blue ring - requires axe/2 blue seeds/terras hammer.
- `makering-red`: make a red ring - requires axe/2 red seeds/terras hammer.
- `makering-white`: make a white ring - requires axe/2 white seeds/terras hammer.
- `makering-green`: make a green ring - requires axe/2 green seeds/terras hammer.
- `charmbracelet`: view charm bracelet options.
- `charmcheck`: Lucky's charms: shows which of the 8 you have and where the missing ones are. The `lucky-charms` bot only goes for the missing ones and keeps each charm as it's picked up.
- `charmgive`: at Lucky with all 8 charms, unkeeps and gives them one at a time, then you pick your bracelet with `rotate <color>`. It stops if Lucky isn't there, or if he's thanking another player for charms (`charmgive force` gives anyway). Set `charm_rotate` to a colour to rotate the bracelet straight away.
- `sewers-in`: Chaos Sewers: go in through the bowl, find where you landed and walk to the sewers bot start room. Usage: `sewers-in / sewers-in stop`
- `tacoinfo`: Death Taco: what goes in each taco you can assemble and what it gives, also shown when the deathtaco bot ends.

### Fantasy areas

- `gmaster`: Talk to the Grand Master.
- `shankey`: shansabyks key to unlock door.
- `banu-help`: Mystic Cloak Helper Alias.
- `banu1`: Banu Step 1: search torch/get key.
- `banu2`: Banu Step 2: search trees/east with key from step 1.
- `banu3`: Banu Step 3: search pillar/fly/grab orb - orb 1.
- `banu4`: Banu Step 4: search fountain/get journal.
- `banu5`: Banu Step 5: search pathway/enter, the map follows you into the hidden alcove.
- `banu6`: Banu Step 6: chat with him/give journal to knight.
- `banu7`: Banu Step 7: open powder/sprinkle powder/enter.
- `banu8`: Banu Step 8: search ivy/get dynamite.
- `banu9`: Banu Step 9: ignite dynamite/drop dynamite.
- `banu99`: Banu Step 9 part 2: kill witch/search runes/get necklace - first tag.
- `banu10`: Banu Step 10: enter with necklace from step 9 part 2.
- `banu11`: Banu Step 11: search statues/fly/pry orb/get orb - orb 2.
- `banu12`: Banu Step 12: search sigil/north after giving orb 2 to guyahi.
- `guy1`: enters code word.
- `banshee-help`: Banshee Helper Alias.
- `banshee_fear`: fear guardians.
- `banshee_dispel`: dispel magic.
- `banshee_jar`: reads runes for code word.
- `winaxe`: Throwing axe game - plays, starts and throws 5 axes.
- `get-floaties`: Ganderei Cae: picks up floaties potion.
- `challenge_all`: Underdark arena: challenge grundar, sholan, crae, aranow, heorki, noeque, yoeln, ghoti and delundar.
- `startfishing`: start fishing.
- `stopfishing`: stop fishing.
- `fishlog`: show your fishing journal, after startfishing.
- `wsea`: Westersea mission helper: mission book, hand-ins, rep grind, guard work and the main line. wsea alone lists the commands. Usage: `wsea [command]`
- `run_uk`: undead knight book and hunt loop.
- `hell-help`: Rastafan Hell: list the hell commands and what they do.
- `hnext`: Rastafan Hell (Swirling Mists): one step toward the mountain, learning the week's exit names on the way, then scales the mountain.
- `hell`: Rastafan Hell: plane and this week's learned exit names. In the mists, n e s w u d send them (u n e head toward the mountain).
- `hellbot`: Rastafan Hell: start the hell stepper where you stand in the mists (+hell starts it from outside).
- `hellplane`: Rastafan Hell: say which plane you are on if hnext lost count. Usage: `hellplane <1-5>`
- `hellreset`: Rastafan Hell: forget the learned exit names and learn them again.
- `templecrystals`: Temple of Light: solves the crystal puzzle from the red platform (`getmarble rainbow` walks there and starts it). It reads the ring of crystals first, then moves all seven home, which takes about two minutes. Usage: `templecrystals`, or `templecrystals stop` to end it
- `hellclear`: Rastafan Hell: put n e s w u d and the exit words back to normal now (leaving the mists does it by itself).
- `ejars`: Elemental Planes: which of the 4 jars you carry, and whether the winds are open in an altar room.
- `luc`: Serinth 2.0 Lucanus pieces: checks your inventory and shows each piece, its boss and wanted, carried or had. The `+lucanus` bot goes after the wanted ones. `luc help` lists every command.
- `luc get`: add a piece to the wanted list. Usage: `luc get <piece|all>`
- `luc skip`: take a piece off the wanted list, the `+lucanus` bot leaves it alone. Usage: `luc skip <piece|all>`
- `luc have`: mark a piece you already have (shown HAVE), the `+lucanus` bot leaves it alone. Usage: `luc have <piece|all>`
- `luc farm`: Lucanus bot: go after every piece, the ones you have too, for more copies. On or off, saved.
- `luc next`: Lucanus bot: leave the boss it is on, it comes back to it after the other bosses.
- `luc reset`: want every Lucanus piece again, to run the whole set again.
- `crabpit`: Marble Plinths. Gets the crab shell if you have none, then crabwalks against the contestant and the champion. Once you beat the champion it does the queen's errand that makes the shell pristine. `crabpit shell` checks for the shell, `crabpit stop` ends it early

### Science areas

- `continue20`: enter lvl 20 continue code.
- `continue40`: enter lvl 40 continue code.
- `set20`: save yourself to level 20.
- `set40`: save yourself to level 40.
- `eat-caps1`: swallow one blue capsule for balangool crafts.
- `eat-caps2`: swallow blue and orange capsules.
- `eat-caps3`: swallow blue orange and green capsules.
- `gool`: make a balangool piece from 2 capsules or stones of one color, `gool <color>-<slot>` like `gool green-helmet` (green, orange or blue, armour, helmet, gloves or boots). Plain `gool` shows the help.

### Debugging

- `debug`: TinTin debug all on plus send echo.
- `debugoff`: turn off debug and send hook.
- `echo_on`: echo outbound sends without full debug.
- `mipdebug`: turn on MIP debug output (toggle mipdebug).
- `mipdebugoff`: turn off MIP debug output (toggle mipdebug).
- `.tickers`: list running tickers and the time left on each.

### Guild commands

**All guilds**

- `setup_3kdb_hpbar`: send hpconfig line for MIP hpbar per guild.

**Bard**

- `fillwater`: go to angel fountain in wayhaven and fill pitcher and glass with water.
- `clear_prots`: turn off all defenses.
- `maint`: keep picked defenses and songs up via the heartbeat, picks save with ld. Usage: `maint, maint <spell>, maint off/all/clear/list`
- `maint-help`: help for maint: commands, spell names and how it works.
- `vamp`: perform vampire - damage dealt to mob is returned as healing.
- `black`: perform black - causes mob to flee. Usage: `black <target>`
- `.itune`: perform invigorating tune - short term benefit which will differ for each person. Usage: `.itune <player>`
- `pd`: perform dirge - heal karma with a corpse.
- `ag`: perform amazing grace - reduce physical harm done to you.
- `om`: perform o muse - aura of protection.
- `rd`: cast focus the rainbow & perform rainbow of death.
- `rod`: perform rainbow of death & cast focus the rainbow.
- `lotb`: perform leader of the band.
- `itf`: perform into the fire - room damage.
- `ham_bot`: toggle hammer bot on & off.
- `rod_bot`: toggle rainbow of death bot on & off.
- `prots_spells`: cast all defensive spells.
- `prots_songs`: toggle defensive songs on & off - amazing grace & o muse.
- `prots_pfe`: cast protection from evil - defense against evil align mobs.
- `prots_pfg`: cast protection from good - defense against good align mobs.
- `prots_pfn`: cast protection from neutral - defense against neutral align mobs.
- `prots_pfc`: cast protection from frost - defense against ice damage.
- `prots_pfh`: cast protection from heat - defense against fire damage.
- `prots_mb`: cast mind blank - defense against mind damage.
- `prots_hs`: cast hardened skin - defense against edged damage.
- `prots_blink`: cast blink - enemy attacking you may end up missing.
- `prots_hr`: cast harmonic regeneration - health regeneration.
- `prots_grace`: perform amazing grace - reduce physical harm done to you.
- `prots_muse`: perform o muse - aura of protection.
- `buffup`: perform all song buffs for yourself or others. Usage: `buffup <player>`
- `blades`: perform blades dance.
- `critic`: perform caustic critic.
- `ebolt`: perform energy bolt.
- `es`: empowered strikes - weapon strikes do more damage.
- `reflex_clear`: remove every reflex you have set.
- `reflex_critic`: auto cast caustic critic whenever your SP is above &lt;sp&gt; - e.g. reflex_critic 800 fires at 801+ SP. Usage: `reflex_critic <sp>`
- `reflex_ow`: auto dirge a corpse (ow) whenever your karma drops below &lt;karma&gt; - e.g. reflex_ow 300 fires at 299 or less. Usage: `reflex_ow <karma>`
- `reflex_ma`: auto martial assault whenever your karma is above &lt;karma&gt; - e.g. reflex_ma 600 fires at 601+ karma. Usage: `reflex_ma <karma>`
- `reflex_soothe`: auto soothe whenever your SP drops below &lt;sp&gt; - e.g. reflex_soothe 300 fires at 299 or less. Usage: `reflex_soothe <sp>`
- `.skills`: show the bard skill tracker, .skills reset clears it. Usage: `.skills or .skills reset`

**Elemental**

- `blast`: give blast to current enemy - unbriefed. Usage: `blast <nob>`
- `blast2`: give blast to current enemy - briefed. Usage: `blast2 <mob>`
- `gs`: check escore.
- `gs2`: check escore2.
- `acid1`: set resolve & prismatic emission with acid damage.
- `blunt1`: set resolve & prismatic emission with blunt damage.
- `edged1`: set resolve & prismatic emission with edge damage.
- `electric1`: set resolve & prismatic emission with electric damage.
- `fire1`: set resolve & prismatic emission with fire damage.
- `ice1`: set resolve & prismatic emission with ice damage.
- `mind1`: set resolve & prismatic emission with mind damage.
- `poison1`: set resolve & prismatic emission with poison damage.
- `rad1`: set resolve & prismatic emission with radiation damage.
- `energy1`: set resolve & prismatic emission with energy damage.

**Fremen**

- `donate_water`: fill & donate litterjons at shimoom.
- `donate_water1`: run to shimoom & donate water - drops all corpses from coffin/freezer/cooler and dupes them with mask.
- `fai_water`: pauses bot and drops all corpses - waits for mask split and then fai's everything.
- `fskills`: see additional information on fremen skills.
- `fremCorpse`: fremen corpse handling preset one.
- `fremCorpse2`: fremen corpse handling preset two.
- `fskills-cheap`: fremen skills list cheap mode.
- `gxp-stats`: show gxp tracking stats.
- `fskill-train`: list captured fremen skills sorted by training cost.

**Gentech**

- `fill_cpc`: goes to the Central Power Core, transfers that much power and comes back. Usage: `fill_cpc <amount>`
- `heal_up`: goes to the Gentech infirmary, admits you and comes back once you are healed.
- `shields`: gentech shields routine.
- `gt-repair`: repair twice stabilize tactical on self or named target. Usage: `gt-repair optional target name`
- `timescan`: timescan clear set query then estimate minutes to reset from flux.
- `check_slide`: check hp sp cpc pu gates and set timeslide able flag.
- `grav_well`: smuggle inducer charge grav sequence for gravity well.

**Jedi**

- `weaponstats`: show light weapon mastery and guide lines.
- `setweaponmodetime`: set weapon mode timing.

**Juggernaut**

- `ff`: fire all nukes at current enemy.
- `cdef`: cdefend players from getting beat on. Usage: `cdef <party/player/show/clear>`
- `tj`: view toplists from assorted catagories. Usage: `tj <age/bdamage/bkill/cage/damage/gxp/jkills/recruits>`
- `stimheal1`: loop through coffin, freezer and cooler for a corpse to heal stim.
- `stimheal2`: same as stimheal1 except will pause stepper if no corpses.
- `su1`: dismiss & resummon support mech into defend mode.
- `su2`: switch support mech to assault fire & defend mech.
- `su3`: switch support mech to assault electric & defend mech.
- `summonmech`: summon a new support mech & into assault fire.
- `sd`: switch support mech into defend mode.
- `jugg_report`: echo gxp, mount locks, missiles fired, clan powers used and support and truck levels gained from tracked rounds.
- `reset_tracking`: clear the gxp, mount and guild counts used by jugg_report.
- `support_defense`: preset support mech to armor repair defend then support reset status.
- `support_offense`: preset support mech to powerplant mount assault fire then reset status.
- `donateSupport`: parse juggs2 list and donate support type to low-stim online juggs. Usage: `donateSupport optional type word default airdrop`

**Knight**

- `battlecry`: use a random battlecry from your list, or the guild default if it's empty.
- `battlecry+`: add a battlecry to your list. Usage: `battlecry+ <text>`
- `battlecry-`: remove a battlecry by its number. Usage: `battlecry- <number>`
- `battlecry-list`: show your battlecry list.

**Mage**

- `str_party`: cast giant strength & strength on each party member.
- `prots_mb`: cast mindblank.
- `prots_pa`: cast prismatic aura.
- `prots_ps`: cast prismatic sphere.
- `prots_MG`: cast major globe.
- `prots_mg`: cast minor globe.
- `prots_ms`: cast magnificent shield.
- `prots_pfe`: swap to protection from evil: removes protection from good from your contingencies, depletes it, casts evil and puts back the same kind of contingency (maint moves its pick over too).
- `prots_pfg`: swap to protection from good: removes protection from evil from your contingencies, depletes it, casts good and puts back the same kind of contingency (maint moves its pick over too).
- `prots_rs`: cast rhino skin.
- `prots_ss`: cast stoneskin.
- `prots_shield`: cast shield.
- `prots_armor`: cast armor.
- `prots_blink`: cast blink.
- `clear_def`: clear contingencies and turn off defenses.
- `activate_sconfig`: activate summon config.
- `clear_sconfig`: clear summon config.
- `ms`: setup summon config. Usage: `ms <config> OR ms <#/golem/a/d> - Ex: 'ms 5a' or 'ms golema' - see 'ms-help'`
- `ms-help`: help for ms: shortcuts, building your own summon config and related commands.
- `castper`: setup perform with a single target damage spell. Usage: `castper' alone will show options - castper <option>`
- `msc`: quick-set summon config digits and golem lines. Usage: `msc two digit pairs then width tokens see mage summoning aliases`
- `gc_ss`: setup stoneskin with greater contingency.
- `gc_mg`: setup major globe with greater contingency.
- `gc_shield`: setup shield with greater contingency.
- `gc_armor`: setup armor with greater contingency.
- `gc_pfg`: swap to protection from good, kept up by greater contingency (removes evil first).
- `gc_pfe`: swap to protection from evil, kept up by greater contingency (removes good first).
- `gc_mantle`: setup mantle with greater contingency, with your mantle_cmd focus if set (see `maint-help`).
- `gc_ps`: setup prismatic sphere with greater contingency.
- `c_rs`: setup rhino skin with contingency.
- `c_mg`: setup minor globe with contingency.
- `c_shield`: setup shield with contingency.
- `c_mshield`: setup magnificent shield with contingency.
- `c_armor`: setup armor with contingency.
- `c_pfg`: swap to protection from good, kept up by contingency (removes evil first).
- `c_pfe`: swap to protection from evil, kept up by contingency (removes good first).
- `c_blur`: setup blur with contingency.
- `c_blink`: setup blink with contingency.
- `c_invis`: setup invisibility with contingency.
- `clear_align`: clear prot-good and prot-evil flags in defs before recasting.
- `clear_prots`: remove entire defs table used by mage defense tracking.
- `maint`: keep picked defenses up via the heartbeat, maint setup also sets their contingencies. Usage: `maint setup, maint, maint <spell>, maint default/off/all/clear/list`
- `maint-help`: help for maint: commands, spell names and how it works.
- `summon_types`: print summon roster by slot with scroll panels.
- `summon_select`: pick summon for strategy list menu off clear or monster key. Usage: `summon_select key or off or clear or empty for menu`
- `summon_str`: giant strength on each summon stack self and golem.

**Necromancer**

- `teleport set`: set necromancer teleport anchor.
- `teleport`: necromancer teleport to saved teleport anchor.
- `preserve_remains`: preserve remains workflow.
- `topup`: top up reagents or supplies run. It buys everything but bloodmoss. When your familiar says it needs more of a reagent, 3kdb marks that reagent as out straight away, instead of waiting for the health bar.
- `maskNP`: mask corpse NP quick macros. Usage: `maskNP width and digit suffixes see necro aliases`
- `conjureUndead`: conjure undead.
- `qtNP`: quick teleport necro preset.
- `qtNPc`: qatrance coffin unwrap then preserve absorb. Usage: `qtNPc with no args uses defaults or give corpse count`
- `qtNPf`: qatrance freezer deslab then preserve absorb. Usage: `qtNPf with no args uses defaults or give corpse count`
- `qtNPcl`: qatrance cooler uncooler then preserve absorb. Usage: `qtNPcl with no args uses defaults or give corpse count`
- `check_chest`: necromancer chest check helper.
- `power`: send mud power and parse levels into client tables.
- `powers`: send mud powers and parse levels into client tables.
- `dsave_report`: necromancer death save report: how many kills needed a death save and how many did not, then NP and death saves for each mob that needed one, most NP first. Saves on a mob that hasn't died yet (you died or left it) show as not killed, and a kill only counts the saves taken against that mob.
- `iprime_tracker`: invoke prime success/fail counts. Usage: `iprime_tracker or iprime_tracker reset`
- `circle_tracker`: next circle % per round by attack, up to circle 59. Turn on with toggle circle_tracker. It turns itself off at tier I and up. Usage: `circle_tracker or circle_tracker reset`
- `comt`: switch invoke damage types with comtrance. Usage: `comt <damage type>`

**Priest**

- `bless_party`: bless whole party chain.
- `fftouch`: faithful touch routine.
- `gxp_reset`: reset priest gxp and round tracking counters.
- `hp_monitor`: set party heal threshold as fraction of max hit points. Usage: `hp_monitor whole number meaning percent of max`
- `sp_monitor`: set party radiance threshold as fraction of max spell points. Usage: `sp_monitor whole number meaning percent of max`
- `buff`: cast bless and beneficence on a player. Usage: `buff <player>`
- `buff_party`: cast bless and beneficence on each party member.

**Psicorps**

- `usep`: use selected psicorps power.
- `psi_donate`: donate psi resource run.
- `maint`: keep picked psicorps powers up via the heartbeat. Usage: `maint, maint <power>, maint off/all/clear/list`
- `maint-help`: help for maint: commands, power names and how it works.
- `refill_apump`: refill astral pump flow.
- `track_regen`: track psi regen stats.
- `track_regen_reset`: reset psi regen tracker.
- `gxp_reset`: reset psicorps gxp tracker.
- `reset_pw_tracking`: reset power word tracking.
- `start_pw_tracking`: start power word tracking.
- `stop_pw_tracking`: stop power word tracking.
- `gs_powers`: after gs add tracker entries for powers you already have.
- `aa_swap`: swap animal affinity implant to named affinity. Usage: `aa_swap affinity name`

**Sii**

- `gxp_reset`: reset sii gxp tracker.

[Back to top](#3kdb-manual)
