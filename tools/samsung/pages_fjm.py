import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build_samsung import build, cards

ENERGY = ('მულტისპლიტ სისტემის ენერგოეფექტურობის კლასი განისაზღვრება შიდა და გარე ბლოკების კონკრეტულ კომბინაციაში. ზუსტ მაჩვენებელს გამოვითვლით თქვენი ობიექტის კონფიგურაციისთვის.',
          'For a multi-split system the energy efficiency class depends on the specific combination of indoor and outdoor units. We calculate the exact figure for your site configuration.')
REF = ('მაცივარაგენტი', 'Refrigerant', 'R410A')
PWR = ('კვება', 'Power supply', ('1 ფაზა, 220-240 V, 50/60 Hz', '1 phase, 220-240 V, 50/60 Hz'))
CTL = ('მართვა', 'Control', ('SmartThings · სადენიანი/უსადენო · BMS', 'SmartThings · wired/wireless · BMS'))
OUT = [('samsung-fjm-outdoor', 'main.avif', ('FJM გარე ბლოკი', 'FJM Outdoor Unit'))]
WIFI = ('feature-smart.webp', ('ჭკვიანი მართვა - SmartThings', 'Smart control - SmartThings'),
        ('MIM-H04N Wi-Fi მოდულით ტემპერატურასა და რეჟიმებს ტელეფონიდან მართავთ - სახლში თუ სახლის გარეთ. ბლოკი ასევე ერთვის შენობის მართვის (BMS) კონტურში.',
         'With the MIM-H04N Wi-Fi kit you set the temperature and mode from your phone, at home or away. The unit also integrates into a building management (BMS) loop.'))
mm = lambda s: (s + ' მმ', s + ' mm')
kg = lambda s: (s + ' კგ', s + ' kg')

