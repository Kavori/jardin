"""Check the texts of the set: limits, front matter, paths, the 26 items, licences and the forms of the standards.

Usage: python3 tests/check_set.py [--complete]

A path to a skill in PENDING is reported and is no error. With --complete it is an error.
"""

import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SKILLS = os.path.join(ROOT, "skills")
STANDARDS = ["sql-tables", "http-api", "layering", "comments", "titles"]
NAMES = ["jardin"] + ["jardin-" + n for n in [
    "check", "environment", "run-skill", "tests", "mutation", "tools", "instructions", "conventions", "design",
    "products", "skills"] + ["standard-" + s for s in STANDARDS]]
PENDING = []
OWNERS = {
    "jardin-environment": [1, 2, 3, 4, 5, 8, 24], "jardin-tests": [6, 7, 9, 10], "jardin-mutation": [11],
    "jardin-tools": [12, 13], "jardin-instructions": [14, 17, 19, 20], "jardin-run-skill": [15],
    "jardin-conventions": [16], "jardin-design": [18], "jardin-products": [21, 22, 23], "jardin-skills": [25, 26]}
REQUIRED = {1, 2, 3, 4, 5, 6, 7, 8, 12, 14, 15, 16, 17, 18, 19, 21, 22, 24}


def read(path):
    """Return the text of a file."""
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def front_matter(text):
    """Return the fields of the front matter."""
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    fields = {}
    for line in match.group(1).split("\n") if match else []:
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip().strip('"')
    return fields


def check_skill(name, errors):
    """Check the entry file of one skill."""
    path = os.path.join(SKILLS, name, "SKILL.md")
    text = read(path)
    fields = front_matter(text)
    lines = text.count("\n")
    limit = 150 if name == "jardin" else 200
    if lines >= limit:
        errors.append("%s: %d lines, the limit is fewer than %d" % (name, lines, limit))
    if fields.get("name") != name:
        errors.append("%s: the name in the front matter is %r" % (name, fields.get("name")))
    size = len(fields.get("description", ""))
    if not 0 < size < 250:
        errors.append("%s: the description has %d characters" % (name, size))
    if fields.get("disable-model-invocation", "false").lower() != "false":
        errors.append("%s: an agent cannot start it when a person asks" % name)


def check_paths(path, text, errors, pending):
    """Check each path of the set that a file names, relative to its folder."""
    for target in re.findall(r"`((?:\.\./)+jardin[a-z-]*/[^`\s]*|references/[^`\s]+)`", text):
        full = os.path.normpath(os.path.join(os.path.dirname(path), target))
        if os.path.exists(full):
            continue
        where = "%s: %s" % (os.path.relpath(path, ROOT), target)
        owner = os.path.relpath(full, SKILLS).split(os.sep)[0]
        (pending if owner in PENDING else errors).append(where)


def check_text(path, text, errors):
    """Check the words that no text of the set holds."""
    where = os.path.relpath(path, ROOT)
    if "\u2014" in text:
        errors.append("%s: an em dash" % where)
    for word in ["FILL-ME", "TBD", "TODO:", "<placeholder>"]:
        if word in text:
            errors.append("%s: the placeholder %s" % (where, word))


def check_list(errors):
    """Check the 26 items: the parts of each one, its level and its owner."""
    text = read(os.path.join(SKILLS, "jardin", "references", "list.md"))
    items = re.findall(r"^### (\d+)\. .+?\n(.*?)(?=^##|\Z)", text, re.M | re.S)
    if [int(n) for n, _ in items] != list(range(1, 27)):
        errors.append("list.md: the items are not 1 to 26")
    owners = {i: name for name, numbers in OWNERS.items() for i in numbers}
    for number, body in items:
        number = int(number)
        for part in ["Form", "Level", "Proof", "Source", "Skill"]:
            if "- **%s:** " % part not in body:
                errors.append("list.md: item %d has no %s" % (number, part))
        if ("**Level:** Required" in body) != (number in REQUIRED):
            errors.append("list.md: the level of item %d" % number)
        if "`../../%s/SKILL.md`" % owners.get(number) not in body:
            errors.append("list.md: the owner of item %d" % number)


