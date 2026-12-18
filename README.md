# RREX sponsor targets

Sponsor targets for RREX 2027, the Rice Real Estate Exchange: firms, their Rice contacts, emails, phones and LinkedIn, and a first email ready for each contact.

Page: https://ibarzabalhec.github.io/rrex-sponsor-targets/

## Where outreach is logged

The team logs outreach on the Claude page, where marks and notes stay private to the people it is shared with.

This GitHub page is a read-only copy. It hides the log buttons unless a visitor adds a GitHub token in Sync settings. Anything logged that way is written to `actions.json`, which is public in a public repository.

## Files

| File | What it is |
|---|---|
| `index.html` | The page. Data, styles and fonts are built in. |
| `actions.json` | Log file for visitors with a token. Starts as `[]`. |
| `source/data.json` | Firms and people. |
| `source/template.html` | Page code. |
| `source/rolodex.css`, `source/rolofonts.css`, `source/icons.json`, `source/fonts/` | Styles, icons and fonts. |
| `source/build.py` | Builds `index.html` from the files above. |

## Rebuild

```
python3 source/build.py /tmp/rrex-artifact.html index.html
```

Emails from the Rice Business networking list and guessed addresses live in `source/private/`. That folder is in `.gitignore` and is never pushed. The build adds them to the Claude page only.
