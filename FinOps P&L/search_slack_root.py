"""Search Slack for all ROOT / MEXC related messages."""
import json, os, sys, io
from slack_sdk import WebClient
from slack_sdk.errors import SlackApiError

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

TOKEN = "xoxe.xoxp-1-Mi0yLTI3MDExMTkwNTk1OTAtODg1MjY0NDI0ODYyNS0xMDY0MjY5NjY2MjEyOC0xMDYxODAyNTcxMjYyOC0zMjdiZGZhMWQ1ZmRhZjAyYWVjMjIxYTI0ZDQ2NDEzNGViNzQ4Nzk5ODdlMDFmY2YxNjhlYTY2YTBhM2E0NzNi"

client = WebClient(token=TOKEN)

# Test auth
try:
    auth = client.auth_test()
    print(f"Connected as: {auth['user']} in workspace: {auth['team']}")
except SlackApiError as e:
    print(f"Auth failed: {e.response['error']}")
    sys.exit(1)

search_terms = ["ROOT", "MEXC", "330K ROOT", "ROOT token", "ROOT recovery"]
all_messages = []
seen_ts = set()

for term in search_terms:
    print(f"\nSearching for: '{term}'...")
    try:
        page = 1
        while True:
            result = client.search_messages(query=term, sort="timestamp", sort_dir="asc", count=100, page=page)
            matches = result.get('messages', {}).get('matches', [])
            if not matches:
                break
            for msg in matches:
                ts_key = f"{msg.get('channel', {}).get('id', '')}_{msg.get('ts', '')}"
                if ts_key not in seen_ts:
                    seen_ts.add(ts_key)
                    all_messages.append({
                        'ts': msg.get('ts', ''),
                        'text': msg.get('text', ''),
                        'user': msg.get('username', msg.get('user', 'unknown')),
                        'channel': msg.get('channel', {}).get('name', 'unknown'),
                        'permalink': msg.get('permalink', ''),
                    })
            total = result.get('messages', {}).get('total', 0)
            print(f"  Page {page}: {len(matches)} matches (total: {total})")
            if page * 100 >= total:
                break
            page += 1
    except SlackApiError as e:
        print(f"  Search error for '{term}': {e.response['error']}")

all_messages.sort(key=lambda m: m['ts'])

print(f"\n{'='*70}")
print(f"Total unique messages found: {len(all_messages)}")
print(f"{'='*70}")

for msg in all_messages:
    from datetime import datetime
    ts = float(msg['ts']) if msg['ts'] else 0
    dt = datetime.fromtimestamp(ts).strftime('%Y-%m-%d %H:%M') if ts else 'unknown'
    print(f"\n[{dt}] #{msg['channel']} - {msg['user']}:")
    text = msg['text'][:500] if msg['text'] else '(no text)'
    print(f"  {text}")

out_path = r"c:\Users\DanPeterson\xbto-ai-workspace\FinOps P&L\outputs\slack_root_messages.json"
with open(out_path, 'w', encoding='utf-8') as f:
    json.dump(all_messages, f, indent=2, ensure_ascii=False)
print(f"\nSaved to: {out_path}")
