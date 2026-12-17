import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_samsung import build, cards, ACC, REPO

ACC['MIM-C02N'] = ('დიაგნოსტიკური მოწყობილობა (S-NET Pro 2)', 'Diagnostic tool (S-NET Pro 2)')
ACC['AR-CH01E'] = ('უსადენო პულტი მზის ელემენტით', 'Solar-cell wireless remote')
for k in ('MXJ-YA1509M', 'MXJ-YA2512M'):
    ACC[k] = ('განშტოების კვანძი', 'Y-branch joint')

ENERGY = ('ენერგოეფექტურობის კლასი განისაზღვრება შიდა და გარე ბლოკების კონკრეტულ კომბინაციაში. ზუსტ მაჩვენებელს გამოვითვლით თქვენი ობიექტის კონფიგურაციისთვის.',
          'The energy efficiency class depends on the specific combination of indoor and outdoor units. We calculate the exact figure for your site configuration.')
REF = ('მაცივარაგენტი', 'Refrigerant', 'R410A')
CTL = ('მართვა', 'Control', ('SmartThings · სადენიანი/უსადენო · BMS', 'SmartThings · wired/wireless · BMS'))
mm = lambda s: (s + ' მმ', s + ' mm')
kg = lambda s: (s + ' კგ', s + ' kg')


def s2(code, c, h, size, w, noise, air, n, seer):
    return (f'{code}/EU', c, h, dict(size=mm(size), weight=kg(w), noise=noise + ' dBA', air=air + ' m³/min',
                                     indoor=(n + '-მდე', 'up to ' + n), seer=seer))


N, W = '930 × 1695 × 765', '1295 × 1695 × 765'
out = dict(
 slug='samsung-dvm-s2-outdoor', series='DVM', ref='R410A',
 title=('Samsung DVM S2 გარე ბლოკი (AM120AXVAGH) - ბიომი', 'Samsung DVM S2 Outdoor Unit (AM120AXVAGH) - Biomi'),
 meta=('Samsung DVM S2 VRF გარე ბლოკი AM120AXVAGH - 33.6-72.8 kW, თბური ტუმბო, გათბობა -25 °C-მდე, ერთ აგრეგატზე 47-მდე შიდა ბლოკი. ბიომის მიწოდება და მონტაჟი.',
       'Samsung DVM S2 VRF outdoor unit AM120AXVAGH - 33.6-72.8 kW heat pump, heating down to -25 °C, up to 47 indoor units per outdoor unit. Supply and installation by Biomi.'),
 crumb=('DVM S2 გარე ბლოკი', 'DVM S2 Outdoor Unit'), h1=('DVM S2 გარე ბლოკი', 'DVM S2 Outdoor Unit'),
 hub=('DVM S2 გარე ბლოკი', 'DVM S2 Outdoor Unit'), dtype='outdoor',
 hubname=tuple('DVM S2 ' + w + ' VRF AM120AXVAGH AM140AXVAGH AM160AXVAGH AM180AXVAGH AM200AXVAGH AM220AXVAGH AM260AXVAGH' for w in ('გარე ბლოკი outdoor', 'outdoor unit')),
 gal=['main.avif'],
 models=[s2('AM120AXVAGH', '33.6', '33.6', N, '205', '61 / 63', '196', '21', '6.60 / 4.40'),
         s2('AM140AXVAGH', '40.0', '40.0', N, '207', '63 / 65', '210', '26', '6.40 / 4.20'),
         s2('AM160AXVAGH', '45.0', '45.0', W, '242', '60 / 62', '303', '29', '6.50 / 4.30'),
         s2('AM180AXVAGH', '50.4', '50.4', W, '242', '61 / 64', '324', '32', '6.10 / 4.20'),
         s2('AM200AXVAGH', '56.0', '56.0', W, '268', '61 / 63', '313', '36', '6.20 / 4.10'),
         s2('AM220AXVAGH', '61.6', '61.6', W, '301', '64 / 65', '342', '40', '5.90 / 4.10'),
         s2('AM260AXVAGH', '72.8', '68.0', W, '325', '65 / 67', '365', '47', '5.10 / 3.70')],
 desc=('VRF სისტემის გარე ბლოკი დიდი ობიექტებისთვის - სასტუმროსთვის, ოფისისთვის, სავაჭრო ცენტრისთვის. ერთ აგრეგატს მოდელის მიხედვით 21-დან 47-მდე შიდა ბლოკი უერთდება, გათბობა კი გარეთ -25 °C-მდე ყინვაშიც მუშაობს.',
       'A VRF outdoor unit for large sites - hotels, offices, shopping centres. Depending on the model, one unit serves up to 21-47 indoor units, and heating keeps working down to -25 °C outside.'),
 type=('DVM S2 - VRF გარე ბლოკი (თბური ტუმბო)', 'DVM S2 - VRF outdoor unit (heat pump)'),
 rows=[('კვება', 'Power supply', ('3 ფაზა, 380-415 V, 50 Hz', '3 phase, 380-415 V, 50 Hz')), REF,
       ('@indoor', ('შიდა ბლოკების რაოდენობა', 'Connectable indoor units')),
       ('@seer', ('SEER / SCOP (არხული შიდა ბლოკებით)', 'SEER / SCOP (with ducted units)')),
       ('მუშაობა გარე ტემპერატურაზე', 'Outdoor operating range', ('გაგრილება -5…+50 °C · გათბობა -25…+24 °C', 'Cooling -5…+50 °C · heating -25…+24 °C')),
       ('მილსადენის სიგრძე', 'Piping length', ('220 მ-მდე', 'up to 220 m')),
       ('@size', ('ზომები (W×H×D)', 'Dimensions (W×H×D)')),
       ('@weight', ('წონა', 'Net weight')),
       ('@noise', ('ხმაური (გაგრილება / გათბობა)', 'Sound pressure (cooling / heating)')),
       ('@air', ('ჰაერის ხარჯი', 'Airflow')), CTL],
 acc=['AR-EH03E', 'AR-KH03E', 'AR-CH01E', 'MWR-SH11N', 'MWR-WG01LN', 'MWR-WE13N', 'MIM-H04N', 'MRW-TA', 'MXJ-YA1509M', 'MXJ-YA2512M', 'MIM-C02N'],
 energy=ENERGY,
 related=[('samsung-dvm-outdoor', 'main.avif', ('DVM S Eco გარე ბლოკი', 'DVM S Eco Outdoor Unit')),
          ('samsung-dvm-360', 'front.avif', ('DVM S 360° კასეტური', 'DVM S 360° Cassette')),
          ('samsung-dvm-fresh-air', 'main.avif', ('სუფთა ჰაერის არხული ბლოკი', 'Fresh-Air Ducted Unit'))],
 cmp=dict(title=('DVM გარე ბლოკების შედარება', 'DVM outdoor unit comparison'),
  cols=[('samsung-dvm-s2-outdoor', 'main.avif', 'DVM S2'), ('samsung-dvm-outdoor', 'main.avif', 'DVM S Eco')],
  rows=[(('მოდელი', 'Model'), ['AM120AXVAGH', 'AM040TXMDEH']),
        (('გაგრილება', 'Cooling'), ['33.6-72.8 kW', '12.1-33.6 kW']),
        (('გათბობა', 'Heating'), ['33.6-68.0 kW', '13.5-33.6 kW']),
        (('მაცივარაგენტი', 'Refrigerant'), ['R410A', 'R410A'])]))


