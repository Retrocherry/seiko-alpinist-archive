"""Display copy for the site. Facts come from research/*.json; this file only decides how they read.
Nothing here may state something the research files do not support."""

# id: (dial as shown, colour family, tint for dark panels, landscape photo, lead line)
W = {
 'laurel-alpinist-14041': ('Black or white', 'Black', '#1b1d22', 'weston-playground-3', 'Seiko’s first sports watch. The wedge markers at 3, 6, 9 and 12 are shaped like peaks and stand for the four points of the compass.'),
 'champion-alpinist-j13033': ('Silver, some with a black ring', 'Silver and grey', '#22211c', 'kitadake-cc0', 'The first Champion Alpinist. A late version prints a north mark at twelve, which historian Sadao Ryugo sees as the seed of the compass dials to come.'),
 'champion-alpinist-j13043': ('Silver-grey with an anthracite border', 'Silver and grey', '#20262b', 'hakuba-sanzan', 'A two-tone sector dial, and a caseback engraved with the Alpinist mountain, stars and three rings.'),
 'champion-alpinist-j13049': ('Champagne and silver with a brown ring', 'Cream and white', '#2a2417', 'karasawa-autumn', 'The warmest of the Champion dials: champagne at the centre, brown at the edge.'),
 'champion-850-alpinist-j13079': ('Silver', 'Silver and grey', '#202225', 'tanigawa-ridge', 'Named after its movement. A drawing of this watch, kept on microfilm, was used as a reference when the Alpinist returned in 1995.'),
 'champion-850-alpinist-85899': ('Cream, black or grey', 'Cream and white', '#2b2410', 'taisho-ike-autumn', 'The dressed-up Champion, in gold or chrome plate.'),
 'alpinist-scvf005': ('Black', 'Black', '#17181a', 'tsurugi-from-murodo', 'After three decades away, the Alpinist returns with a compass ring around the dial.'),
 'alpinist-scvf007': ('Cream', 'Cream and white', '#2a261b', 'northern-alps-winter', 'The cream dial of the 1995 trio, with gold numerals and cathedral hands.'),
 'alpinist-scvf009': ('Green', 'Green', '#16241c', 'myojin-ike', 'The first green Alpinist. The colour is said to come from designer Shigeo Sakai’s almond-green Mini Cooper.'),
 'alpinist-8f56-sbcj019': ('Black', 'Black', '#121820', 'milkyway-chogatake', 'Titanium, a 24-hour hand and a calendar that needs no correction until 2100.'),
 'alpinist-8f56-sbcj021': ('Cream, fully luminous', 'Cream and white', '#26251f', 'mikurigaike-winter', 'The whole dial glows. The case and bracelet are titanium.'),
 'alpinist-8f56-sbcj031': ('Cream with Arabic numerals', 'Cream and white', '#2a2416', 'oirase-autumn', 'Arabic numerals and a brown leather strap set this one apart from the other titanium models.'),
 'alpinist-8f56-sbcj023': ('Teal', 'Teal', '#07262c', 'lake-tazawa', 'Made with SSASS, the environmental group of mountaineer Ken Noguchi. The aqua dial is said to represent sea and sky.'),
 'sarb013': ('Cream', 'Cream and white', '#282420', 'daisetsuzan-asahidake', 'The cream dial of the 2006 trio, and the first to leave the catalogue.'),
 'sarb015': ('Black', 'Black', '#15171a', 'hakuba-daisekkei', 'Wedge markers in place of numerals, and a red seconds hand.'),
 'sarb017': ('Green', 'Green', '#1f2914', 'yakushima-moss', 'Made for Japan, carried abroad by dealers, and in production until 2018.'),
 'sarb059': ('Dark green', 'Green', '#0f2422', 'mikurigaike-tate', 'The compass moves outside, to a rotating bezel. Emergency signal codes are printed on the dial.'),
 'sarb061': ('Black', 'Black', '#16171a', 'milkyway-tsubakuro', 'The trekking model with a partly hard-coated case.'),
 'sarb063': ('Black', 'Black', '#0f1516', 'okuhotaka-from-cho', 'Made with nature photographer Takeshi Mizukoshi, and delivered with a spare nylon strap and a message card.'),
 'spb089': ('Blue', 'Blue', '#141c2e', 'kurobe-lake', 'One watch for each year in 1959. Sold only in the United States.'),
 'spb117': ('Black', 'Black', '#17181a', 'yarigatake-from-jonen', 'The black Alpinist of the first Prospex generation, on a steel bracelet.'),
 'spb119': ('Silver-white', 'Cream and white', '#24231f', 'daisetsuzan-asahidake', 'A pale dial on black calfskin.'),
 'spb121': ('Green', 'Green', '#1c2716', 'shiratani-moss', 'The green dial and gold numerals carry over from the SARB017. The logo at six is new.'),
 'spb123': ('Champagne', 'Cream and white', '#29281d', 'taisho-ike-autumn', 'A champagne dial on olive leather, sold online in the United States.'),
 'spb199': ('Emerald green', 'Green', '#16272a', 'tsurugi-glacier', 'Glaciers over a mountain range. The colour shifts subtly, as mountains do with the seasons.'),
 'spb201': ('Grey', 'Silver and grey', '#232325', 'kitadake-from-eboshi', 'The sun sinks behind the range and leaves the grey world of dusk.'),
 'sje085': ('Black', 'Black', '#191a1c', 'weston-playground-3', 'The 1959 Laurel Alpinist, made again. It is 1 mm thicker than the original, and has a date.'),
 'spb241': ('Cream', 'Cream and white', '#2b2718', 'kamikochi-kappa-bashi', 'The peaks of 1959 at 3, 6, 9 and 12, on a cream dial.'),
 'spb243': ('Dark grey', 'Silver and grey', '#242321', 'tanigawa-ridge', 'The peaks of 1959 at 3, 6, 9 and 12, on a dark grey dial.'),
 'spb245': ('Green', 'Green', '#0f2620', 'myojin-ike', 'The peaks of 1959 at 3, 6, 9 and 12, on a green dial and horse leather.'),
 'spb259': ('Blue-grey, cobblestone pattern', 'Teal', '#102a30', 'ginza-wako-clock', 'The cobblestones of Ginza, Tokyo, where Seiko began. The seconds hand is Komparu, a blue-green named after a Ginza street.'),
 'spb155': ('Green gradient', 'Green', '#232c14', 'yakushima-moss', 'The Alpinist in a 38 mm case, without the compass ring.'),
 'spb157': ('Blue', 'Blue', '#0c2238', 'taisho-ike-663', 'The 38 mm Alpinist in blue, on leather to match.'),
 'spb159': ('Charcoal grey', 'Silver and grey', '#212423', 'okuhotaka-from-cho', 'The 38 mm Alpinist in charcoal.'),
 'spb211': ('Charcoal', 'Silver and grey', '#23221d', 'beech-nyuto', 'The 38 mm Alpinist on a nylon strap.'),
 'spb209': ('Brown gradient', 'Brown', '#261a16', 'beech-nyuto', 'A brown dial that darkens toward its edge, with gilt markers.'),
 'spb289': ('Teal green', 'Teal', '#12302e', 'shiratani-moss', 'A Seiko Boutique exclusive in textured green.'),
 'spb377': ('Blue', 'Blue', '#0c2333', 'lake-mashu', 'The Alpinist’s first mechanical GMT. The 24-hour hand sets independently.'),
 'spb379': ('Black', 'Black', '#141517', 'milkyway-tsubakuro', 'The black dial of the first mechanical GMT pair.'),
 'spb409': ('White', 'Cream and white', '#1d222c', 'northern-alps-winter', 'A tribute to the 1913 Laurel, Seiko’s first wristwatch: blue hands, a light dial, and a red mark at north.'),
 'spb503': ('Teal', 'Teal', '#03303a', 'fuji-sunset', 'Inspired by the 2003 limited edition made with SSASS, the group founded by Ken Noguchi to clean up Everest and Mount Fuji.'),
 'spb505': ('Black', 'Black', '#131b1b', 'yarigatake-from-jonen', 'The black dial of the 2025 generation, with “Alpinist” back on the dial.'),
 'spb507': ('Green', 'Green', '#1c2a12', 'shirakoma-moss', 'Dense conifer forests and broad mountain slopes. The green dial first appeared in 1995.'),
 'spb531': ('Deep blue, vertical texture', 'Blue', '#151e3a', 'milkyway-tsubakuro', 'The night sky over the Matterhorn, clear and high.'),
 'spb249': ('Deep blue, vertical texture', 'Blue', '#04233a', 'taisho-ike-hotaka', 'The peaceful alpine lakes found deep in the mountains.'),
 'spb251': ('Brown, vertical texture', 'Brown', '#282116', 'kamikochi-larch-autumn', 'The bark of trees in alpine forests.'),
 'hbc006': ('Edo purple', 'Purple', '#291d31', 'ginza-wako-clock', 'Edo purple, a colour passed down from the Edo period to modern Tokyo, for Seiko’s 145th anniversary.'),
 'hbc007': ('Green', 'Green', '#0e2419', 'myojin-ike', 'The green dial comes to the GMT, worldwide.'),
 'sbej005': ('Green', 'Green', '#0e2419', 'lake-mashu', 'The green GMT, sold first in Japan alone.'),
 'hbc008j': ('Blue', 'Blue', '#0c2333', 'taisho-ike-663', 'The blue GMT for the Japanese market.'),
 'hbc009j': ('Black', 'Black', '#141517', 'tsurugi-from-murodo', 'The black GMT for the Japanese market.'),
 'spb337': ('Black with green Lumibrite', 'Black', '#0d1716', 'milkyway-chogatake', 'Green Lumibrite on a black dial, like the view through a night-vision scope.'),
 'spb355': ('Silver, textured', 'Silver and grey', '#22242a', 'hakuba-sanzan', 'Mountain rock walls. The press links the name to climber Stefano Ghisolfi, who wore it in Flatanger, Norway.'),
 'spb435': ('Green, woven bamboo pattern', 'Green', '#182711', 'arashiyama-bamboo-cc0', 'Young bamboo leaves, and the pattern of woven bamboo craft.'),
 'spb493': ('Black, woven texture', 'Black', '#121c18', 'shiratani-moss', 'The feather patterns of the hornbill, a bird of Southeast Asia.'),
 'spb532': ('White, powder-snow texture', 'Cream and white', '#111c33', 'northern-alps-winter', 'Fresh powder snow and untouched high-alpine landscapes.'),
 'spb210': ('Green gradient', 'Green', '#26281d', 'kamikochi-larch-autumn', 'Brown leather, a gradient dial and gold-tone accents.'),
 'spb212': ('Green', 'Green', '#1f2817', 'shirakoma-moss', 'The 38 mm Alpinist in green, on a nylon strap.'),
 # regional editions
 'spb197': ('Green-blue', 'Teal', '#16272a', 'tsurugi-winter', 'The Mountain Glacier dial of the SPB199, on a steel bracelet.'),
 'spb339': ('Blue, textured', 'Blue', '#0d2450', 'hakuba-daisekkei', 'A bright blue dial that darkens at the edge, made for China alone.'),
 'spb341': ('Deep green, textured', 'Green', '#171d10', 'huai-kha-khaeng', 'Made for Thailand with the foundation named after conservationist Seub Nakhasathien. Proceeds support forest rangers.'),
 'spb489': ('Red, wave texture', 'Red', '#3d110a', 'simpson-dune', 'The heat haze over Australia’s red desert, drawn as waves across the dial.'),
 'spb491': ('Brown, feather texture', 'Brown', '#241a18', 'sierra-madre-luzon', 'The whiskered pitta, a bird found only in the mountains of Luzon. The dial is scalloped like its feathers.'),
 # digital, Japan
 'sbeb001': ('Black', 'Black', '#17181a', 'okuhotaka-from-cho', 'The first digital Alpinist. It reads altitude, pressure, temperature and direction, and shows how fast you are climbing.'),
 'sbeb003': ('Red', 'Red', '#3a0f10', 'karasawa-autumn', 'The first digital Alpinist in red. The face tells you your climbing speed in metres an hour.'),
 'sbeb005': ('Green', 'Green', '#16241c', 'shirakoma-moss', 'The first digital Alpinist in green, the colour the name is known for.'),
 'sbeb007': ('Purple, camouflage band', 'Purple', '#241733', 'tanigawa-ridge', 'Made with Miura Dolphins, the company of adventurer Gota Miura, who advised on the whole range.'),
 'sbeb009': ('Gold and black', 'Gold', '#2b2110', 'fuji-arakurayama', 'Goraiko, the sunrise seen from the top of Mount Fuji. Part of each sale went to UNESCO associations in Japan.'),
 'sbeb011': ('Silver and blue', 'Blue', '#0b2447', 'fuji-arakurayama', 'Kansetsu, Mount Fuji under snow. Part of each sale went to UNESCO associations in Japan.'),
 'sbeb013': ('Silver, titanium band', 'Silver and grey', '#202225', 'hakuba-sanzan', 'A steel bezel held by four screws, and a titanium band.'),
 'sbeb015': ('Black, titanium band', 'Black', '#141517', 'yarigatake-from-jonen', 'The steel bezel and titanium band with a hard black coating.'),
 'sbeb017': ('Silver, green nylon band', 'Green', '#1c2418', 'azusa-river-autumn', 'The steel bezel on a tough nylon band.'),
 'sbeb019': ('Black and red, titanium band', 'Black', '#1d1012', 'milkyway-tsubakuro', 'The Miura Dolphins edition of the steel-bezel model, delivered with a second band in nylon.'),
 'sbeb023': ('Pink', 'Pink', '#3a1726', 'oirase-autumn', 'The solar Alpinist in pink.'),
 'sbeb025': ('White and silver, camouflage band', 'Cream and white', '#22262b', 'mikurigaike-winter', 'White and silver on a camouflage band.'),
 'sbeb035': ('Silver, yellow-green nylon band', 'Green', '#232a12', 'fuji-arakurayama', 'Mount Fuji in summer, when the snow has gone and the slopes are open to climbers.'),
 'sbeb037': ('Black and red, nylon band', 'Red', '#3a1210', 'fuji-sunset', 'Red Fuji, the few minutes when early light turns the mountain red.'),
 'sbeb039': ('White', 'Cream and white', '#1d2530', 'tateyama-snow-wall', 'The white one of two winter designs.'),
 'sbeb041': ('Blue', 'Blue', '#0b2340', 'northern-alps-winter', 'The blue one of two winter designs.'),
 'sbel001': ('Black and silver', 'Black', '#17181a', 'okuhotaka-from-cho', 'Seiko’s first solar watch with Bluetooth. A phone app sends it routes for the 100 Famous Mountains of Japan.'),
 'sbel003': ('Black and pink', 'Pink', '#30141f', 'kamikochi-larch-autumn', 'The Bluetooth Alpinist with pink details.'),
 'sbel005': ('Black', 'Black', '#121315', 'milkyway-chogatake', 'The Bluetooth Alpinist, all in black.'),
 'sbel007': ('Red and black', 'Red', '#3a0f10', 'karasawa-autumn', 'The Miura Dolphins version of the Bluetooth Alpinist.'),
 'sbel009': ('White', 'Cream and white', '#1c2430', 'hakuba-daisekkei', 'For the first Mountain Day, 11 August 2016. The white stands for a snow-filled valley.'),
 'sbek001': ('Black', 'Black', '#17181a', 'tsurugi-from-murodo', 'A smaller, lighter Bluetooth Alpinist.'),
 'sbek003': ('Black and red', 'Black', '#241012', 'yarigatake-from-jonen', 'The smaller Bluetooth Alpinist with a red bezel.'),
 'sbek005': ('Red', 'Red', '#3d0d10', 'kamikochi-kappa-bashi', 'Heidi, Girl of the Alps, the 1974 animation. Her house sits at the top of the bezel.'),
 'sbek007': ('White', 'Cream and white', '#23262a', 'kamikochi-kappa-bashi', 'Yuki-chan, the white kid goat from Heidi, Girl of the Alps.'),
}
# lead lines that describe a stated dial inspiration: who said so
STATED = {
 'seiko': ['spb199', 'spb201', 'sje085', 'spb259', 'spb409', 'spb503', 'spb507', 'spb531', 'hbc006', 'spb337', 'laurel-alpinist-14041', 'sbeb007', 'sbeb009', 'sbeb011'],
 'press': ['spb341', 'spb489', 'spb491', 'sbeb035', 'sbeb037', 'sbel009', 'alpinist-scvf009', 'alpinist-8f56-sbcj023', 'spb249', 'spb251', 'spb355', 'spb435', 'spb493', 'spb532'],
}
NAMED_PLACE = {'sbeb009', 'sbeb011', 'sbeb035', 'sbeb037', 'spb259', 'spb503', 'hbc006'}       # the photograph shows a place the source names

