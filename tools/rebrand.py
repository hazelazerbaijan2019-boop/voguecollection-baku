# Cemal Yılmaz güzgüsünü (site/) Vogue Collection Baku-ya çevirir: mətn, əlaqə, loqo path-ları.
# İşlətmə: python3 -I tools/rebrand.py   (site/ yerində dəyişir; təkrar işlətmək zərərsizdir)
import json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / 'site'
LOGO = json.loads((ROOT / 'tools' / 'logo.json').read_text())

# Sıra vacibdir: uzun/xüsusi ifadələr ümumilərdən əvvəl.
PAIRS = [
    # --- Vogue şəkillərinə uyğun gəlməyən gəlinlik təsvirləri (az/en/ru)
    ('Hündür yaxa, uzun dantel qollar və açıq kürək. Qapalı görünür, arxadan isə cəsarətlidir.',
     'Dərin V yaxa, uzun dantel qollar və bədəni izləyən mermaid siluet.'),
    ('High neck, long lace sleeves and an open back: covered from the front, daring from behind.',
     'A deep V neckline, long lace sleeves and a mermaid line that follows the body.'),
    ('Высокий ворот, длинные кружевные рукава и открытая спина: закрыто спереди, смело сзади.',
     'Глубокий V-вырез, длинные кружевные рукава и силуэт «русалка» по фигуре.'),
    ('Açıq çiyin, büzməli uzun qollar və ətəkdə yüngül yarıq. Rəqs üçün sərbəst.',
     'Açıq çiyin, uzun dantel qollar və yumşaq açılan ətək. Rəqs üçün sərbəst.'),
    ('Off the shoulder with long puffed sleeves and a light slit in the skirt. Free enough to dance.',
     'Off the shoulder, long lace sleeves and a softly flaring skirt. Free enough to dance.'),
    ('Открытые плечи, длинные объёмные рукава и лёгкий разрез. Свободно для танца.',
     'Открытые плечи, длинные кружевные рукава и мягко расходящаяся юбка. Свободно для танца.'),
    ('Dantel korset, atlas ətək və büzməli qollar. Romantik, amma sadə xətlərlə.',
     'Açıq çiyin, dantel korset və uzun dantel qollar. Romantik, amma sadə xətlərlə.'),
    ('A lace corset, a satin skirt and puff sleeves. Romantic, with clean lines.',
     'Off the shoulder, a lace corset and long lace sleeves. Romantic, with clean lines.'),
    ('Кружевной корсет, атласная юбка и объёмные рукава. Романтично, но с чистыми линиями.',
     'Открытые плечи, кружевной корсет и длинные кружевные рукава. Романтично, но с чистыми линиями.'),
    ('Lələkli yaxa xətti, dantel qollar və atlas. Qış toyu üçün ideal.',
     'Açıq çiyin, parıltılı naxışlı uzun qollar və geniş ətək. Qış toyu üçün ideal.'),
    ('A feathered neckline, lace sleeves and satin. Ideal for a winter wedding.',
     'Off the shoulder, long sleeves with sparkling embroidery and a full skirt. Ideal for a winter wedding.'),
    ('Вырез с перьями, кружевные рукава и атлас. Идеально для зимней свадьбы.',
     'Открытые плечи, длинные рукава с блестящей вышивкой и пышная юбка. Идеально для зимней свадьбы.'),
    ('Peplum detalı və kvadrat yaxa. Müasir, bir az qrafik.',
     'Butikdə mankendə: dantel korset və uzun quyruq. Provada üzərinizdə görün.'),
    ('A peplum and a square neckline. Modern, a little graphic.',
     'On the mannequin in our boutique: a lace corset and a long train. See it on you at the fitting.'),
    ('Баска и квадратный вырез. Современно, немного графично.',
     'На манекене в нашем бутике: кружевной корсет и длинный шлейф. Примерьте, чтобы увидеть на себе.'),
    ('Sadə atlas, büzməli qollar, qısa quyruq. Kiçik ailə toyu üçün.',
     'Sərgidən: yüngül tül ətək və sadə korset. Kiçik ailə toyu üçün.'),
    ('Simple satin, puff sleeves and a short train. For an intimate family wedding.',
     'From the exhibition: a light tulle skirt and a simple corset. For an intimate family wedding.'),
    ('Простой атлас, объёмные рукава, короткий шлейф. Для камерной свадьбы.',
     'С выставки: лёгкая юбка из фатина и простой корсет. Для камерной свадьбы.'),
    ('Drapirovkalı atlas və zəng formalı çıxarılan qollar.',
     'Düz yaxalı atlas korset və geniş, həcmli ətək. Təmiz, heykəl kimi xətt.'),
    ('Draped satin and detachable bell sleeves.',
     'A straight-neck satin corset and a full, sculpted skirt. A clean, sculptural line.'),
    ('Драпированный атлас и съёмные рукава-колокола.',
     'Атласный корсет с прямым вырезом и пышная объёмная юбка. Чистая, скульптурная линия.'),
    ('Korsetdən ətəyə tökülən 3D çiçəklər. Ən romantik model.',
     'Dantel qollar, V yaxa və uzun duvaqla tamamlanan geniş ətək. Ən romantik model.'),
    ('3D flowers pouring from the corset into the skirt. Our most romantic piece.',
     'Lace sleeves, a V neckline and a full skirt finished with a long veil. Our most romantic piece.'),
    ('3D-цветы, стекающие с корсета на юбку. Самая романтичная модель.',
     'Кружевные рукава, V-вырез и пышная юбка с длинной фатой. Самая романтичная модель.'),
    ('g(`d18`,`inci`,`İnci`,`aline`,`sweetheart`,`none`,[`floral`,`lace`]',
     'g(`d18`,`inci`,`İnci`,`aline`,`sweetheart`,`none`,[`lace`]'),
    ('İnci · A-siluet · 3D çiçək aplikasiya', 'İnci · A-siluet · Dantel'),
    ('<dd>3D çiçək aplikasiya, Dantel</dd>', '<dd>Dantel</dd>'),
    # --- hekayə videolarının başlıqları (videolar dəyişib)
    ('{id:`story-1`,t:{az:`Saray zalında üzük`,en:`A ring in the palace hall`,ru:`Кольцо во дворцовом зале`}}',
     '{id:`story-1`,t:{az:`Butikdən toya`,en:`From our boutique to the wedding`,ru:`Из бутика — на свадьбу`}}'),
    ('{id:`story-5`,t:{az:`Balkonda rəqs`,en:`A dance on the balcony`,ru:`Танец на балконе`}}',
     '{id:`story-5`,t:{az:`Duvaq anı`,en:`The veil`,ru:`Момент с фатой`}}'),
    ('{id:`story-6`,t:{az:`Showroom-da prova`,en:`A fitting in the showroom`,ru:`Примерка в шоуруме`}}',
     '{id:`story-6`,t:{az:`Sərgidə prova`,en:`A fitting at the expo`,ru:`Примерка на выставке`}}'),
    ('{id:`showroom`,t:{az:`Atelyedən`,en:`From the atelier`,ru:`Из ателье`}}',
     '{id:`showroom`,t:{az:`Kolleksiyadan`,en:`From the collection`,ru:`Из коллекции`}}'),
    # --- hekayə: Türkiyə brendi / Bakı küçələri -> öz atelye, toy zalı
    ('Cemal Yılmaz Türkiyədə illərdir gəlinlik tikən moda evidir. Bakı showroom-u brendin kolleksiyalarını Azərbaycana gətirir və hər paltarı gəlinin öz ölçüsünə uyğunlaşdırır.',
     'Vogue Collection Bakıda öz atelyesi olan gəlinlik butikidir. Modelləri özümüz çizir, öz atelyemizdə tikir və hər paltarı gəlinin öz ölçüsünə uyğunlaşdırırıq.'),
    ('Cemal Yılmaz is a Turkish fashion house that has been making wedding dresses for years. The Baku showroom brings its collections to Azerbaijan and fits every dress to the bride who wears it.',
     'Vogue Collection is a bridal boutique in Baku with its own atelier. We draw our own designs, make them in our own workshop and fit every dress to the bride who wears it.'),
    ('Cemal Yılmaz — турецкий модный дом, который много лет шьёт свадебные платья. Шоурум в Баку привозит его коллекции в Азербайджан и подгоняет каждое платье по фигуре невесты.',
     'Vogue Collection — свадебный бутик в Баку со своим ателье. Мы сами рисуем модели, шьём их в своём ателье и подгоняем каждое платье по фигуре невесты.'),
    ('Ona görə gəlinlərimizin toy günlərini Bakının küçələrində çəkir və burada paylaşırıq.',
     'Ona görə gəlinlərimizin toy günlərini burada paylaşırıq.'),
    ('That is why we film our brides on their wedding days in the streets of Baku and share them here.',
     'That is why we share our brides on their wedding days here.'),
    ('Поэтому мы снимаем наших невест в день свадьбы на улицах Баку и делимся этим здесь.',
     'Поэтому мы делимся здесь днём свадьбы наших невест.'),
    ('Bunlar bizim gəlinlərin toy günləridir, Bakının küçələrində.', 'Bunlar bizim gəlinlərin toy günləridir.'),
    ('These are our brides on their wedding days, in the streets of Baku.', 'These are our brides on their wedding days.'),
    ('Это наши невесты в день свадьбы, на улицах Баку.', 'Это наши невесты в день свадьбы.'),
    ('toy günü kadrları və filmlər, Bakının küçələrində.', 'toy günü kadrları və filmlər.'),
    ('İstanbul ustalığı. Bakı küçələri.', 'Öz dizayn. Öz atelye.'),
    ('Istanbul craft. Baku streets.', 'Our own designs. Our own atelier.'),
    ('Стамбульское мастерство. Бакинские улицы.', 'Свой дизайн. Своё ателье.'),
    ('Türkiyə brendi · Bakı showroom', 'Luxury Atelier & Boutique'),
    ('Turkish house · Baku showroom', 'Luxury Atelier & Boutique'),
    ('Турецкий бренд · шоурум в Баку', 'Luxury Atelier & Boutique'),
    ('Türkiyə brendi, Bakıda showroom', 'Öz atelye, öz dizayn'),
    ('A Turkish house, a Baku showroom', 'Own atelier, own designs'),
    ('Турецкий бренд, шоурум в Баку', 'Своё ателье, свой дизайн'),
    ('Cemal Yılmaz: Türkiyə moda evi, Bakıda showroom. Öz atelye, ölçüyə görə düzəliş.',
     'Vogue Collection: Bakıda gəlinlik butiki. Öz dizayn, öz atelye, ölçüyə görə düzəliş.'),
    ('Azadlıq prospektində, işıqlı və sakit. Kofe hazırdır.', 'Azadlıq prospekti 101E, Bazar Store-un qarşısında.'),
    ('On Azadlig Avenue, bright and quiet. The coffee is ready.', '101E Azadlig Avenue, opposite Bazar Store.'),
    ('На проспекте Азадлыг, светло и спокойно. Кофе уже готов.', 'Проспект Азадлыг 101E, напротив Bazar Store.'),
    ('Bakının küçələri', 'Toy zalı'), ('The streets of Baku', 'The wedding hall'),
    ('Улицы Баку —', 'Свадебный зал —'), ('Улицы Баку', 'Свадебный зал'),
    ('Bakı küçələri', 'Toy zalı'),
    ('Gəlin və bəy Bakı küçəsində yeriyir', 'Gəlin və bəy toy günündə'),
    ('Gəlin və bəy Bakı küçəsində', 'Gəlin və bəy toy günündə'),
    # --- izləyici sayı (Instagram 2026-12-15: 27 568)
    ('102K izləyici', '27K izləyici'), ('102K followers', '27K followers'), ('102K подписчиков', '27K подписчиков'),
    ('`102K`', '`27K`'),
    # --- ad
    ('Cemal+Yilmaz+Fashion', 'Vogue+Collection'),
    ('Cemal Yılmaz Fashion', 'Vogue Collection'),
    ('Cemal Yılmaz', 'Vogue Collection'),
    ('cemalyilmazfashion_baku', 'voguecollection_baku'),
    ('cemalyilmaz-baku', 'voguecollection-baku'),
    ('cy-seen', 'vc-seen'),
    ('Cemal Yilmaz Baku', 'Vogue Collection Baku'), ('cemalyilmaz.az', 'voguecollection.az'),
    ('prova-cemal-yilmaz', 'prova-vogue-collection'),
    # --- əlaqə (Instagram bio: yalnız WhatsApp nömrəsi var)
    ('+994 12 440 51 60', '+994 55 277 56 35'),
    ('994124405160', '994552775635'),
]
# Ünvan nömrəsi: base64 içində "97g" ola bilər, ona görə yalnız tək söz kimi dəyiş.
REGEX = [(re.compile(r'(?<![A-Za-z0-9+/])97[gG](?![A-Za-z0-9+/])'), '101E')]