def version():
    """Return the version of the set."""
    return read(os.path.join(SKILLS, "jardin", "VERSION")).strip()


def check_version(errors):
    """Check each place that repeats the version of the set."""
    number = version()
    places = [
        ("README.md", "**Status:** version %s." % number, 1), ("INSTALL.md", "# Install Jardin %s\n" % number, 1),
        ("INSTALL.md", "checkout v%s\n" % number, 1),
        ("docs/manifesto/jardin-%s.md" % number, "# Jardin %s: the specification\n" % number, 1),
        ("README.md", "docs/manifesto/jardin-%s.md" % number, 1), ("AGENTS.md", "docs/manifesto/jardin-%s.md" % number, 1),
        ("skills/jardin/references/report.md", "# Jardin %s: report for " % number, 1),
        ("skills/jardin/references/hand-over.md", "# Jardin %s: hand over for " % number, 1),
        ("skills/jardin/references/hand-over.md", "\nJardin %s, 20" % number, 1),
        ("skills/jardin-conventions/references/observed-rule.md", "Recommended by Jardin %s," % number, 1)]
    for name, text, count in places:
        path = os.path.join(ROOT, *name.split("/"))
        if not os.path.exists(path) or read(path).count(text) != count:
            errors.append("%s: it does not hold %r one time" % (name, text.strip()))
    first = re.search(r"^## (.+)$", read(os.path.join(ROOT, "CHANGELOG.md")), re.M)
    if not first or first.group(1) != number:
        errors.append("CHANGELOG.md: the first section is not %s" % number)


def plain(text):
    """Return a cell of the manifesto or a line of the list without its bold marks and its last period."""
    return re.sub(r"\s+", " ", text.replace("**", "")).strip().rstrip(".")


def check_manifesto(errors):
    """Compare the title, the form, the level and the proof of each item with the manifesto."""
    path = os.path.join(ROOT, "docs", "manifesto", "jardin-%s.md" % version())
    source = read(path) if os.path.exists(path) else ""
    text = read(os.path.join(SKILLS, "jardin", "references", "list.md"))
    rows = re.findall(r"^\| (\d+) \| \*\*(.+?)\*\* ?(.*?) \| (Required.*?|Recommended.*?) \| (.+) \|$", source, re.M)
    if [int(row[0]) for row in rows] != list(range(1, 27)):
        errors.append("the manifesto: the 26 items were not found")
    for number, title, form, level, proof in rows:
        match = re.search(r"^### %s\. (.+)\n\n- \*\*Form:\*\* (.+)\n- \*\*Level:\*\* (.+)\n- \*\*Proof:\*\* (.+)$" % number,
                          text, re.M)
        for name, ours, theirs in zip(["title", "form", "level", "proof"], match.groups() if match else [""] * 4,
                                      [title, form, level, proof]):
            if plain(ours) != plain(theirs):
                errors.append("list.md: the %s of item %s is not that of the manifesto" % (name, number))


def check_examples(errors):
    """Check that each example has one line for each of the 26 items."""
    for name, count in [("report.md", 1), ("hand-over.md", 2)]:
        text = read(os.path.join(SKILLS, "jardin", "references", name))
        blocks = [b for b in re.findall(r"```markdown\n(.*?)```", text, re.S) if b.startswith("# ")]
        if len(blocks) != count:
            errors.append("%s: %d examples, %d expected" % (name, len(blocks), count))
        for block in blocks:
            numbers = [int(n) for n in re.findall(r"^\| (\d+) \| ", block.split("## Mutations")[0], re.M)]
            if numbers != list(range(1, 27)):
                errors.append("%s: an example does not have the items 1 to 26" % name)


def check_standard(name, errors):
    """Check the forms that the skill of a standard keeps for a review."""
    text = read(os.path.join(SKILLS, name, "SKILL.md"))
    for start in ["Test: ", "Weight: "]:
        if len(re.findall("^" + start, text, re.M)) != 1:
            errors.append("%s: not one line that starts with %r" % (name, start))
    if text.count("../jardin-conventions/references/principle-") < 4:
        errors.append("%s: does not name the four principles" % name)
    if re.search(r"\.crisol|crisol (start|stage-done|record|test-)|crisol/references", text):
        errors.append("%s: names a command or a file of Crisol" % name)