YEAR = {'champion-alpinist-j13043': 'c. 1963', 'spb289': 'by 2022', 'champion-alpinist-j13049': 'c. 1962', 'champion-850-alpinist-85899': 'c. 1964'}
SORT_YEAR = {'champion-alpinist-j13043': 1963, 'spb289': 2022}
PERIOD = {
 'spb341': 'December 2022', 'spb339': 'November 2022', 'spb489': 'October 2024',
 **{f'sbeb00{n}': 'March 2014' for n in (1, 3, 5, 7)}, 'sbeb009': 'May 2014', 'sbeb011': 'May 2014', **{f'sbeb0{n}': 'December 2014' for n in (13, 15, 17, 19)},
 **{f'sbeb0{n}': 'May 2015' for n in (23, 25, 35, 37)}, 'sbeb039': 'November 2015', 'sbeb041': 'November 2015', **{f'sbel00{n}': 'June 2016' for n in (1, 3, 5, 7, 9)}, **{f'sbek00{n}': 'September 2016' for n in (1, 3, 5, 7)},
 'laurel-alpinist-14041': 'From December 1959', 'champion-850-alpinist-j13079': 'From May 1963',
 'alpinist-scvf005': 'From 1995', 'alpinist-scvf007': 'From 1995', 'alpinist-scvf009': 'From 1995',
 'sarb013': '2006 to about 2010', 'sarb015': '2006 to about 2011', 'sarb017': '2006 to 2018', 'sarb059': '2009 to about 2014', 'sarb061': '2009 to about 2011', 'sarb063': '2009',
 'spb089': '2019', 'spb199': 'November 2020', 'spb201': 'February 2021', 'sje085': 'August 2021', 'spb241': 'From August 2021', 'spb245': 'From August 2021', 'spb259': 'October 2021',
 'spb249': 'Announced December 2021, on sale January 2022', 'spb251': 'Announced December 2021, on sale January 2022', 'spb355': 'November 2022', 'spb377': 'From October 2023', 'spb379': 'From October 2023', 'spb409': 'October 2023',
 'spb493': 'February 2025', 'hbc006': 'October 2026', 'hbc007': 'From July 2026',
}
MARKET = {
 'spb197': 'Europe', 'spb339': 'China', 'spb341': 'Thailand', 'spb489': 'Australia and New Zealand', 'spb491': 'Philippines', 'spb409': 'Worldwide (300 of 3,000 for Japan)',
 'spb089': 'United States', 'spb123': 'Online exclusive, United States', 'spb199': 'Europe', 'spb201': 'Europe', 'spb355': 'Europe', 'spb531': 'Europe', 'spb289': 'Seiko Boutiques',
 'sje085': 'Worldwide, Seiko Boutiques and selected retailers', 'spb435': 'Thailand', 'spb493': 'Asia', 'spb532': 'Singapore, Hong Kong, Macau, Malaysia and Brunei', 'hbc006': 'Worldwide (1,000 of 7,000 for Japan)',
}
JAPAN = {'laurel-alpinist-14041', 'sbej005', 'hbc008j', 'hbc009j'}
STRAP = {
 'spb197': 'Steel bracelet', 'spb339': 'Navy nylon strap', 'spb341': 'Steel bracelet and green leather strap', 'spb489': 'Brown leather strap', 'spb491': 'Steel bracelet and brown leather strap',
 **{f'sbeb0{n}': 'Polyurethane band' for n in ('01', '03', '05', '09', '11', '23', '39', '41')}, 'sbeb007': 'Polyurethane band, camouflage', 'sbeb025': 'Camouflage band', 'sbeb013': 'Titanium band', 'sbeb015': 'Titanium band, hard-coated', 'sbeb017': 'Nylon band', 'sbeb019': 'Titanium band and spare nylon band', 'sbeb035': 'Nylon band', 'sbeb037': 'Nylon band',
 **{f'sbel00{n}': 'Silicone band' for n in (1, 3, 5, 7, 9)}, **{f'sbek00{n}': 'Silicone band' for n in (1, 3, 5, 7)},
 'laurel-alpinist-14041': 'Leather strap with a wide leather pad', 'champion-alpinist-j13033': None, 'champion-alpinist-j13043': 'Leather strap', 'champion-alpinist-j13049': 'Leather strap', 'champion-850-alpinist-j13079': 'Leather strap',
 'alpinist-scvf005': 'Steel bracelet or brown leather strap', 'alpinist-scvf007': 'Steel bracelet or brown leather strap', 'alpinist-scvf009': 'Steel bracelet or brown leather strap',
 'alpinist-8f56-sbcj019': 'Titanium bracelet', 'alpinist-8f56-sbcj021': 'Titanium bracelet', 'alpinist-8f56-sbcj031': 'Brown leather strap', 'alpinist-8f56-sbcj023': 'Titanium bracelet',
 'sarb013': 'Steel bracelet', 'sarb015': 'Steel bracelet', 'sarb017': 'Brown calf leather strap', 'sarb059': 'Steel bracelet, double-lock clasp', 'sarb061': 'Rubber strap (reported by the press)', 'sarb063': 'Black bracelet and spare nylon strap',
 'spb089': 'Leather strap', 'spb117': 'Steel bracelet', 'spb119': 'Black calfskin strap', 'spb121': 'Brown calfskin strap', 'spb123': 'Olive green calfskin strap', 'spb199': 'Dark green calf leather strap and nylon strap', 'spb201': None,
 'sje085': 'Calf leather strap with cuff', 'spb241': 'Steel bracelet', 'spb243': 'Steel bracelet', 'spb245': 'Horse leather strap', 'spb259': 'Steel bracelet', 'spb155': 'Steel bracelet', 'spb157': 'Leather strap', 'spb159': 'Leather strap', 'spb211': 'Nylon strap', 'spb212': 'Nylon strap',
 'spb209': 'Leather strap', 'spb289': 'Steel bracelet and brown leather strap', 'spb377': 'Blue leather strap', 'spb379': 'Black leather strap', 'spb409': 'Steel bracelet and extra leather strap', 'spb503': 'Steel bracelet', 'spb505': 'Steel bracelet', 'spb507': 'Brown leather strap',
 'spb531': 'Navy leather strap and blue nylon strap', 'spb249': 'Steel bracelet', 'spb251': 'Brown leather strap', 'hbc006': 'Leather strap, purple stitching', 'hbc007': 'Leather strap', 'sbej005': 'Leather strap', 'hbc008j': 'Leather strap', 'hbc009j': 'Leather strap',
 'spb337': 'Steel bracelet', 'spb355': 'Sand-grey textile strap and blue calfskin strap', 'spb435': 'Steel bracelet', 'spb493': 'Steel bracelet', 'spb532': None, 'spb210': 'Brown leather strap',
}
def crystal(m):
    x = (m['cs']['crystal'] or '').lower(); i = m['id']
    if not x: return None
    if i.startswith('alpinist-scvf'): return 'Hardlex or Sapphlex (sources disagree), with magnifier'
    if 'acryl' in x: return 'Domed acrylic'
    if 'curved glass' in x: return 'Curved mineral glass'
    if 'box' in x: return 'Box-shaped sapphire, anti-reflective inner coating'
    base = 'Curved sapphire' if 'curved' in x else 'Sapphire'
    if 'magnifier' in x and 'no date magnifier' not in x: base += ' with magnifier'
    if 'ar coating' in x: base += ', anti-reflective inner coating'
    return base