TEXT = ('.html', '.js', '.css', '.xml', '.txt', '.webmanifest', '.svg', '.json')

def logo_swap(s):
    s = re.sub(r'(class="lg-cy" d=")[^"]*"', lambda m: m.group(1) + LOGO['vc'] + '"', s)
    s = re.sub(r'(class="lg-word" d=")[^"]*"', lambda m: m.group(1) + LOGO['word'] + '"', s)
    s = re.sub(r'(class="lg-fashion" d=")[^"]*"', lambda m: m.group(1) + LOGO['baku'] + '"', s)
    s = re.sub(r'(\bje=`)M [^`]*`', lambda m: m.group(1) + LOGO['vc'] + '`', s)  # 3D monoqram
    return s

counts = {a: 0 for a, _ in PAIRS}
for f in SITE.rglob('*'):
    if f.suffix not in TEXT or 'three.module' in f.name:
        continue
    s0 = s = f.read_text(encoding='utf-8')
    for a, b in PAIRS:
        n = s.count(a)
        if n:
            counts[a] += n
            s = s.replace(a, b)
    for rx, b in REGEX:
        s = rx.sub(b, s)
    s = logo_swap(s)
    if s != s0:
        f.write_text(s, encoding='utf-8')

missed = [a for a, n in counts.items() if n == 0]
print('dəyişdi:', sum(counts.values()), '| tapılmadı:', len(missed))
for a in missed:
    print('  -', a[:70])

left = re.compile(r'Cemal|Y[ıi]lmaz|Türkiyə|Turkish|турецк|İstanbul|Стамбул|küçə|streets|улиц|102K|4405160|440 51 60', re.I)
bad = 0
for f in SITE.rglob('*'):
    if f.suffix in TEXT and 'three.module' not in f.name:
        for m in left.finditer(f.read_text(encoding='utf-8')):
            bad += 1
            if bad <= 15:
                t = f.read_text(encoding='utf-8')
                print('QALIB:', f.relative_to(SITE), t[max(0, m.start() - 50):m.end() + 50].replace('\n', ' '))
sys.exit(1 if bad else 0)
