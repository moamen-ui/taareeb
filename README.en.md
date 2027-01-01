# Taareeb (تعريب)

<p align="center"><picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/taareeb-lockup-white.svg">
  <img src="assets/taareeb-lockup.svg" alt="Taareeb logo" width="380">
</picture></p>

[العربية](README.md)

An open project to bring open source software to Arabic: UI translations, right-to-left (RTL) support, suitable Arabic fonts, and Arabic docs.

## The idea

Many programs people use every day have no Arabic, or have Arabic without correct text direction. We want these programs to be properly usable for Arabic readers.

## The goal

Localize the popular and large projects, and any project likely to be useful to people in general, and submit the work to the upstream projects as complete pull requests that are easy to review.

The full list of projects and the statistics are on one page: [the list](LIST.en.md).

Projects waiting for Arabic: [candidate projects](CANDIDATES.en.md). Claim one here before you start.

## Documentation sites in Arabic

Unofficial translations in the original sites' design, right to left, prepared with AI tools:

- **React:** [site](https://moamen-ui.github.io/react-ar/) · [repository](https://github.com/moamen-ui/react-ar)
- **Angular:** [site](https://moamen-ui.github.io/angular-ar/) · [repository](https://github.com/moamen-ui/angular-ar) (listed under “Community translations” on [angular.dev](https://angular.dev/))
- **Next.js:** [site](https://moamen-ui.github.io/nextjs-ar/) · [repository](https://github.com/moamen-ui/nextjs-ar) (our own design)
- **NgRx:** [site](https://moamen-ui.github.io/ngrx-ar/) · [repository](https://github.com/moamen-ui/ngrx-ar)
- **Vite:** [site](https://moamen-ui.github.io/vite-ar/) · [repository](https://github.com/moamen-ui/vite-ar)
- **Svelte:** [site](https://moamen-ui.github.io/svelte-ar/) · [repository](https://github.com/moamen-ui/svelte-ar)
- **TypeScript:** [site](https://moamen-ui.github.io/ts-docs-ar/) · [repository](https://github.com/moamen-ui/ts-docs-ar) (our own design)

## How to take part

- Try the [ready-made prompt](PROMPT.md): it makes your AI assistant read the project's policy first, decide whether a contribution is welcome, and then prepare the PR the way we do.
- Read the [contributing guide](CONTRIBUTING.en.md) for the rules and the method, plus the [style guide](STYLE-GUIDE.md) and the [glossary](GLOSSARY.csv).
- Have a project that needs Arabic? [Open a suggestion](../../issues/new?template=suggest-repo.yml).

## How we work (short)

1. **Read the project's policy first**: contribution files, AI policy, CLA/DCO. If a project forbids AI-assisted PRs, we respect that and do not open one.
2. **Value over count**: real projects with real users. We do not work on music, movie or streaming projects.
3. **Disclose AI use honestly** in every PR. Never claim a review or test that did not happen.
4. **RTL with CSS logical properties** (`margin-inline-start`, not `margin-left`), not a separate RTL stylesheet.
5. **Screenshots** of our testing on every UI PR. RTL has to be seen.
6. **A free Arabic font** (Noto Sans Arabic, SIL OFL) in its own commit that maintainers can drop.
7. **The Thmanyah typeface** by [Thmanyah](https://font.thmanyah.com/) is our preferred font where external fonts are allowed, used under [its license](https://font.thmanyah.com/licenses).

<!-- volunteers:begin -->
## Volunteers

Claim a project, open an Arabic pull request for it, and your account is listed here. This section is updated automatically every day.

| Volunteer | Project | Contribution |
|---|---|---|
| <img src="https://github.com/veyrion-dev.png?size=64" width="32" height="32" alt=""> [veyrion-dev](https://github.com/veyrion-dev) | [Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist) | [#784](https://github.com/thedaviddias/Front-End-Checklist/pull/784) · Open |
| <img src="https://github.com/Ruqaya001.png?size=64" width="32" height="32" alt=""> [Ruqaya001](https://github.com/Ruqaya001) | [Front-End-Checklist](https://github.com/thedaviddias/Front-End-Checklist) | [#784](https://github.com/thedaviddias/Front-End-Checklist/pull/784) · Reviewed the Arabic text |

Want to be listed? [Claim a project](../../issues/new?template=claim.yml) from the [candidate projects](CANDIDATES.en.md), then open the pull request in that project from the same account.
<!-- volunteers:end -->

## Support the project

If you like the project, press **Star** at the top of this page. It is the simplest way to help, and it helps others find the project.

<p align="center"><img src="assets/star.gif" alt="Press Star at the top of the page" width="480"></p>

## Note

Translations are prepared with AI tools and checked by independent reviews, but a native speaker's review always helps. If you see a wrong term, open an issue or a PR.