def oap(code, c, h, size, w, noise, air, esp, img):
    return (f'{code}/TK', c, h, dict(size=mm(size), weight=kg(w), noise=noise + ' dBA', air=air + ' m³/min', esp=esp + ' Pa'), [img])


fresh = dict(
 slug='samsung-dvm-fresh-air', series='DVM', ref='R410A',
 title=('Samsung DVM სუფთა ჰაერის არხული ბლოკი (AM140MNEPEH) - ბიომი', 'Samsung DVM Fresh-Air Ducted Unit (AM140MNEPEH) - Biomi'),
 meta=('Samsung DVM სუფთა ჰაერის არხული ბლოკი AM140MNEPEH - 14.0-28.0 kW, 100% გარე ჰაერი, გაგრილებული ან გამთბარი, VRF სისტემაში. ბიომის მიწოდება და მონტაჟი.',
       'Samsung DVM fresh-air ducted unit AM140MNEPEH - 14.0-28.0 kW, 100% outdoor air, cooled or heated, within a VRF system. Supply and installation by Biomi.'),
 crumb=('DVM სუფთა ჰაერის ბლოკი', 'DVM Fresh-Air Unit'),
 h1=('სუფთა ჰაერის არხული ბლოკი', 'Fresh-Air Ducted Unit'), hub=('სუფთა ჰაერის არხული ბლოკი', 'Fresh-Air Ducted Unit'), dtype='duct',
 hubname=('DVM სუფთა ჰაერის არხული ბლოკი OAP AM140MNEPEH AM220MNEPEH AM280MNEPEH fresh air duct', 'DVM fresh-air ducted unit OAP outdoor air processing AM140MNEPEH AM220MNEPEH AM280MNEPEH duct'),
 gal=['main.avif'],
 models=[oap('AM140MNEPEH', '14.0', '8.9', '1210 × 370 × 656', '49', '42', '18', '150 / 200 / 250', 'main.avif'),
         oap('AM220MNEPEH', '22.4', '13.9', '1360 × 460 × 910', '81.5', '46', '28', '180 / 230 / 290', 'am220.avif'),
         oap('AM280MNEPEH', '28.0', '17.4', '1360 × 460 × 910', '81.5', '47', '35', '200 / 250 / 300', 'am220.avif')],
 desc=('ბლოკი შენობაში 100%-ით გარე ჰაერს შემოიტანს, წინასწარ გაგრილებულს ან გამთბარს, და არხებით ოთახებში ანაწილებს. DVM სისტემის სხვა შიდა ბლოკებთან ერთად იმავე გარე აგრეგატს უერთდება, ამიტომ ვენტილაციასა და კონდიცირებას ერთი სისტემა ემსახურება.',
       'The unit brings 100% outdoor air into the building, already cooled or heated, and delivers it through ducts. It shares an outdoor unit with the other DVM indoor units, so one system handles both ventilation and air conditioning.'),
 type=('DVM - არხული, სუფთა ჰაერის დამუშავება (OAP)', 'DVM - ducted, outdoor air processing (OAP)'),
 rows=[('კვება', 'Power supply', ('1 ფაზა, 220-240 V, 50 Hz', '1 phase, 220-240 V, 50 Hz')), REF,
       ('@air', ('სუფთა ჰაერის ხარჯი', 'Fresh airflow')),
       ('@esp', ('სტატიკური წნევა (მინ. / სტანდ. / მაქს.)', 'Static pressure (min / std / max)')),
       ('გარე ჰაერის ტემპერატურა', 'Outdoor air range', ('-5…+52 °C', '-5…+52 °C')),
       ('@size', ('ზომები (W×H×D)', 'Dimensions (W×H×D)')),
       ('@weight', ('წონა', 'Net weight')),
       ('@noise', ('ხმაური', 'Sound pressure')),
       ('სადრენაჟე ტუმბო', 'Drain pump', ('არ შედის, ცალკე შეკვეთით', 'Not included, optional')),
       ('ფილტრი', 'Filter', ('მოსახსნელი, ირეცხება', 'Removable, washable')), CTL],
 mates=[('samsung-dvm-s2-outdoor', 'main.avif', ('DVM S2 გარე ბლოკი', 'DVM S2 Outdoor Unit')),
        ('samsung-dvm-outdoor', 'main.avif', ('DVM S Eco გარე ბლოკი', 'DVM S Eco Outdoor Unit'))],
 acc=['MWR-SH11N', 'MWR-WG01LN', 'MWR-WE13N', 'MIM-H04N'],
 energy=ENERGY,
 related=[('samsung-dvm-duct-mid', 'am022dnmdkh-1.avif', ('DVM არხული - საშუალო სტატ. წნევა', 'DVM Duct - Medium Static Pressure')),
          ('samsung-dvm-360', 'front.avif', ('DVM S 360° კასეტური', 'DVM S 360° Cassette'))])


