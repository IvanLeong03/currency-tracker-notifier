import time
import datetime
import urllib.request
import json
from send_email import send_alert

CURRENCY_PAIR = 'JPY/HKD'
BASE_CURRENCY = 'JPY'
QUOTE_CURRENCY = 'HKD'
TARGET_RATE = 0.0490  # notify when 1 JPY drops below this HKD value

def get_rate():
    url = f'https://api.frankfurter.dev/v1/latest?from={BASE_CURRENCY}&to={QUOTE_CURRENCY}'
    req = urllib.request.Request(url, headers={'User-Agent': 'Mozilla/5.0'})
    with urllib.request.urlopen(req) as response:
        data = json.loads(response.read())
    return data['rates'][QUOTE_CURRENCY]

def check():
    now = datetime.datetime.now().isoformat(sep=' ', timespec='seconds')
    rate = get_rate()
    print(f'[{now}] {CURRENCY_PAIR}: {rate:.6f}')

    if rate < TARGET_RATE:
        print(f'ALERT: Rate {rate:.6f} is below target {TARGET_RATE}')
        send_alert(rate, TARGET_RATE)

while True:
    check()
    time.sleep(86400)
