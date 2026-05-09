# organizze-cli

Typer-based CLI for the Organizze personal finance API.

## Configuration

```bash
organizze config set email you@example.com
organizze config set token YOUR_API_TOKEN
organizze config list
```

Config is stored at `~/.organizze/config.toml`. The default User-Agent is
`organizze-cli ({EMAIL})`; custom user agents without an email automatically
have the configured Organizze email appended.

Environment variables override config values: `ORGANIZZE_EMAIL`,
`ORGANIZZE_TOKEN`, `ORGANIZZE_USER_AGENT`, and `ORGANIZZE_API_URL`.

## Examples

```bash
organizze --json account list
organizze account add --name Wallet --checking
organizze transaction add --description Lunch --date 2026-01-02 --amount-cents -2500 --category-id 20 --paid
organizze credit-card invoice list 1 --start-date 2026-01-01 --end-date 2026-01-31
```

## Completion

```bash
organizze --install-completion zsh
organizze --show-completion zsh
```
