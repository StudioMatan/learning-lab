# git-practice

A sandbox of small throwaway repos I used to learn git properly - not by reading about it, but by breaking things and fixing them. The practice repos themselves stay local (they are text-file toys, not code worth publishing); this README records what each round of practice covered.

## What was practiced

| Area | Exercises |
|---|---|
| Basics | init, status, add, commit; staging partial changes and cleaning the stage |
| Branching | Creating, switching, renaming, and deleting branches; working three branch levels deep |
| Merging and conflicts | Fast-forward merges, real merge conflicts created on purpose and resolved by hand, no-conflict merges for contrast |
| Undoing things | commit --amend, reset (soft and hard), revert, checkout of old commits, recovering from a detached HEAD |
| Stash | Stashing WIP mid-branch-switch, popping and applying |
| Diff | Comparing working tree, staged changes, branches, and commits |
| Ignoring files | .gitignore patterns, verifying ignored files stay out of status |
| Remotes | Cloning public repos, adding a remote, pushing a local repo to GitHub over SSH, tracking branches |

## Takeaways

- Merge conflicts stop being scary once you have caused a dozen of them on purpose
- reset rewrites history, revert adds to it - which one you want depends on whether anyone else has seen the commit
- The stash is a stack, and treating it like a junk drawer is how you lose work
- Detached HEAD is not an error, it is a place - you just need to know how to leave it with your changes intact
