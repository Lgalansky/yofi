# halls (Dec 19, user: rename the gallery destinations so players don't think they need a photo of that place;
# chose "drop places"): Paris, Santorini, Sunlit Coast, Meadow Days, Alpine Glow become gallery rooms Lobby, Studio,
# Salon, Atrium, Grand Hall (short enough for the mission card). The Eiffel icon becomes a gold picture frame.
# The painted scenes stay as backgrounds.
import sys
src = sys.argv[1]; p = sys.argv[2] if len(sys.argv) > 2 else src
s = open(src, encoding='utf-8').read()
if '/* halls */' in s: sys.exit('halls already applied')
M = [('Paris', 'Lobby'), ('Santorini', 'Studio'), ('Sunlit Coast', 'Salon'), ('Meadow Days', 'Atrium'), ('Alpine Glow', 'Grand Hall')]
for a, b in M:
    k = f"nm: '{a}'"; assert s.count(k) == 1, a; s = s.replace(k, f"nm: '{b}'", 1)
F = "['Paris', 'Santorini', 'Sunlit Coast', 'Meadow Days', 'Alpine Glow']"
s = s.replace(F, str([b for a, b in M]).replace('"', "'"))
s = s.replace("|| 'Paris').split(/\\s/)[0];", "|| 'Lobby');", 1)
B = "${g ? esc(g.nm) + ' gallery' : 'Gallery'}"
s = s.replace(B, "${g ? esc(g.nm) : 'Gallery'}")
E = "const galIcon = g => g.id === 'paris' ? `<span class=\"gm-ic\">${EIFFEL}</span>`"
assert s.count(E) == 1
FRAME = '<svg viewBox="0 0 48 64" aria-hidden="true"><defs><linearGradient id="hlF" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#FFE38A"/><stop offset=".5" stop-color="#E9B23A"/><stop offset="1" stop-color="#B57914"/></linearGradient><linearGradient id="hlS" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#8FC4FF"/><stop offset="1" stop-color="#D8ECFF"/></linearGradient></defs><rect x="3" y="10" width="42" height="44" rx="4" fill="url(#hlF)" stroke="#A86A0C" stroke-width="1.6"/><rect x="10" y="17" width="28" height="30" rx="1.5" fill="url(#hlS)" stroke="#A86A0C" stroke-width="1.2"/><circle cx="30" cy="25" r="3.4" fill="#FFD54A"/><path d="M10 47 L19 33 L25 40 L29 35 L38 47Z" fill="#5BB55B"/><path d="M10 47 L19 33 L23 38 L16 47Z" fill="#3F9A48"/></svg>'
s = s.replace(E, "const galIcon = g => g.id === 'paris' ? `<span class=\"gm-ic\">" + FRAME + "</span>`", 1)
s = s.replace('Each destination holds 4 of your photos.', 'Each room holds 4 of your photos.', 1)
s = s.replace('</body>', '<style>/* halls */</style>\n</body>', 1)
open(p, 'w', encoding='utf-8').write(s); print('halls ok')
