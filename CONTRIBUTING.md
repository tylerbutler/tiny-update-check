# Contributing

Thank you for your interest in contributing!

## Development Setup

1. Clone the repository
2. Install the toolchain in `rust-toolchain.toml` via [rustup](https://rustup.rs/)
3. Install [just](https://github.com/casey/just) for task running
4. Optionally install [mise](https://mise.jdx.dev/) to manage tool versions automatically
5. Run `just ci` to verify your setup

> **Note:** `just ci` requires `cargo-audit` and `cargo-deny`. Install them with:
> ```bash
> cargo install cargo-audit cargo-deny
> ```
> For faster test execution, install `cargo-nextest`:
> ```bash
> cargo install cargo-nextest
> ```

## Repository Automation

[Acme](https://github.com/tylerbutler/acme) v0.18.0 manages core CI, merge
policy, Changie release preparation, and crates.io release coordination.
`factory/factory.toml` is the source configuration. Use the project-local
tool pin:

```bash
mise install github:tylerbutler/acme
mise exec -- acme --version
just factory-check
```

Do not edit files recorded in `factory/managed-files.json`. Change the factory
configuration, render into a new directory for review, then sync:

```bash
mise exec -- acme render --output /tmp/tiny-update-check-acme-preview
mise exec -- acme sync
just factory-check
```

The preview directory must be new or empty. Review the generated files and
ownership record together. Core CI reports the required `CI` check.
Specialized workflows remain project-owned; their required checks are defined
only in `.github/rulesets/project-checks.json`. Do not copy those checks into
Acme's generated main ruleset.

Changie creates the `release/next` PR. Release metrics add its `release` label
and record binary sizes and bloat. After a human merges the release PR, Acme
tags the approved merge commit and publishes the crate. The project-owned
`release-announcement.yml` then creates the GitHub Release from the matching
`.changes/vVERSION.md` notes. It uses Acme's post-publish hook and does not tag
or publish the crate.

If an announcement fails after publication, inspect the crate version, tag,
and GitHub Release before retrying the failed post-publish job. Do not republish
the crate or move the tag. An existing announcement is not overwritten.
Built-in announcements are tracked in
[tylerbutler/acme#561](https://github.com/tylerbutler/acme/issues/561).

Local sync does not apply GitHub settings. Before merging an automation
migration, the owner must arrange activation and replace the live required
checks with the generated main ruleset and the project checks ruleset.
Coordinate that change so obsolete check names cannot block the migration.
Confirm the existing `RELEASE_APP_ID`, `RELEASE_APP_PRIVATE_KEY`, and
`CARGO_REGISTRY_TOKEN` secrets without adding their values to the repository.
Enabled release workflows can run after merge; obtain separate approval before
activation or publication. Live target qualification is tracked in
[tylerbutler/acme#530](https://github.com/tylerbutler/acme/issues/530).

## Making Changes

1. Create a feature branch from `main`
2. Make your changes
3. Run `just ci` to ensure all checks pass
4. Commit using [conventional commits](https://www.conventionalcommits.org/)
5. Open a pull request

## Commit Message Format

This project uses conventional commits. Each commit message should follow this format:

```
type(scope): description

[optional body]

[optional footer]
```

### Types

- `feat`: A new feature
- `fix`: A bug fix
- `docs`: Documentation only changes
- `style`: Changes that do not affect the meaning of the code
- `refactor`: A code change that neither fixes a bug nor adds a feature
- `perf`: A code change that improves performance
- `test`: Adding missing tests or correcting existing tests
- `build`: Changes that affect the build system or external dependencies
- `ci`: Changes to CI configuration files and scripts
- `chore`: Other changes that don't modify src or test files

### Examples

```
feat: add user authentication
fix(parser): handle empty input correctly
docs: update API documentation
```

## Pull Request Process

1. Ensure your PR title follows the conventional commit format
2. Update documentation if needed
3. Add tests for new functionality
4. Ensure all CI checks pass
5. Request review from maintainers

## Code Style

- Run `just format` before committing
- Run `just lint` to check for issues
- Follow existing patterns in the codebase

## License

By contributing, you agree that your contributions will be dual-licensed under MIT and Apache-2.0, as described in the [LICENSE-MIT](LICENSE-MIT) and [LICENSE-APACHE](LICENSE-APACHE) files.
