# Courier "Picture of the Day" backup: NOAA GOES-East color satellite image of the Northeast (public domain).
# Saves sat/sat_<slot>.jpg (slot = noon or dawn) and sat/sat.json with the image time.
import sys, json, os, urllib.request, datetime as dt
slot = sys.argv[1] if len(sys.argv) > 1 else 'noon'
URLS = ['https://cdn.star.nesdis.noaa.gov/GOES19/ABI/SECTOR/ne/GEOCOLOR/1200x1200.jpg',
        'https://cdn.star.nesdis.noaa.gov/GOES19/ABI/SECTOR/ne/GEOCOLOR/latest.jpg',
        'https://cdn.star.nesdis.noaa.gov/GOES16/ABI/SECTOR/ne/GEOCOLOR/1200x1200.jpg']
os.makedirs('sat', exist_ok=True)
meta = json.load(open('sat/sat.json')) if os.path.exists('sat/sat.json') else {}
for u in URLS:
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'TheMorningCourier/1.0'}), timeout=60)
        data = r.read()
        if len(data) < 50000: raise ValueError('too small')
        open('sat/sat_%s.jpg' % slot, 'wb').write(data)
        meta[slot] = {'fetched_utc': dt.datetime.utcnow().strftime('%Y-%m-%dT%H:%MZ'),
                      'last_modified': r.headers.get('Last-Modified', ''), 'url': u, 'bytes': len(data)}
        json.dump(meta, open('sat/sat.json', 'w'), indent=1)
        print('saved', slot, u, len(data)); break
    except Exception as e:
        print('failed', u, e)
else:
    sys.exit(1)
