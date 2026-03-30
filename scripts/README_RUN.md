# X.com one-shot automation (Playwright + Chromium)

## Install
```bash
python -m venv .venv
source .venv/bin/activate
pip install playwright
playwright install chromium
```

## Run examples

### Like only
```bash
TWEET_URL='https://x.com/<user>/status/<id>' DO_LIKE=1 python scripts/x_once.py
```

### Like + follow author
```bash
TWEET_URL='https://x.com/<user>/status/<id>' DO_LIKE=1 DO_FOLLOW_AUTHOR=1 python scripts/x_once.py
```

### Reply + like + follow
```bash
TWEET_URL='https://x.com/<user>/status/<id>' \
REPLY_TEXT='Tulis reply kamu di sini' \
DO_LIKE=1 DO_FOLLOW_AUTHOR=1 DO_REPLY=1 \
python scripts/x_once.py
```

## Safety
Script akan pause minta konfirmasi sebelum klik Like/Follow dan sebelum posting Reply.
