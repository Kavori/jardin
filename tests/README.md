# Tests of Jardin

This folder holds two checks that you can run on your machine, and a driver that runs real agent sessions in a virtual machine. Nothing in this folder is installed with the set. [The test report](../docs/test-report.md) has the results for 1.0.0.

## What runs on your machine

You need macOS or Linux, Python 3.9 or later, and Git. You need no account and no virtual machine.

```sh
python3 tests/check_set.py --complete
python3 tests/test_driver.py
```

- `check_set.py` checks the texts of the set: limits, front matter, paths, the 26 items, licences and forms. The last line ends with `0 errors`.
- `test_driver.py` tests the rules, the proxy and the driver. It has 28 tests. Nine of them need the virtual machine, and your machine skips them. The last line is `OK (skipped=9)`.

## What needs the virtual machine

The agent sessions run in a virtual machine of [Lima](https://lima-vm.io). You need:

- A Mac with Apple silicon. `sessions/machine.yaml` uses `vmType: vz` and an arm64 image.
- Lima 2.3 or later. The definition asks for 4 processors, 6 GiB of memory and a disk of at most 30 GiB.
- An account for Claude Code, for Grok Build, or for both.

### Know the risks first

- **The logins are real.** A session, or the install script of a package, can read the login of its own test home. Use a test account when you can.
- **The sessions use your paid account.** The driver stops at 60 sessions. `LIMIT` in `sessions/drive.py` holds that number.
- **`install.sh` pipes two remote scripts into `bash`,** one for each product. It checks the signature and the checksum of Claude Code after that. For Grok Build, it only prints the checksum, because no signature was known.
- **The driver approves commands without you.** The rules in `sessions/approve.py` read the text of a command and cannot see everything that a script does. The users and the firewall of the machine are the protection.
- **The machine is not a perfect wall.** A fault in Lima or in the virtualization of macOS could let a program out. A program that becomes `root` in the machine can reach your local network.
- **The records can hold account data.** Do not publish the folder `runs`.

### How the machine is closed

| Choice | Reason |
|---|---|
| No mount, no forwarded port, no forwarded SSH agent | A session finds no file and no key of your Mac |
| `hostLoopback: false` | A session cannot reach a service on the loopback of your Mac |
| A firewall in the machine that drops what no rule permits | Your Mac also has an address in the local network |
| A proxy that opens only the named hosts of each product | The users of the sessions have no other way out |
| The users `claude`, `grok` and `inspect`, with no `sudo` | A session cannot change the driver, the rules, the records or the other product |

### Run a session

The tests of 1.0.0 used this procedure. The commands that copy the repository are new on this page, and nobody has run them yet.

1. Give the machine a Lima folder of its own, so that these commands cannot reach your other machines. Set the variable again in each new terminal:

   ```sh
   export LIMA_HOME="$HOME/.lima-jardin"
   ```

2. Create and start the machine, from the root of this repository:

   ```sh
   limactl create --tty=false --name jardin-test tests/sessions/machine.yaml
   limactl start --tty=false jardin-test
   ```

3. Copy the repository into the machine:

   ```sh
   git archive --format=tar --prefix=jardin/ -o jardin.tar HEAD
   limactl copy jardin.tar jardin-test:/home/driver/
   limactl shell --workdir /home/driver jardin-test tar -xf jardin.tar
   ```

4. Install the programs, and run the driver tests before any login, because they empty the test homes:

   ```sh
   limactl shell --workdir /home/driver/jardin jardin-test bash tests/sessions/install.sh
   limactl shell --workdir /home/driver/jardin jardin-test python3 tests/sessions/drive.py prepare
   limactl shell --workdir /home/driver/jardin jardin-test python3 tests/test_driver.py
   ```

5. Sign in. Stop when the address in the terminal is not on `claude.ai` or `accounts.x.ai`:

   ```sh
   limactl shell --workdir /home/driver/jardin jardin-test python3 tests/sessions/drive.py login claude
   ```

6. Open a shell in the machine, build a test repository, install the set, and start a session:

   ```sh
   limactl shell --workdir /home/driver/jardin jardin-test
   python3 tests/sessions/drive.py repo semilla claude/semilla
   python3 tests/sessions/drive.py set on
   python3 tests/sessions/drive.py start claude my-first-test semilla "/jardin"
   ```

7. Answer as the maintainer. The file `KEY.md` of the test repository has the answers and the expected result:

   ```sh
   python3 tests/sessions/drive.py turn my-first-test "Yes to every proposal."
   ```

The comment at the top of `sessions/drive.py` lists every command. The records are in `/home/driver/runs/<label>/`.

### Clean up

1. In the machine, sign out of each product that you signed in to. The driver does not show the output of the product, because it can name your account:

   ```sh
   python3 tests/sessions/drive.py logout claude
   python3 tests/sessions/drive.py logout grok
   ```

2. End the sessions in the settings of your accounts. The documentation does not say that a sign-out ends the token on the server.
3. On your Mac, delete the machine:

   ```sh
   limactl stop jardin-test
   limactl delete jardin-test
   limactl list
   ```

4. When `limactl list` shows no machine, remove the folder `~/.lima-jardin` and the file `jardin.tar`.

## The files

| Path | Content |
|---|---|
| `check_set.py` | The check of the set |
| `test_driver.py` | The tests of the driver, of its rules and of its proxy |
| `sessions/machine.yaml`, `sessions/install.sh` | The virtual machine and its programs |
| `sessions/drive.py` | The driver of the sessions |
| `sessions/approve.py` | The rules that answer the permission prompts |
| `sessions/proxy.py` | The proxy |
| `sessions/repos.py`, `sessions/repos/` | The throwaway repositories, each with its answer key `KEY.md`. The people and the products in them are invented |
