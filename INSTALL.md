# Install Jardin 1.2.0

You install the set one time for your user, by hand. It then works in every repository on your machine. Do not copy it into a repository.

## What you need

- Git, and a terminal on macOS or Linux. On macOS, agent sessions ran only in Kiro.
- Claude Code, Grok Build, Antigravity or Kiro.
- A network connection, for the clone.

Clone the repository at the version that you want:

```sh
git clone https://github.com/Kavori/jardin
git -C jardin checkout v1.2.0
JARDIN="$PWD/jardin"
```

In the steps, `$JARDIN` is the path of that clone. A new terminal does not know it, so set it again there. For a clone that you have already, see "Update".

## 1. Remove an older version

Skip this step for a first installation. A copy over an old folder keeps files that the new version no longer has.

List the folders of the set first:

```sh
find ~/.claude/skills/ ~/.agents/skills/ ~/.kiro/skills/ -maxdepth 1 \( -name jardin -o -name 'jardin-*' \)
```

`find` reports an error for a folder that you do not have. That is not a problem. When the list holds only folders of this set, remove them:

```sh
find ~/.claude/skills/ ~/.agents/skills/ ~/.kiro/skills/ -maxdepth 1 \( -name jardin -o -name 'jardin-*' \) -exec rm -r {} +
```

## 2. Copy the 17 folders

Use the row of each product that you work with. The 17 folders stay side by side, because the skills read each other by relative paths.

| Product | Folder | Checked with |
|---|---|---|
| Claude Code | `~/.claude/skills/` | 2.1.358, in a session |
| Grok Build, terminal | `~/.claude/skills/` when you also use Claude Code. Otherwise `~/.agents/skills/` | 1.0.112, in a session |
| Grok Build, desktop | `~/.agents/skills/` | Not tested. The folder comes from its documentation |
| Antigravity | `~/.agents/skills/` | Not tested. The folder comes from its documentation |
| Kiro CLI from 3.7.1, and the current Kiro IDE | `~/.agents/skills/` | On macOS. CLI 3.14.0: all 17 skills loaded, and one session ran `jardin-products`. IDE 1.7.76: its code scans this folder and `~/.kiro/skills/`, and its log recorded a scan of a skill in this folder. No session of the IDE ran Jardin from it |
| An older Kiro that does not read `~/.agents/skills/` | `~/.kiro/skills/` | On macOS. CLI 3.14.0 and IDE 1.7.76: sessions ran Jardin 1.1.0 from this folder. No older version was tested |

These commands are for `~/.claude/skills`. For another folder, replace that path in the copy, and in the count and the comparison of step 3:

```sh
mkdir -p ~/.claude/skills
cp -R "$JARDIN"/skills/* ~/.claude/skills/
```

Grok Build reads both `~/.claude/skills/` and `~/.agents/skills/`. When you need both folders, put the same version into each one.

For Kiro, use one of its two folders and not both. In its CLI, a skill in `~/.kiro/skills/` wins over the skill with the same name in `~/.agents/skills/`, so an old copy there hides the new one. Step 1 removes it. The CLI does not read `~/.claude/skills/`.

## 3. Check the installation

1. Count the folders. The answer is 17:

   ```sh
   ls -d ~/.claude/skills/jardin ~/.claude/skills/jardin-* | wc -l
   ```

2. Compare the copy with the clone. No line of the output starts with `diff`, and none names a folder of the set. Lines that start with `Only in` name your other skills:

   ```sh
   diff -r "$JARDIN/skills" ~/.claude/skills
   ```

3. Start a new session of your product. In Claude Code, type `/jardin`: the command appears. In Grok Build, run `grok inspect`: it lists the 17 names. In Kiro CLI, type `/`: the list of commands names `jardin`. In Kiro IDE, the panel "Agent Steering & Skills" lists it with your global skills. In Antigravity, look for the skill `jardin` in the product. Nobody tested this in Antigravity.

## Update

```sh
git -C "$JARDIN" fetch --tags
git -C "$JARDIN" checkout <new tag>
```

Then do steps 1 to 3 again. Step 1 removes the old copy.

## Start it

Open your agent product at the root of a repository, and ask for the preparation. In Claude Code and in Grok Build, type `/jardin`. In another product, write "Prepare this repository with Jardin".

The agent can start the skill when you ask for it. It does not start a preparation by itself. It first gives a report, and it changes nothing before you answer.

To examine a repository that is already prepared, ask for `jardin-check`. It changes nothing.

## Remove it

Run step 1. The files that a preparation wrote stay in your repositories, because they belong to them.
