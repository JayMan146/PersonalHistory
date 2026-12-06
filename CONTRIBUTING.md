# Contributing

Main Guidelines:
1. Be polite and courteous.
1. Try to follow the style of code and commits as used in the repo.
1. Write all code, documentation, commit messages, etc. by yourself in most cases. See [Plagarism and AI](#plagarism-and-ai)
1. If you would like, add your name or username to CONTRIBUTORS.md.

## Style

Variables and files should be in snake_case. Folders and classes should be in PascalCase.

Variables should be typed, and return types should be specified.

Try to write clean code, make it as clear as possible without comments. Comments should explain why or how, and not what. If the comment *must* explain the what, consider rewriting the code to make it more clear. Identation shouldn't go too far; use guard clauses or pull logic out into smaller functions if needed.

Commits should be written according to [Convential Commits](https://www.conventionalcommits.org/en/v1.0.0/).

Documentation, commits, and other text documents, such as README, should be written in (mostly) formal English. Try to avoid the usage of personal pronouns (I, you, we, she, he, they), unless referring to a user.

## Plagarism and AI

Here, AI refers to generative LLMs, like ChatGPT, Gemini or Claude.

This codebase should contain code that is well understood by a human. If any large portions of or particulary significant code is not your own, cite the source in the commit, pull request, and/or comments. (An easy one-liner from Stack Overflow don't need to be cited, for example.) In general, the codebase should have as little AI influence as possible, but I recognize that people will use it and there are certain situations that it makes sense to use it. Be clear about its use and make sure you know what it is doing.

## Other

One thing I would recommend is running `git update-index --assume-unchanged settings/selected_profile.txt` so that changes to selected_profile.txt are not tracked.