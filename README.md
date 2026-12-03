<p align="center">
  <img src="https://raw.githubusercontent.com/GomelHawk/VeroPlugins/main/assets/banner.png"
       alt="VeroPlugins: VeroDiff, VeroDotto, VeroRunto, VeroInserto, VeroScritto, VeroCopiato, VeroVerto, VeroTorno, VeroToDo and VeroMemo - one marketplace for every Vero plugin for Claude Code"
       width="900">
</p>

<p align="center">
  <a href="https://github.com/GomelHawk/VeroPlugins/actions/workflows/ci.yml"><img src="https://github.com/GomelHawk/VeroPlugins/actions/workflows/ci.yml/badge.svg" alt="CI status"></a>
  <a href="https://github.com/GomelHawk/VeroPlugins/blob/main/LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue.svg" alt="MIT licence"></a>
  <img src="https://img.shields.io/badge/Claude%20Code-marketplace-8a63d2.svg" alt="Claude Code marketplace">
</p>

Ten small add-ons for Claude Code, made by one author. Each does one thing well: see what
Claude changed and undo it, let Claude read your office documents, run a suggested command
in one click, pick a file from a tree, edit a file beside the prompt, copy a reply clean,
translate what you copied, jump back to an earlier prompt, keep a to-do list, see what
Claude remembers. Add VeroPlugins once, then install whichever you need.

## Add VeroPlugins

Inside Claude Code, type this on its own line and press Enter:

```
/plugin marketplace add GomelHawk/VeroPlugins
```

Wait for `✔ Successfully added marketplace: vero-plugins`. This is done once; every
plugin below installs from it. In the desktop app, where `/plugin` does not run: click
**+** next to the prompt box, then **Plugins**, **Add marketplace**, and enter
`GomelHawk/VeroPlugins`. From a terminal, `claude plugin marketplace add GomelHawk/VeroPlugins`
does the same.

## The plugins

| Plugin | What it does | Install |
| :-- | :-- | :-- |
| <a href="https://github.com/GomelHawk/VeroDiff"><img src="https://raw.githubusercontent.com/GomelHawk/VeroPlugins/main/assets/vero-diff.png" width="260" alt="VeroDiff - One turn, one diff."></a> | See exactly what Claude changed on each turn, as a real diff in a side pane, and undo it. | `/plugin install vero-diff@vero-plugins` |
| <a href="https://github.com/GomelHawk/VeroDotto"><img src="https://raw.githubusercontent.com/GomelHawk/VeroPlugins/main/assets/vero-dotto.png" width="260" alt="VeroDotto - Read true. Spend less."></a> | Claude reads docx, pdf, spreadsheets and OpenDocument files as clean markdown, with fewer tokens. | `/plugin install vero-dotto@vero-plugins` |
| <a href="https://github.com/GomelHawk/VeroRunto"><img src="https://raw.githubusercontent.com/GomelHawk/VeroPlugins/main/assets/vero-runto.png" width="260" alt="VeroRunto - Click. Run. Done."></a> | **Copy** and **Run** buttons after every `!` command Claude suggests; Run goes through Claude Code's own Bash tool, under your permission rules. | `/plugin install vero-runto@vero-plugins` |
| <a href="https://github.com/GomelHawk/VeroInserto"><img src="https://raw.githubusercontent.com/GomelHawk/VeroPlugins/main/assets/vero-inserto.png" width="260" alt="VeroInserto - From tree to prompt."></a> | Type `@@` in the prompt, pick a file or folder from your project tree, and its `@path` lands at the cursor. | `/plugin install vero-inserto@vero-plugins` |
| <a href="https://github.com/GomelHawk/VeroScritto"><img src="https://raw.githubusercontent.com/GomelHawk/VeroPlugins/main/assets/vero-scritto.png" width="260" alt="VeroScritto - Edit in place."></a> | Open a file in a small editor beside the prompt, change what you need, save, and keep talking to Claude. | `/plugin install vero-scritto@vero-plugins` |
| <a href="https://github.com/GomelHawk/VeroCopiato"><img src="https://raw.githubusercontent.com/GomelHawk/VeroPlugins/main/assets/vero-copiato.png" width="260" alt="VeroCopiato - Copy it clean."></a> | **copy as raw text** and **copy as markdown** buttons under every quote and code block in Claude's reply: no quote bars, stars or broken lines in what you paste. | `/plugin install vero-copiato@vero-plugins` |
| <a href="https://github.com/GomelHawk/VeroVerto"><img src="https://raw.githubusercontent.com/GomelHawk/VeroPlugins/main/assets/vero-verto.png" width="260" alt="VeroVerto - The shift is swift."></a> | Copy text in a fullscreen session and a row of language buttons appears above the prompt; one click shows the translation in a panel. | `/plugin install vero-verto@vero-plugins` |
| <a href="https://github.com/GomelHawk/VeroTorno"><img src="https://raw.githubusercontent.com/GomelHawk/VeroPlugins/main/assets/vero-torno.png" width="260" alt="VeroTorno - Find. Click. Go."></a> | Type `~~` for a list of your prompts in this session, each with the start of Claude's answer; **Go** takes the chat straight back to one. | `/plugin install vero-torno@vero-plugins` |
| <a href="https://github.com/GomelHawk/VeroToDo"><img src="https://raw.githubusercontent.com/GomelHawk/VeroPlugins/main/assets/vero-todo.png" width="260" alt="VeroToDo - Noted. Done."></a> | Type `todo:` and a task in the prompt to put it on your to-do list instead of sending it; `##` shows the list, with **Done** and **Remove** on each task. | `/plugin install vero-todo@vero-plugins` |
| <a href="https://github.com/GomelHawk/VeroMemo"><img src="https://raw.githubusercontent.com/GomelHawk/VeroPlugins/main/assets/vero-memo.png" width="260" alt="VeroMemo - Mind the memory."></a> | `/vero-memo` lists the memory files Claude Code loaded and the notes it reads on demand, with their sizes; two buttons ask Claude to update or remove one. | `/plugin install vero-memo@vero-plugins` |

