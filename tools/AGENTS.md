# AGENTS.md: tools

Read the root [AGENTS.md](../AGENTS.md) first.

- Use Python 3 and its standard library only. No outside packages.
- Keep each tool small and plain. Explain at the top of each file what it does and how to run it.

## How to add a check

1. Write `checks/<name>.py` with a function `problems(root)` that returns a list of strings, one per problem.
2. Add the module to `CHECKS` in `check.py`.
3. Add a test in `test_build.py`: one case that must fail and one that must pass. Then run the check on the real book.

## How to add a component

1. Write `components/<name>.py` with one function per drawing part. Each returns SVG text.
2. Name icons by id (`#icon-<id>`), never copy an icon's drawing into the component.
3. Add a test that builds one small scene with the component.

## Never

- Never loosen a check or a test to make it pass. Fix the page or the picture.
- Never edit a built picture by hand. Edit its scene in `pictures/src/`, then build.