def check_licences(path, text, errors):
    """Check that a text from pstack has the notice of pstack in the references folder of its own skill."""
    if not os.path.basename(path).startswith("principle-") and not re.search(r"\b(adapted from|adapts) .*pstack \d", text):
        return
    skill = os.path.relpath(path, SKILLS).split(os.sep)[0]
    if not os.path.exists(os.path.join(SKILLS, skill, "references", "LICENSE-pstack")):
        errors.append("%s: no LICENSE-pstack in the references of its skill" % os.path.relpath(path, ROOT))


def check_own_licence(errors):
    """Check that an installed set and a copied interrogate carry the licence of Jardin."""
    for parts in [("jardin", "LICENSE"), ("jardin-skills", "references", "LICENSE")]:
        path = os.path.join(SKILLS, *parts)
        if not os.path.exists(path) or read(path) != read(os.path.join(ROOT, "LICENSE")):
            errors.append("%s: absent, or not equal to LICENSE at the root" % os.path.relpath(path, ROOT))


def check_model(errors):
    """Check the skill that Jardin writes into a repository: an agent can start it, and it carries its licence."""
    folder = os.path.join(SKILLS, "jardin-skills", "references")
    text = read(os.path.join(folder, "interrogate.md"))
    fields = front_matter(text)
    if fields.get("name") != "interrogate":
        errors.append("interrogate.md: the name is not interrogate")
    if fields.get("disable-model-invocation", "false").lower() != "false":
        errors.append("interrogate.md: an agent cannot start it by itself")
    if not 0 < len(fields.get("description", "")) < 250:
        errors.append("interrogate.md: the description is empty, or it has 250 characters or more")
    if text.count("\n") >= 120:
        errors.append("interrogate.md: 120 lines or more")
    if "`LICENSE-pstack`" not in text or "`LICENSE`" not in text:
        errors.append("interrogate.md: it does not name both notices")
    if "adapts `interrogate`, `arena` and `in-your-own-words` of pstack" not in text:
        errors.append("interrogate.md: it does not say from which skills it is adapted")
    if "jardin" in text.lower() or "crisol" in text.lower():
        errors.append("interrogate.md: it names Jardin or Crisol, and it must work without them")


def main(argv):
    """Run every check and print the result."""
    errors, pending = [], []
    present = sorted(d for d in os.listdir(SKILLS) if os.path.isdir(os.path.join(SKILLS, d)))
    for name in NAMES:
        if name not in present and name not in PENDING:
            errors.append("%s: absent" % name)
        if name in present and name in PENDING:
            errors.append("%s: present, and still in PENDING" % name)
    errors += ["%s: not a skill of the set" % name for name in present if name not in NAMES]
    for name in [n for n in NAMES if n in present]:
        check_skill(name, errors)
        if name.startswith("jardin-standard-"):
            check_standard(name, errors)
    for base, _, files in os.walk(SKILLS):
        for file_name in files:
            path = os.path.join(base, file_name)
            if not (file_name.endswith(".md") or file_name in ("VERSION", "LICENSE", "LICENSE-pstack")):
                errors.append("%s: not a text of the set" % os.path.relpath(path, ROOT))
                continue
            text = read(path)
            check_paths(path, text, errors, pending)
            check_text(path, text, errors)
            check_licences(path, text, errors)
    if not re.fullmatch(r"\d+\.\d+\.\d+\n", read(os.path.join(SKILLS, "jardin", "VERSION"))):
        errors.append("VERSION: not one version number")
    check_version(errors)
    check_list(errors)
    check_manifesto(errors)
    check_examples(errors)
    check_model(errors)
    check_own_licence(errors)
    if "--complete" in argv:
        errors += ["pending: " + p for p in pending] + ["pending skill: " + n for n in PENDING]
    for line in errors:
        print("error: " + line)
    print("%d skills present, %d pending, %d paths to pending skills, %d errors" % (
        len(present), len(PENDING), len(pending), len(errors)))
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