def water(m):
    x = m['cs']['wr'] or ''; i = m['id']
    if i == 'champion-alpinist-j13033': return 'Marked “Rain Proof”, no rating'
    if i.startswith('champion') and x: return 'Marked “Waterproof”, no rating'
    if i == 'laurel-alpinist-14041': return 'Dust-proof screw case, no rating'
    import re
    b = re.search(r'(\d+)\s*bar', x)
    if b: return f'{b[1]} bar ({int(b[1]) * 10} m)'
    return '200 m' if '200' in x else None
BACK = {'laurel-alpinist-14041': 'Screw-in, engraved with name and reference', 'champion-alpinist-j13033': 'Stamped “Rain Proof”, Alpinist engraving', 'champion-alpinist-j13043': 'Snap-on, mountain engraving', 'champion-alpinist-j13049': 'Snap-on, mountain engraving',
        'champion-850-alpinist-j13079': 'Mountain engraving, “Alpinist 850”', 'champion-850-alpinist-85899': 'Etched, marked EGP or STP', 'spb089': 'Screw-down, serial numbered', 'sje085': 'Screw-down, solid'}
def back(m):
    if m['era'] == 'digital': return 'Stainless steel'
    x = (m['cs']['back'] or '').lower()
    if m['id'] in BACK: return BACK[m['id']]
    if not x: return None
    if 'see-through' in x: return 'See-through, screw-down'
    return 'Screw-down, mountain engraving'