mini = dict(
 slug='samsung-fjm-cassette-4way', series='FJM', ref='R410A',
 title=('Samsung FJM 4-დინებიანი კასეტური WindFree Mini (AJ026TNNDKH) - ბიომი', 'Samsung FJM 4-Way Cassette WindFree Mini (AJ026TNNDKH) - Biomi'),
 meta=('Samsung FJM 4-დინებიანი კასეტური WindFree Mini AJ026TNNDKH - 2.6-5.2 kW, 575 × 575 მმ, უქარო გაგრილება მულტისპლიტ სისტემაში. ბიომის მიწოდება და მონტაჟი.',
       'Samsung FJM 4-way cassette WindFree Mini AJ026TNNDKH - 2.6-5.2 kW, 575 × 575 mm, draught-free cooling in a multi-split system. Supply and installation by Biomi.'),
 crumb=('FJM 4-დინებიანი კასეტური', 'FJM 4-Way Cassette'),
 h1=('WindFree 4-დინებიანი კასეტური Mini', 'WindFree 4-Way Cassette Mini'),
 hub=('WindFree 4-დინებიანი კასეტური Mini', 'WindFree 4-Way Cassette Mini'), dtype='cassette,ceiling',
 hubname=('FJM WindFree 4-დინებიანი კასეტური Mini AJ026TNNDKH AJ035TNNDKH AJ052TNNDKH 4-way cassette', 'FJM WindFree 4-Way Cassette Mini AJ026TNNDKH AJ035TNNDKH AJ052TNNDKH'),
 gal=['main.avif', 'g1.avif', 'g2.avif', 'g3.avif'],
 models=[('AJ026TNNDKH-EA', '2.6', '2.9', dict(noise='33 / 29 / 24 dBA', air='9.0 / 8.2 / 6.9 m³/min', weight=kg('11.5'))),
         ('AJ035TNNDKH-EA', '3.5', '3.8', dict(noise='35 / 31 / 27 dBA', air='10.5 / 9.0 / 7.4 m³/min', weight=kg('11.5'))),
         ('AJ052TNNDKH-EA', '5.2', '5.6', dict(noise='39 / 36 / 32 dBA', air='10.5 / 9.0 / 7.4 m³/min', weight=kg('11.8')))],
 desc=('კომპაქტური 575 × 575 მმ კასეტური ბლოკი სტანდარტულ ჭერის ფილაში ჯდება. ოთხივე მიმართულებით მიედინება ჰაერი, WindFree™ რეჟიმში კი 9 000 მიკრო-ხვრელიდან - პირდაპირი ცივი ნაკადის გარეშე. სადრენაჟე ტუმბო ჩაშენებულია.',
       'A compact 575 × 575 mm cassette that drops into a standard ceiling tile. Air flows in all four directions, and in WindFree™ mode through 9,000 micro air holes instead - with no direct cold draught. The drain pump is built in.'),
 type=('FJM - 4-დინებიანი კასეტური Mini (575 × 575 მმ), WindFree™', 'FJM - 4-way cassette Mini (575 × 575 mm), WindFree™'),
 rows=[PWR, REF,
       ('ზომები (W×H×D)', 'Dimensions (W×H×D)', mm('575 × 250 × 575')),
       ('პანელი', 'Panel', ('PC4SUFMAN, 620 × 57 × 620 მმ', 'PC4SUFMAN, 620 × 57 × 620 mm')),
       ('@weight', ('წონა', 'Net weight')),
       ('@noise', ('ხმაური (მაღალი / საშუალო / დაბალი)', 'Sound pressure (high / mid / low)')),
       ('@air', ('ჰაერის ხარჯი (მაღალი / საშუალო / დაბალი)', 'Airflow (high / mid / low)')),
       ('სადრენაჟე ტუმბო', 'Drain pump', ('ჩაშენებული, აწევა 750 მმ-მდე', 'Built in, lifts up to 750 mm')),
       ('ფილტრი', 'Filter', ('ჩაშენებული', 'Built in')), CTL],
 feat=[('feature-windfree.avif', ('WindFree™ - გაგრილება ქარის გარეშე', 'WindFree™ - cooling without the draught'),
        ('როცა ოთახი სასურველ ტემპერატურამდე გრილდება, ფრთები იხურება და ჰაერი 9 000 მიკრო-ხვრელიდან ნელა გამოდის. სიგრილე რჩება, ნაკადი კი კანზე არ იგრძნობა.',
         'Once the room reaches the set temperature the blades close and air leaves slowly through 9,000 micro air holes. The room stays cool, but no stream of air hits the skin.')),
       ('feature-blade.avif', ('ფართო, 64 მმ-იანი ფრთა', 'A wide 64 mm blade'),
        ('ფართო ფრთა ჰაერს უფრო შორს გზავნის და ოთახი თანაბრად გრილდება. თითოეული ფრთის დახრა ცალკე რეგულირდება, ამიტომ ნაკადს იქით მიმართავთ, საითაც გსურთ.',
         'The wide blade throws air further, so the room cools evenly. Each blade is angled separately, so you decide where the air goes.')),
       ('feature-saving.avif', ('55%-მდე ნაკლები ელექტროენერგია', 'Up to 55% less electricity'),
        ('Samsung-ის მონაცემებით, WindFree™ რეჟიმი სწრაფ გაგრილებასთან შედარებით 55%-მდე ნაკლებ ელექტროენერგიას ხარჯავს.',
         "By Samsung's figures, WindFree™ mode uses up to 55% less electricity than fast cooling.")),
       ('feature-pump.avif', ('ჩაშენებული სადრენაჟე ტუმბო', 'Built-in drain pump'),
        ('ტუმბო კონდენსატს 750 მმ-მდე სიმაღლეზე წევს, უკუსარქველი კი წყალს უკან არ უშვებს. მონტაჟი მარტივდება იქაც, სადაც მილისთვის საჭირო დახრა ვერ კეთდება.',
         'The pump lifts condensate by up to 750 mm and a check valve stops it running back. That makes installation possible where the pipe cannot be given enough slope.')),
       WIFI],
 mates=OUT, acc=['PC4SUFMAN', 'AR-EH03E', 'MWR-SH11N', 'MWR-WG00LN', 'MWR-WE13N', 'MIM-H04N', 'MRW-TA'], energy=ENERGY,
 related=[('samsung-dvm-cassette-4way', 'am045nnndeh-1.avif', ('DVM 4-დინებიანი კასეტური Mini', 'DVM 4-Way Cassette Mini')),
          ('samsung-fjm-duct-low-static', 'main.avif', ('არხული - დაბალი სტატიკური წნევა', 'Ducted - Low Static Pressure'))],
 cmp=dict(title=('FJM სერიის შედარება', 'FJM series comparison'),
  cols=[('samsung-fjm-cassette-4way', 'main.avif', ('4-დინ. კასეტური', '4-Way Cassette')),
        ('samsung-fjm-windfree', 'main.avif', ('1-დინ. კასეტური', '1-Way Cassette')),
        ('samsung-fjm-wall-windfree', 'main.avif', ('კედლის WindFree', 'Wall WindFree'))],
  rows=[(('მოდელი', 'Model'), ['AJ026TNNDKH', 'AJ026TN1DKH', 'AJ035TNAPKH']),
        (('ტიპი', 'Type'), [('4-დინ. კასეტური', '4-way cassette'), ('1-დინ. კასეტური', '1-way cassette'), ('კედლის', 'Wall-mounted')]),
        (('გაგრილება', 'Cooling'), ['2.6-5.2 kW', '2.6-3.5 kW', '2.0-6.2 kW']),
        ('WindFree™', [('კი', 'Yes')] * 3),
        (('მაცივარაგენტი', 'Refrigerant'), ['R410A'] * 3)]))

