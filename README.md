# zola-site

Zola Site

A small dependency-free reference cheatsheet with **20 entries** — one page each, plus a
searchable index.

## Contents

- [Overview](entries/01-overview.html)
- [Install](entries/02-install.html)
- [Quick start](entries/03-quick-start.html)
- [Configuration](entries/04-configuration.html)
- [Exit codes](entries/05-exit-codes.html)
- [Option --input](entries/06-option-input.html)
- [Option --output](entries/07-option-output.html)
- [Option --format](entries/08-option-format.html)
- [Option --verbose](entries/09-option-verbose.html)
- [Option --dry-run](entries/10-option-dry-run.html)
- [Option --config](entries/11-option-config.html)
- [Daily loop](entries/12-daily-loop.html)
- [Error path](entries/13-error-path.html)
- [Batch mode](entries/14-batch-mode.html)
- [Verify a change](entries/15-verify-a-change.html)
- [Cleanup](entries/16-cleanup.html)
- [Logging](entries/17-logging.html)
- [Integration](entries/18-integration.html)
- [Limits](entries/19-limits.html)
- [Recovery](entries/20-recovery.html)

## Run it

```
open index.html        # no build step, no server
```

Or serve it: `python3 -m http.server 8000`

## Layout

```
index.html          index with live search
entries/            one page per entry
data/entries.json   the data behind the pages
assets/style.css    dark theme
assets/app.js       search filter
tests/              smoke checks
```

## License

MIT — see [LICENSE](LICENSE).