def material(m):
    i, x = m['id'], (m['cs']['mat'] or '')
    if not x: return None
    if m['era'] == 'digital': return x[0].upper() + x[1:]
    if '8f56' in i: return 'Titanium'
    if '85899' in i: return 'Gold-plated or chrome-plated'
    if i == 'sarb061': return 'Stainless steel, partly hard-coated'
    if i == 'sarb063': return 'Stainless steel, black-coated'
    if i in ('spb503', 'spb505', 'spb507', 'hbc006'): return 'Stainless steel, super-hard coating'
    if i == 'spb337': return 'Stainless steel, hard coating'
    return 'Stainless steel'
def crown(m):
    i = m['id']
    if i == 'laurel-alpinist-14041': return 'Oversized'
    if i == 'champion-alpinist-j13049': return 'Signed S and W, for Seiko Waterproof'
    if i.startswith('alpinist-scvf') or i in ('sarb013', 'sarb015', 'sarb017', 'spb089'): return 'Screw-down at 3, compass crown at 4'
    if '8f56' in i: return 'Screw-down, with a second crown for the compass'
    if i in ('sarb059', 'sarb061'): return 'Screw-down'
    return None
def compass(m):
    if m['era'] == 'digital': return 'Electronic sensor'
    if m['id'].startswith('sarb0') and m['id'][4:] in ('059', '061', '063'): return 'External rotating bezel'
    return 'Inner rotating ring' if m['compass'].get('has') else 'None'
def accuracy(m):
    a = m['mv']['acc'] or ''
    if m['era'] == 'digital': return '±20 seconds per month'
    if m['mv']['cal'] == '8F56': return '±20 seconds per year'
    if m['mv']['cal'] == '4S15': return '+25 to −15 seconds per day'
    if '+15' in a: return '+15 to −10 seconds per day'
    return '+25 to −15 seconds per day' if a else None

SOLAR = {'S822': 'About 18 months in power save on a full charge', 'S810': 'About 5 months on a full charge, 20 in power save', 'S811': 'About 5 months on a full charge, 20 in power save'}
def functions(m):
    return 'Altitude, barometer, temperature, compass, climbing speed' + (', Bluetooth' if m['mv']['cal'] != 'S822' else '')