def edit(fn, pairs):
    t = open(REPO + fn, 'rb').read().decode('utf-8')
    for old, new in pairs:
        if new in t:
            continue
        assert t.count(old) == 1, (fn, old[:70], t.count(old))
        t = t.replace(old, new)
    open(REPO + fn, 'wb').write(t.encode('utf-8'))
    print('edited', fn)


def eco():
    """AM120BXMWGH/EU joins the existing DVM S Eco page; the diagnostic tool joins its accessories."""
    for i, sx in enumerate(('', '-en')):
        c = '          <button class="chip" type="button" data-model="AM100KXMDGH/TK" data-alt="AM100KXMDGH/TK" data-cool="28.0 kW" data-heat="31.5 kW">28.0 kW</button>\r\n'
        y = ('<b>MXJ-YA2512M</b><span>' + ACC['MXJ-YA2512M'][i] + '</span></span></div>\r\n')
        n = ACC['MIM-C02N'][i]
        edit(f'samsung-dvm-outdoor{sx}.html', [
            (c, c + '          <button class="chip" type="button" data-model="AM120BXMWGH/EU" data-alt="AM120BXMWGH/EU" data-cool="33.6 kW" data-heat="33.6 kW">33.6 kW</button>\r\n'),
            ('AM100KXMDGH 28.0 kW</td>', 'AM100KXMDGH 28.0 · AM120BXMWGH 33.6 kW</td>'),
            (('აქსესუარების ნახვა', 'Show accessories')[i] + ' (10)', ('აქსესუარების ნახვა', 'Show accessories')[i] + ' (11)'),
            (y, y + f'          <div class="acc"><span class="acc__img"><img src="../assets/img/accessories/MIM-C02N.avif" alt="{n}" loading="lazy"></span><span class="acc__body"><b>MIM-C02N</b><span>{n}</span></span></div>\r\n')])
        t = open(REPO + f'samsung-dvm-outdoor{sx}.html', 'rb').read().decode('utf-8')
        t = t.replace('AM040TXMDEH - 12.1-28.0 kW', 'AM040TXMDEH - 12.1-33.6 kW')
        open(REPO + f'samsung-dvm-outdoor{sx}.html', 'wb').write(t.encode('utf-8'))
        for hub in ('samsung', 'vrf-vrv'):
            edit(f'{hub}{sx}.html', [('data-name="DVM outdoor VRF AM040TXMDEH"', 'data-name="DVM S Eco outdoor VRF AM040TXMDEH AM050TXMDEH AM060TXMDEH AM080FXMDGH AM100KXMDGH AM120BXMWGH"')])


if __name__ == '__main__':
    for p in (out, fresh):
        for l in ('ka', 'en'):
            build(p, l)
    cards(out, 'samsung-dvm-outdoor')
    cards(fresh, 'samsung-dvm-duct-mid')
    eco()
