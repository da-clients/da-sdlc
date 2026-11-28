import hashlib
import zipfile, sys

archives = [
    r'C:\Users\Ngandu\.gemini\antigravity\scratch\sdlc-production-cpanel.zip',
    r'C:\Users\Ngandu\Desktop\sdlc-production-cpanel.zip',
    r'C:\Users\Ngandu\.gemini\antigravity\scratch\da-sdlc\sdlc-production-cpanel.zip',
]

hashes = set()

for path in archives:
    print('Testing archive:', path)
    with open(path, 'rb') as f:
        digest = hashlib.sha256(f.read()).hexdigest()
        hashes.add(digest)

    with zipfile.ZipFile(path, 'r') as zf:
        names = set(zf.namelist())
        assert all('\\' not in n for n in names), 'Windows backslash path separator detected in archive'
        assert 'index.html' in names, 'index.html missing at ZIP root'
        assert 'gallery/index.html' in names, 'gallery/index.html missing'
        assert '.htaccess' in names, '.htaccess missing'
        assert 'fix.php' in names, 'fix.php missing'
        assert 'images/sdlc-snapscan-qr.jpg' in names, 'QR image missing'
        assert 'assets/sponsors/sdr-helping-hand.jpg' in names, 'SDR logo missing'
        assert 'assets/sponsors/jov-and-co.jpg' in names, 'JOV & CO logo missing'
        assert 'assets/brosis-bond-poster.jpg' in names, 'BroSis BOND poster missing'
        for i in range(1, 8):
            assert f'assets/gallery/elevateher-jov-{i}.jpg' in names, f'elevateher-jov-{i}.jpg missing'
        assert 'donate/index.html' in names, 'donate/index.html missing'
        assert 'programs/index.html' in names, 'programs/index.html missing'
        assert 'partners/index.html' in names, 'partners/index.html missing'
        assert 'llms.txt' in names, 'llms.txt missing'
        assert 'llms-full.txt' in names, 'llms-full.txt missing'

        # Check gallery/index.html content
        gallery_html = zf.read('gallery/index.html').decode('utf-8')
        assert 'ElevateHER' in gallery_html, 'ElevateHER missing in gallery'
        assert 'November 2026' in gallery_html, 'November 2026 missing in gallery'
        assert 'Nov 2026' in gallery_html, 'Nov 2026 missing in gallery'
        assert 'Education in a Box' in gallery_html, 'Education in a Box missing in gallery'

        # Check llms-full.txt content
        llms_full = zf.read('llms-full.txt').decode('utf-8')
        assert 'ElevateHER' in llms_full, 'ElevateHER missing in llms-full.txt'

        # Check donate/index.html content
        donate_html = zf.read('donate/index.html').decode('utf-8')
        assert 'https://pos.snapscan.io/qr/0O27y_RP' in donate_html, '0O27y_RP missing in donate'
        assert 'https://pos.snapscan.io/qr/Kwc3UjHr' in donate_html, 'Kwc3UjHr missing in donate'
        assert '/images/sdlc-snapscan-qr.jpg' in donate_html, 'sdlc-snapscan-qr.jpg missing in donate'
        assert 'BroSis BOND' in donate_html, 'BroSis BOND missing in donate'
        assert 'SDR Helping Hand Foundation' in donate_html, 'SDR Helping Hand missing in donate'
        assert 'JOV &amp; CO. Agency' in donate_html or 'JOV & CO. Agency' in donate_html, 'JOV & CO missing in donate'

        # Check programs/index.html content
        programs_html = zf.read('programs/index.html').decode('utf-8')
        assert 'BroSis BOND' in programs_html, 'BroSis BOND missing in programs'
        assert '/assets/brosis-bond-poster.jpg' in programs_html, 'brosis-bond-poster missing in programs'

        # Check partners/index.html content
        partners_html = zf.read('partners/index.html').decode('utf-8')
        assert 'https://pos.snapscan.io/qr/Kwc3UjHr' in partners_html, 'Kwc3UjHr missing in partners'

        # Check .htaccess content
        ht = zf.read('.htaccess').decode('utf-8')
        assert 'RewriteCond %{REQUEST_FILENAME} !-f' in ht, 'RewriteCond missing in htaccess'
        assert 'RewriteRule ^([^/]+)/?$ $1/index.html [L]' in ht, 'RewriteRule missing in htaccess'
        assert 'X-Content-Type-Options "nosniff"' in ht, 'nosniff missing in htaccess'

        print(f'  [PASS] {len(names)} files verified cleanly in {path} (sha256={digest})')

assert len(hashes) == 1, f'Archive SHA-256 mismatch across copies: {hashes}'
print(f'ALL 3 ARCHIVES EMPIRICALLY VERIFIED CLEAN (SHA-256: {next(iter(hashes))}).')