# what stays open, in plain words
OPEN = {
 'spb197': 'Dealers give 2,021 pieces. One owner’s post calls it unlimited, and Seiko’s own pages do not list it.', 'spb339': 'No Seiko page was found. Dealers use the names “Glacier Mountaineer” and “Extreme Dragon”.', 'spb341': 'No Seiko page was found. Details come from the press and dealers.',
 'spb489': 'No Seiko page was found. Details come from the press.', 'spb491': 'No Seiko page was found. Details come from the press and dealers.', 'spb123': 'First reported as an online exclusive. Dealers also list a Japanese version, SBDC093.',
 'sbeb035': 'One dealer gives 900 pieces, another source 800.', 'sbeb037': 'A limited edition. One source gives 800 or 900 pieces, without saying which Fuji model it means.', 'sbeb041': 'A limited edition. The quantity has not been found.',
 'sbeb023': 'Known from a price-comparison record. No Seiko release was found.', 'sbeb025': 'Known from a price-comparison record. No Seiko release was found.',
 'laurel-alpinist-14041': 'Launch year is 1959 on Seiko’s English and Japanese pages and in Sadao Ryugo’s book, and 1961 on Seiko’s German page. Sources give the case as 34 or 35 mm wide and 10.1 or 11 mm thick. A collectors’ theory that production moved from Suwa to Daini Seikosha is rejected in Ryugo’s book.',
 'champion-alpinist-j13033': 'Dated 1961 in Sadao Ryugo’s book and 1963 in one collector’s guide. Made in at least three types.',
 'champion-alpinist-j13043': 'The year is an estimate by Fratello.',
 'champion-850-alpinist-j13079': 'Sources disagree on whether calibre 850 is hand-wound or automatic. Case dimensions come from one dealer.',
 'champion-850-alpinist-85899': 'Known mainly from one collector’s guide.',
 'alpinist-scvf005': 'The end of production is disputed: accounts range from two years to 2006. Accuracy is not confirmed by Seiko.',
 'alpinist-scvf007': 'The end of production is disputed: accounts range from two years to 2006. Accuracy is not confirmed by Seiko.',
 'alpinist-scvf009': 'The end of production is disputed: accounts range from two years to 2006. The Mini Cooper story appears in the press, not on a Seiko page.',
 'alpinist-8f56-sbcj019': 'Dated 2002 or 2003 depending on the source.', 'alpinist-8f56-sbcj021': 'Dated 2002 or 2003 depending on the source.', 'alpinist-8f56-sbcj031': 'Dated 2002 or 2003 depending on the source.',
 'alpinist-8f56-sbcj023': 'Dated 2002 or 2003 depending on the source. The meaning of the colour comes from a collector’s guide, not Seiko.',
 'sarb013': 'Case size is taken from the SARB017, which shares the case.', 'sarb015': 'Case size is taken from the SARB017, which shares the case.', 'sarb017': 'The end date comes from a dealer, not Seiko.',
 'sarb059': 'Seiko Japan’s text calls the dial black. Its photograph shows dark green.',
 'spb119': 'The Japanese reference is matched by colour and strap, not by a Seiko document.', 'spb117': 'The Japanese reference is matched by colour and strap, not by a Seiko document.', 'spb121': 'The Japanese reference is matched by colour and strap, not by a Seiko document.',
 'spb259': 'The Japanese reference comes from one collector’s guide.',
 'spb243': 'Discontinued status is inferred: Seiko’s page is gone.', 'spb251': 'Discontinued status is inferred: Seiko’s page is gone. The dial story comes from retailers.',
 'spb249': 'The name and dial story come from retailers and the press. Seiko’s own pages do not mention them.',
 'spb289': 'The dial colour, strap and the nickname “Mystic Forest” come from retailers.', 'spb210': 'The nickname “Sunbeam Forest” comes from retailers.',
 'spb211': 'Seiko lists this watch under Prospex Land and does not call it an Alpinist. Dial colour is described from the photograph.', 'spb212': 'Seiko lists this watch under Prospex Land and does not call it an Alpinist. Dial colour is described from the photograph.',
 'hbc007': 'The press treats this as the international version of the Japanese SBEJ005.', 'sbej005': 'Launch year and dial colour come from the press.',
 'hbc008j': 'May be the Japanese number for the SPB377. Dial colour is described from the photograph.', 'hbc009j': 'May be the Japanese number for the SPB379. Dial colour is described from the photograph.',
 'spb337': 'Retailers describe the case as black PVD. Seiko’s specification says hard coating.', 'spb355': 'The dial story comes from the press.', 'spb435': 'The dial story comes from retailers and the Thai press. No Seiko page was found.',
 'spb493': 'The dial story is quoted by the press. No Seiko page was found.', 'spb532': 'The dial story comes from the press. No Seiko page was found.',
}
NICK_DROP = {'spb289', 'spb210', 'hbc006'}

# series shown on Models and on each watch page, in order
SERIES = [
 ('laurel', 'Laurel Alpinist', '1959'), ('champion', 'Champion Alpinist', '1961'), ('champion850', 'Champion 850 Alpinist', '1963'),
 ('revival95', 'Alpinist, calibre 4S15', '1995'), ('gmt8f56', 'Alpinist GMT Perpetual', '2003'), ('sarb', 'SARB Alpinist', '2006'), ('sarbtrek', 'Alpinist trekking models', '2009'), ('solar14', 'Alpinist Solar', '2014'), ('ble16', 'Alpinist Bluetooth', '2016'), ('spb089', 'United States limited edition', '2019'),
 ('prospex39', 'Prospex Alpinist', '2020'), ('alp38', 'Prospex Alpinist 38 mm', '2020'), ('euro', 'European limited editions', '2020'), ('recreation', '1959 Alpinist Re-creation', '2021'), ('reinterp', '1959 Alpinist Modern Re-interpretation', '2021'),
 ('gmt', 'Alpinist Mechanical GMT', '2023'), ('special', 'Limited editions', '2022'), ('mech6r55', 'Alpinist Mechanical', '2025'),
]

SERIES_NOTE = {
 'revival95': 'A version sold in Southeast Asia read “Sports 200” in place of “Alpinist”.',
 'solar14': 'Digital, solar-powered and sold in Japan. The price-comparison site Kakaku.com also lists SBEB027, SBEB029 and SBEB033. No photograph or date has been found for them, so they have no page.',
 'ble16': 'The solar Alpinist, connected to a phone.',
}