S = ['main.avif', 'g1.avif', 'g2.avif', 'g3.avif']
B = ['aj050-1.avif', 'aj050-2.avif', 'aj050-3.avif', 'aj050-4.avif']
wall = dict(
 slug='samsung-fjm-wall', series='FJM', ref='R410A',
 title=('Samsung FJM კედლის ბლოკი (AJ025TNTDKH) - ბიომი', 'Samsung FJM Wall-mounted Unit (AJ025TNTDKH) - Biomi'),
 meta=('Samsung FJM კედლის შიდა ბლოკი AJ025TNTDKH - 2.5-5.0 kW, მულტისპლიტ სისტემისთვის, ხმაური 23 dBA-დან, პულტი კომპლექტში. ბიომის მიწოდება და მონტაჟი.',
       'Samsung FJM wall-mounted indoor unit AJ025TNTDKH - 2.5-5.0 kW for a multi-split system, from 23 dBA, remote included. Supply and installation by Biomi.'),
 crumb=('FJM კედლის ბლოკი', 'FJM Wall-mounted Unit'), h1=('FJM კედლის ბლოკი', 'FJM Wall-mounted Unit'),
 hub=('FJM კედლის ბლოკი', 'FJM Wall-mounted Unit'), dtype='wall',
 hubname=('FJM კედლის ბლოკი AJ025TNTDKH AJ035TNTDKH AJ050TNTDKH wall', 'FJM Wall-mounted Unit AJ025TNTDKH AJ035TNTDKH AJ050TNTDKH wall'),
 gal=S,
 models=[('AJ025TNTDKH-EA', '2.5', '3.2', dict(size=mm('820 × 299 × 215'), weight=kg('9.1'), noise='37 / 23 dBA'), S),
         ('AJ035TNTDKH-EA', '3.5', '4.0', dict(size=mm('820 × 299 × 215'), weight=kg('9.1'), noise='38 / 23 dBA'), S),
         ('AJ050TNTDKH-EA', '5.0', '6.0', dict(size=mm('1055 × 299 × 215'), weight=kg('11.5'), noise='41 / 30 dBA'), B)],
 desc=('FJM მულტისპლიტ სისტემის სტანდარტული კედლის ბლოკი სახლისა და ოფისისთვის. ღამის რეჟიმში ხმაური 23 dBA-დან იწყება, ფილტრი ბლოკის ზედა მხრიდან ადვილად იხსნება, უსადენო პულტი კი კომპლექტში შედის.',
       'The standard wall-mounted unit of the FJM multi-split system, for homes and offices. Night mode runs from 23 dBA, the filter slides out from the top, and a wireless remote is included.'),
 type=('FJM - კედლის, სტანდარტული', 'FJM - wall-mounted, standard'),
 rows=[PWR, REF,
       ('@size', ('ზომები (W×H×D)', 'Dimensions (W×H×D)')),
       ('@weight', ('წონა', 'Net weight')),
       ('@noise', ('ხმაური (მაღალი / ღამის რეჟიმი)', 'Sound pressure (high / night mode)')),
       ('ფილტრი', 'Filter', ('ჩაშენებული, ირეცხება', 'Built in, washable')),
       ('პულტი', 'Remote', ('უსადენო, კომპლექტში', 'Wireless, included')), CTL],
 feat=[('feature-quiet.avif', ('ჩუმი ღამის რეჟიმი - 23 dBA-დან', 'Quiet at night - from 23 dBA'),
        ("ღამის რეჟიმში 2.5 და 3.5 kW მოდელების ხმაური 23 dBA-ია, 5.0 kW-იანისა კი 30 dBA. good'sleep ფუნქცია ძილის განმავლობაში ტემპერატურას თავად არეგულირებს.",
         "In night mode the 2.5 and 3.5 kW models run at 23 dBA and the 5.0 kW model at 30 dBA. The good'sleep function adjusts the temperature through the night on its own.")),
       ('feature-multi.avif', ('ერთი გარე ბლოკი, რამდენიმე ოთახი', 'One outdoor unit, several rooms'),
        ('FJM გარე ბლოკს მოდელის მიხედვით 2-დან 5-მდე შიდა ბლოკი უერთდება. თითოეულ ოთახში ტემპერატურა ცალკე რეგულირდება.',
         'Depending on the model, an FJM outdoor unit runs from 2 to 5 indoor units. Each room keeps its own temperature.')),
       ('feature-filter.webp', ('ფილტრი, რომელიც ადვილად ირეცხება', 'A filter that is easy to wash'),
        ('ფილტრი ბლოკის ზედა მხრიდან იხსნება. გაწმენდის დრო რომ მოვა, ამას ეკრანზე ნიშანი შეგახსენებთ.',
         'The filter slides out from the top of the unit, and an indicator on the display tells you when it is due for cleaning.')),
       ('feature-modes.webp', ('სწრაფი რეჟიმი და ავტომატური გაწმენდა', 'Fast mode and auto clean'),
        ('Fast რეჟიმი ოთახს მოკლე დროში აგრილებს ან ათბობს. Auto Clean ფუნქცია კი ბლოკის უსიამოვნო სუნს აცილებს.',
         'Fast mode cools or heats the room quickly. Auto Clean gets rid of unpleasant smells from inside the unit.')),
       WIFI],
 mates=OUT, acc=['MWR-SH11N', 'MWR-WG00LN', 'MWR-WE13N', 'MIM-H04N'], energy=ENERGY,
 related=[('samsung-fjm-cassette-4way', 'main.avif', ('WindFree 4-დინებიანი კასეტური Mini', 'WindFree 4-Way Cassette Mini')),
          ('samsung-fjm-windfree', 'main.avif', ('WindFree 1-დინებიანი კასეტური', 'WindFree 1-Way Cassette'))],
 cmp=dict(title=('FJM სერიის შედარება', 'FJM series comparison'),
  cols=[('samsung-fjm-wall', 'main.avif', ('კედლის', 'Wall-mounted')),
        ('samsung-fjm-wall-windfree', 'main.avif', ('კედლის WindFree', 'Wall WindFree')),
        ('samsung-fjm-duct-low-static', 'main.avif', ('არხული', 'Duct'))],
  rows=[(('მოდელი', 'Model'), ['AJ025TNTDKH', 'AJ035TNAPKH', 'AJ026TNLPKH']),
        (('ტიპი', 'Type'), [('კედლის', 'Wall-mounted'), ('კედლის', 'Wall-mounted'), ('არხული', 'Duct')]),
        (('გაგრილება', 'Cooling'), ['2.5-5.0 kW', '2.0-6.2 kW', '2.6-7.1 kW']),
        ('WindFree™', ['-', ('კი', 'Yes'), '-']),
        (('მაცივარაგენტი', 'Refrigerant'), ['R410A'] * 3)]))

if __name__ == '__main__':
    for p in (mini, wall):
        for l in ('ka', 'en'):
            build(p, l)
    cards(mini, 'samsung-fjm-windfree')
    cards(wall, 'samsung-fjm-wall-windfree')