Type the install command on its own line, press Enter, then restart Claude Code. In the
desktop app, pick the plugin under **Plugins** → **Add plugin** instead. Each plugin's own
page explains what it does in detail, with its options and answers to common questions.

## Which one do I need?

- Claude edited files and you want to review or undo a turn → **VeroDiff**
- You give Claude Word, Excel, PowerPoint or PDF files → **VeroDotto**
- Claude keeps asking you to run commands like `! gh auth login` → **VeroRunto**
- You type file paths after `@` from memory and would rather pick them from a tree → **VeroInserto**
- A file needs two words changed and asking Claude is the long way round → **VeroScritto**
- You copy Claude's drafts into mail, chat or Jira and clean up the quote bars and stars by hand → **VeroCopiato**
- You would rather read a long answer, or send it on, in another language → **VeroVerto**
- You scroll back through a long session to find what you asked an hour ago → **VeroTorno**
- Small jobs turn up while you work with Claude and you want them written down without leaving the chat → **VeroToDo**
- You wonder what Claude has been told to remember, and want an old note fixed or gone → **VeroMemo**

They are independent: install one, two or all ten.

## Installed one of these some other way?

Every Vero plugin installs from VeroPlugins only. A copy that came from anywhere else
pauses and shows, above the prompt, the buttons with the exact commands that move it
here. Press them one after another, pressing Enter after each, then restart Claude Code.
Nothing you made is lost: VeroDiff keeps its history of changes, VeroDotto keeps its
converted documents.

## Updating

```
/plugin marketplace update vero-plugins
/plugin update <plugin>@vero-plugins
```

Then restart Claude Code. Updates do not happen by themselves, and Claude Code does not
tell you a new version exists; each plugin's GitHub Releases page says what changed.

## Why only here?

Each plugin checks where it was installed from. A copy from anywhere else pauses and
shows the commands to move it here, so everyone runs the version that is tested and
updated in one place. A plugin removed from this list keeps working as installed; it
just gets no more updates.

## Want to know when Claude needs you?

That is a different tool's job: [TintaView](https://github.com/GomelHawk/TintaView), by the
same author. Your keyboard, mouse and headset lighting and a tray icon show what your coding
agent is doing - idle, working, or waiting for you - with a sound when it needs your
approval, a notification when it is done, and a panel with your usage limits. It is a
separate app, not a plugin, and works beside every Vero plugin.

## Requirements

Claude Code with plugin support, in the terminal or the desktop app. Each plugin's own
page lists anything else it needs.

## License

MIT, every plugin.