PLACE = {
 'simpson-dune': 'A dune in the Simpson Desert, Australia',
 'huai-kha-khaeng': 'Huai Kha Khaeng Wildlife Sanctuary, Thailand',
 'sierra-madre-luzon': 'The Sierra Madre, Luzon, Philippines',
 'tsurugi-winter': 'Mount Tsurugi in winter', 'fuji-arakurayama': 'Mount Fuji from Arakurayama', 'azusa-river-autumn': 'Azusa River, Kamikochi', 'tateyama-snow-wall': 'The snow wall on the Tateyama road',
 'weston-playground-3': 'Hotaka from the Tokugo Pass, 1918', 'kitadake-cc0': 'Mount Kita', 'hakuba-sanzan': 'The Hakuba peaks from Happo Ridge', 'karasawa-autumn': 'Karasawa Cirque, Hotaka range', 'tanigawa-ridge': 'Mount Tanigawa',
 'taisho-ike-autumn': 'Taisho Pond, Kamikochi', 'tsurugi-from-murodo': 'Mount Tsurugi from Murodo', 'northern-alps-winter': 'Northern Alps in winter', 'myojin-ike': 'Myojin Pond, Kamikochi', 'milkyway-chogatake': 'The Milky Way from Mount Cho', 'mikurigaike-winter': 'Mikurigaike, Tateyama',
 'oirase-autumn': 'Oirase Stream, Aomori', 'lake-tazawa': 'Lake Tazawa, Akita', 'daisetsuzan-asahidake': 'Mount Asahi, Hokkaido', 'hakuba-daisekkei': 'Mount Shakushi, Hakuba', 'yakushima-moss': 'Moss forest, Yakushima', 'mikurigaike-tate': 'Mikurigaike and Mount Tate',
 'milkyway-tsubakuro': 'The Milky Way from Mount Tsubakuro', 'okuhotaka-from-cho': 'Mount Okuhotaka from Mount Cho', 'kurobe-lake': 'Lake Kurobe', 'yarigatake-from-jonen': 'Mount Yari from Mount Jonen', 'shiratani-moss': 'Shiratani Unsuikyo, Yakushima', 'tsurugi-glacier': 'Mount Tsurugi and its snow valleys',
 'kitadake-from-eboshi': 'Mount Kita from Mount Eboshi', 'kamikochi-kappa-bashi': 'Kappa Bridge, Kamikochi', 'ginza-wako-clock': 'The Hattori clock tower, Ginza', 'taisho-ike-663': 'Taisho Pond, Kamikochi', 'beech-nyuto': 'Beech forest, Nyuto', 'lake-mashu': 'Lake Mashu, Hokkaido',
 'fuji-sunset': 'Mount Fuji at sunset', 'shirakoma-moss': 'Moss forest at Shirakoma Pond', 'taisho-ike-hotaka': 'Taisho Pond and the Hotaka range', 'kamikochi-larch-autumn': 'Larch forest, Kamikochi', 'arashiyama-bamboo-cc0': 'Bamboo grove, Arashiyama, Kyoto',
}
POS = {'weston-playground-3': '50% 20%', 'milkyway-tsubakuro': '50% 88%', 'tanigawa-ridge': '50% 60%', 'northern-alps-winter': '50% 70%', 'fuji-sunset': '50% 60%', 'myojin-ike': '50% 40%'}

A = 'https://www.seikowatches.com/us-en/products/prospex/special/alpinist/asset/img/'
# The history, one full panel each. img: ('cut'|'photo', model id or url, optional scale/pos)
HISTORY = [
 dict(id='h1959', year='1959', title='Laurel Alpinist', tint='#24231f', img=('cut', A + 'archive.png', 'laurel'), text='Seiko makes its first sports watch as mountaineering and skiing take hold in Japan. A screw case keeps out dust and sand, a leather pad keeps off sweat, and four luminous peaks mark the points of the compass.',
      facts=[('Movement', 'Hand-wound, 17 jewels'), ('Case', 'Steel, about 35 mm'), ('Price', '¥4,500')], refs=['laurel-alpinist-14041']),
 dict(id='h1961', year='1961', title='Champion Alpinist', tint='#1b1c1e', img=('photo', 'champion-850-alpinist-j13079', '62% 50%'), text='The name moves to the Champion line. Dials divide into sectors, lugs gain facets and a mountain appears on the caseback for the first time. After the Champion 850 of 1963, the Alpinist goes quiet for three decades.',
      facts=[('Movement', 'Calibre 850 from 1963'), ('Case', 'Steel, 35 to 35.6 mm'), ('New', 'Mountain caseback')], refs=['champion-alpinist-j13033', 'champion-alpinist-j13043', 'champion-alpinist-j13049', 'champion-850-alpinist-j13079', 'champion-850-alpinist-85899']),
 dict(id='h1995', year='1995', title='The compass arrives', tint='#101713', img=('photo', 'alpinist-scvf009', '50% 50%'), text='The Alpinist returns, drawn with the 1963 Champion as a reference. It brings the features that define it now: a compass ring inside the case, a second crown at four o’clock to turn it, and cathedral hands. One of the three dials is green.',
      facts=[('Movement', 'Automatic 4S15'), ('Case', 'Steel, 38 mm, 200 m'), ('New', 'Inner compass ring')], refs=['alpinist-scvf005', 'alpinist-scvf007', 'alpinist-scvf009']),
 dict(id='h2003', year='2003', title='GMT Perpetual', tint='#17130d', img=('photo', 'alpinist-8f56-sbcj031', '50% 50%'), text='A titanium branch with a high-accuracy quartz movement, a second time zone and a perpetual calendar. Five hundred are made with mountaineer Ken Noguchi’s environmental group, SSASS.',
      facts=[('Movement', 'Quartz 8F56, ±20 seconds a year'), ('Case', 'Titanium, 100 m'), ('New', '24-hour hand')], refs=['alpinist-8f56-sbcj019', 'alpinist-8f56-sbcj021', 'alpinist-8f56-sbcj023', 'alpinist-8f56-sbcj031']),
 dict(id='h2006', year='2006', title='SARB', tint='#1d1a16', img=('photo', 'sarb017', '50% 50%'), text='A larger case and the 6R15 movement, which runs for 50 hours. The dial now reads “Automatic” where it read “Alpinist”. Made for Japan, the green SARB017 stays in production until 2018 and finds its way around the world.',
      facts=[('Movement', 'Automatic 6R15, 50 hours'), ('Case', 'Steel, 39.5 mm, 200 m'), ('Gone', 'Alpinist on the dial')], refs=['sarb013', 'sarb015', 'sarb017']),
 dict(id='h2009', year='2009', title='Trekking models', tint='#0b0b0c', img=('photo', 'sarb061', '50% 50%'), text='The compass moves outside, to a rotating bezel, and emergency signal codes are printed on the dial. Many collectors leave these out of the family. Seiko Japan’s own catalogue includes them.',
      facts=[('Movement', 'Automatic 6R15, 50 hours'), ('Case', 'Steel, 13.1 mm thick, 200 m'), ('New', 'External compass bezel')], refs=['sarb059', 'sarb061', 'sarb063']),
 dict(id='h2014', year='2014', title='Alpinist Digital', tint='#23282e', img=('white', 'sbel001'), text='The name goes on a tool for the climb itself. Developed with adventurer Gota Miura, the solar Alpinist reads altitude, pressure, temperature and direction, and shows climbing speed in metres an hour. In 2016 it connects to a phone. All were sold in Japan.',
      facts=[('Movement', 'Solar digital S822, then S830 and S810'), ('Case', 'Plastic, 44.8 to 48.1 mm wide, 100 m'), ('New', 'Climbing speed')], refs=['sbeb001', 'sbeb003', 'sbeb005', 'sbeb007', 'sbeb009', 'sbeb011', 'sbeb013', 'sbeb015', 'sbeb017', 'sbeb019', 'sbeb023', 'sbeb025', 'sbeb035', 'sbeb037', 'sbeb039', 'sbeb041', 'sbel001', 'sbel003', 'sbel005', 'sbel007', 'sbel009', 'sbek001', 'sbek003', 'sbek005', 'sbek007']),
 dict(id='h2020', year='2020', title='Prospex', tint='#1d2716', img=('cut', 'spb121'), text='The Alpinist joins Prospex, Seiko’s family of professional sports watches, and is offered worldwide. Power reserve rises to 70 hours. A 38 mm model without the compass ring follows in the same year.',
      facts=[('Movement', 'Automatic 6R35, 70 hours'), ('Case', 'Steel, 39.5 mm, 200 m'), ('New', 'See-through caseback')], refs=['spb117', 'spb119', 'spb121', 'spb123', 'spb155', 'spb157', 'spb159', 'spb209', 'spb210', 'spb211', 'spb212']),
 dict(id='h2021', year='2021', title='1959, again', tint='#06263d', img=('cut', 'spb249'), text='Seiko returns to the first Alpinist twice. The Re-creation follows it closely, in 1,959 pieces. The Modern Re-interpretation keeps the four peaks and brings them to a 38 mm case, in colours drawn from the mountains.',
      facts=[('Movement', '6L35 and 6R35'), ('Case', '36.6 mm and 38 mm'), ('New', 'The peaks of 1959')], refs=['sje085', 'spb241', 'spb243', 'spb245', 'spb249', 'spb251', 'spb259', 'spb289', 'spb435']),
 dict(id='h2023', year='2023', title='Mechanical GMT', tint='#0c2333', img=('cut', 'spb377'), text='The second time zone comes back, this time in a mechanical watch. The 24-hour hand sets on its own, and the movement runs for three days.',
      facts=[('Movement', 'Automatic 6R54, 72 hours'), ('Case', 'Steel, 39.5 mm, 13.6 mm thick'), ('New', 'Mechanical GMT')], refs=['spb377', 'spb379', 'spb409', 'spb493', 'sbej005', 'hbc007', 'hbc008j', 'hbc009j']),
 dict(id='h2025', year='2025', title='Alpinist Mechanical', tint='#1c2610', img=('cut', A + 'co03_x15.png', 'co03'), text='The Alpinist name returns to the dial, now directly beneath the Seiko logo. The case is thinner and harder, and the movement runs for three days.',
      facts=[('Movement', 'Automatic 6R55, 72 hours'), ('Case', 'Steel, 39.5 mm, 12.7 mm thick'), ('New', 'Alpinist logo at twelve')], refs=['spb503', 'spb505', 'spb507', 'hbc006']),
]

EVOLUTION = dict(cols=[('laurel-alpinist-14041', '1959', 'Laurel'), ('champion-850-alpinist-j13079', '1963', 'Champion 850'), ('alpinist-scvf009', '1995', 'SCVF009'), ('alpinist-8f56-sbcj031', '2003', 'SBCJ031'), ('sarb017', '2006', 'SARB017'), ('sbeb001', '2014', 'SBEB001'), ('spb121', '2020', 'SPB121'), ('spb249', '2021', 'SPB249'), ('spb377', '2023', 'SPB377'), ('spb507', '2025', 'SPB507')],
 rows=[
  ('Case', ['About 35 mm', '35.6 mm', '38 mm', 'Titanium', '39.5 mm', '44.8 mm', '39.5 mm', '38 mm', '39.5 mm', '39.5 mm']),
  ('Hands', ['Dauphine', 'Dauphine', 'Cathedral', 'Sword', 'Cathedral', 'Digital', 'Cathedral', 'Dauphine', 'Cathedral', 'Cathedral']),
  ('Markers', ['Four peaks', 'Sector dial', 'Arabic numerals', 'Numerals, 24-hour scale', 'Arabic numerals', 'Digital', 'Arabic numerals', 'Four peaks', 'Numerals at 12, 3, 6, 9', 'Arabic numerals']),
  ('Compass', ['None', 'None', 'Inner ring', 'Inner ring', 'Inner ring', 'Electronic', 'Inner ring', 'None', 'Inner ring', 'Inner ring']),
  ('Crowns', ['One', 'One', 'Two', 'Two', 'Two', 'Buttons', 'Two', 'One', 'Two', 'Two']),
  ('Dial signature', ['Alpinist', 'Alpinist', 'Alpinist, in red', 'Alpinist, in red', 'Automatic', 'Seiko', 'Prospex X', 'Prospex X', 'Prospex X', 'Alpinist, Prospex X']),
  ('Caseback', ['Screw-in', 'Mountain engraving', 'Mountain engraving', 'Mountain engraving', 'Mountain engraving', 'Stainless steel', 'See-through', 'See-through', 'See-through', 'See-through, mountain']),
  ('Movement', ['11 Laurel 55', '850', '4S15', '8F56', '6R15', 'S822', '6R35', '6R35', '6R54', '6R55']),
 ])

CC = 'https://calibercorner.com/'
MOVEMENTS = [  # calibre, years in the Alpinist, type, jewels, beat, reserve, accuracy, what changed, link
 ('11 Laurel 55', '1959', 'Hand-wound', '17', '18,000', None, None, 'A plainer relative of the Marvel movement, made at Suwa. Signed only “17 jewels”.', CC + 'list-of-seiko-watch-movements'),
 ('850', '1963', 'Disputed', '17', '18,000', None, None, 'Gave the Champion 850 its name.', CC + 'list-of-seiko-watch-movements'),
 ('4S15', '1995', 'Automatic', '25', '28,800', 40, '+25 / −15 s a day', 'The first automatic of the modern line.', CC + 'list-of-seiko-watch-movements'),
 ('8F56', '2003', 'Quartz', None, None, None, '±20 s a year', 'Perpetual calendar and GMT.', CC + 'list-of-seiko-watch-movements'),
 ('6R15', '2006', 'Automatic', '23', '21,600', 50, '+25 / −15 s a day', 'Longer reserve at a slower beat.', CC + 'seiko-caliber-6r15/'),
 ('S822', '2014', 'Solar digital', None, None, 'About 18 months in power save', '±20 s a month', 'Sensors for altitude, pressure, temperature and direction.', CC + 'list-of-seiko-watch-movements'),
 ('S830', '2016', 'Solar digital', None, None, None, '±20 s a month', 'Adds Bluetooth.', CC + 'list-of-seiko-watch-movements'),
 ('S810', '2016', 'Solar digital', None, None, 'About 20 months in power save', '±20 s a month', 'Bluetooth in a smaller case. S811 in the Heidi editions.', CC + 'list-of-seiko-watch-movements'),
 ('6R35', '2020', 'Automatic', '24', '21,600', 70, '+25 / −15 s a day', 'Twenty hours more.', CC + 'seiko-caliber-6r35/'),
 ('6L35', '2021', 'Automatic', '26', '28,800', 45, '+15 / −10 s a day', 'Slim, for the 1959 Re-creation.', CC + 'seiko-caliber-6l35/'),
 ('6R54', '2023', 'Automatic GMT', '24', '21,600', 72, '+25 / −15 s a day', 'An independent 24-hour hand.', CC + 'seiko-caliber-6r54/'),
 ('6R55', '2025', 'Automatic', '24', '21,600', 72, '+25 / −15 s a day', 'Three days.', CC + 'seiko-caliber-6r55/'),
]

MOUNTAINS = [  # research name, short, photo, caption line (sourced in context.json)
 ('Mount Fuji', 'Fuji', 'fuji-sunset', 'The highest mountain in Japan, and a UNESCO World Heritage site since 2013.', 0),
 ('Mount Kita (Kita-dake)', 'Kita', 'kitadake-cc0', 'Second only to Fuji, and the highest peak of the Japanese Alps.', 0),
 ('Mount Hotaka (Okuhotaka-dake)', 'Hotaka', 'okuhotaka-from-cho', 'The highest peak of the Northern Alps. Walter Weston climbed it in 1912.', 0),
 ('Mount Yari (Yari-ga-take)', 'Yari', 'yarigatake-from-jonen', 'The name means “spear”. First recorded ascent by the monk Banryu in 1828.', 1),
 ('Mount Tate (Tateyama)', 'Tate', 'mikurigaike-tate', 'One of Japan’s three holy mountains, and home to some of its few glaciers.', 1),
 ('Mount Shirouma (Hakuba)', 'Shirouma', 'hakuba-sanzan', 'Its snow valley, the Daisekkei, is one of the largest in Japan and lasts all year.', 1),
 ('Mount Tanigawa (Tanigawa-dake)', 'Tanigawa', 'tanigawa-panorama', 'It stands where weather from the continent meets weather from the Pacific.', 1),
 ('Daisetsuzan / Mount Asahi (Asahi-dake)', 'Asahi', 'daisetsuzan-asahidake', 'The highest mountain in Hokkaido.', 0),
]

ARCHIVE = [
 ('official-laurel-alpinist-1959', '1959', 'The first Alpinist', 'The Laurel Alpinist on its original leather pad. Shown by Seiko on its 1959 Alpinist Re-creation page.'),
 ('official-laurel-alpinist-1959-tags', '1959', 'Hang tags', 'The tags that came with the Laurel Alpinist. A blue mountain sits above the name.'),
 ('laurel-1913', '1913', 'The Laurel', 'Seikosha’s Laurel, the first wristwatch made in Japan. Its name returned on the Alpinist in 1959.'),
 ('kintaro-hattori', '1916', 'Kintaro Hattori', 'Founder of K. Hattori & Co. and Seikosha, the company that became Seiko.'),
 ('hattori-ginza-1946', '1946', 'The Hattori building', 'The clock-tower building in Ginza while it was requisitioned after the war.'),
 ('ginza-wako-clock', 'Today', 'The Hattori clock tower', 'The same building today, at Ginza 4-chome in Tokyo.'),
 ('weston-playground-3', '1918', 'Hotaka from the Tokugo Pass', 'A plate from Walter Weston’s The Playground of the Far East. Photograph by T. Z. Takano.'),
 ('weston-playground-2', '1918', 'Kamonji, the guide', 'Kamijo Kamonji, who guided Weston at Kamikochi. From the same book.'),
 ('weston-playground-1', '1918', 'Beneath the Alps', 'A valley under the Japanese Alps, from the same book.'),
 ('weston-relief-kamikochi', 'Kamikochi', 'The Weston relief', 'A bronze relief of Weston, set into the rock at Kamikochi.'),
]
CONTEXT = [  # year, text, context_facts id or page of Ryugo's book
 ('1905', 'The Japanese Alpine Club is founded, the country’s first mountaineering organisation.', 'jac'),
 ('1936', 'Yaichi Hotta of Rikkyo University leads the first ascent of Nanda Kot in the Himalayas, carrying a Seikosha pocket watch.', 2),
 ('1956', 'A Japanese expedition makes the first ascent of Manaslu, 8,163 metres, on 9 May.', 'manaslu'),
 ('1959', 'Seiko introduces the Laurel Alpinist, in anticipation of a trekking and mountaineering boom.', 'seiko-origin'),
 ('1965', 'Seiko’s first diver’s watch follows. Members of the Japanese Antarctic Research Expedition wear it from 1966.', 'seiko-expeditions'),
 ('2016', 'Japan observes Mountain Day as a national holiday for the first time, on 11 August.', 'mountain-day'),
]

BOOK = dict(title='The History of the Seiko Alpinist', author='Sadao Ryugo', url='https://www.amazon.com/History-Seiko-Alpinist-SADAO-RYUGO/dp/B0DNZXXZZ4',
 text='The most detailed study of the vintage Alpinist, in English and Japanese. It dates the launch to December 1959, names the movement, follows the watch through two factories and finds its export relatives.',
 note='Paperback, 120 pages, 2024. Page numbers on this site refer to this edition, read from pages 2 and 10 to 41 of an owner’s copy. Facts on the Champion models come from published pages and reviews of the 2022 edition.')
RYUGO = {'champion-alpinist-j13033', 'champion-850-alpinist-j13079'}
RYUGO_SRC = 'https://www.fratellowatches.com/book-review-the-history-of-the-seiko-alpinist-5-sports-speed-timer/'

BOOK_SRC = {'title': 'Sadao Ryugo, The History of the Seiko Alpinist (2024), pages 10 to 29', 'url': BOOK['url'], 'tier': 'press'}
# paraphrased from the 2024 edition: (heading, text, page)
LAUREL_BOOK = [
 ('Movement', 'Calibre 11 Laurel 55, a relative of the Marvel movement. It is signed “17 jewels”, and finishing that does not affect accuracy was left out to save cost.', '10, 18'),
 ('Case', 'The 14041 case and crown are the same as those of the Marvel, which sold for ¥5,550 with the same 17 jewels.', '24 to 29'),
 ('Factory', 'Developed and made at Suwa. Suwa Seikosha had become its own company in 1959, and the Alpinist name later passed to its sister factory, Daini, for the Champion.', '21 to 23'),
 ('White dial', 'It arrived a little after the black, sold for a short time and is the rarer of the two. The lines inside its caseback engraving are missing.', '16'),
 ('Band', 'A wide leather pad against cold and sweat. It was not waterproof, so few have survived.', '10 to 13'),
 ('Tags', 'The price was ¥4,500. A second tag recommends the watch for mountaineering and skiing.', '14'),
]
EXPORT = [
 ('Safir', 'Reference 14041', 'Believed to be the Laurel Alpinist under an export name, with the Laurel name still on the caseback. The example in the book was found in Turkey. Others turn up in the Middle East and Eastern Europe.', '30 to 33'),
 ('Champion', 'Reference 14041', 'The same hands and nearly the same dial, with a Champion movement completed in September 1960. Ryugo places it between the Laurel and the first Champion Alpinist. This one was found in the United States.', '34 to 37'),
 ('“…sons”', 'Dealer name partly lost', 'A worn dial from Pakistan, marked “Antimagnetic” and signed for a dealer whose name ends in “sons”. Ryugo thinks it may be the oldest of the three.', '38 to 41'),
]
