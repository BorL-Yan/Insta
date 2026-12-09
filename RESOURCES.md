# Ռեսուրսներ · Ресурсы

Ինչ տառատեսակներ, արտաքին հասցեներ, իկոնկաներ և նկարներ են օգտագործված երկու քննական աշխատանքներում։
Ресурсы, использованные в обеих работах: шрифты, внешние адреса, иконки и картинки. Русская версия — [ниже](#русская-версия).

---

## 1. Տառատեսակներ

| Տարբերակ | Տառատեսակ | Կշիռներ | Աղբյուր | Լիցենզիա |
|---|---|---|---|---|
| Հայերեն (№ 1, № 2) | **Noto Sans Armenian** | 400, 600, 700 | Google Fonts | SIL Open Font License 1.1 |
| Ռուսերեն (№ 1, № 2) | **Noto Sans** | 400, 600, 700 | Google Fonts | SIL Open Font License 1.1 |

```html
<!-- հայերեն -->
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+Armenian:wght@400;600;700&display=swap" rel="stylesheet">
<!-- ռուսերեն -->
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700&display=swap" rel="stylesheet">
```

```css
body { font-family: "Noto Sans Armenian", sans-serif; }   /* հայերեն */
body { font-family: "Noto Sans", sans-serif; }            /* ռուսերեն */
```

**Ինչու երկու տառատեսակ.** Google Fonts-ում չկա տառատեսակ, որն ունենա և՛ հայերեն, և՛ կիրիլիցա տառեր։ Noto Sans Armenian-ն ունի հայերեն և լատինական տառեր, Noto Sans-ը՝ կիրիլիցա և լատինական, բայց ոչ հայերեն։ Երկուսն էլ նույն Noto ընտանիքից են, ուստի տարբերակները նույն տեսքն ունեն։

## 2. Արտաքին հասցեներ

Էջերը ինտերնետից բեռնում են միայն տառատեսակները և իկոնկաները։ JavaScript, վերլուծություն (analytics) կամ արտաքին նկարներ չկան։

| Հասցե | Ինչ է բեռնում | Որտեղ է օգտագործված |
|---|---|---|
| `https://fonts.googleapis.com/css2?family=Noto+Sans+Armenian:wght@400;600;700&display=swap` | Հայերեն տառատեսակի CSS-ը | `solution/`, `final-exam/task.html`, գլխավոր `index.html` |
| `https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700&display=swap` | Ռուսերեն տառատեսակի CSS-ը | `solution-ru/`, `final-exam-ru/task.html`, գլխավոր `index.html` |
| `https://fonts.gstatic.com/...` | Տառատեսակի ֆայլերը (`.woff2`). բեռնվում են ինքնաշխատ վերևի CSS-ից | — |
| `https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css` | Font Awesome 6.7.2 Free՝ CSS-ը և իկոնկաների ֆայլերը (`webfonts/`) | `solution/`, `solution-ru/`, գլխավոր `index.html` |

Եթե դասարանի ցանցը սահմանափակված է, պետք է բաց լինեն այս երեք դոմենները՝ **fonts.googleapis.com**, **fonts.gstatic.com**, **cdnjs.cloudflare.com**։ Առանց ինտերնետի էջերը կաշխատեն, բայց տառատեսակը կփոխարինվի համակարգայինով, իսկ իկոնկաները չեն երևա (առաջադրանքում թույլատրված է դնել էմոջի)։

Կայքը ինտերնետում՝ **https://raw.githack.com/BorL-Yan/Insta/HEAD/index.html** (GitHub Pages-ը միացնելուց հետո՝ նաև https://borl-yan.github.io/Insta/)։ Այս հղումներն էլ բեռնվում են raw.githack.com-ից։

## 3. Իկոնկաներ (Font Awesome 6 Free)

### № 1 «Ճամփա»

| Class | Որտեղ |
|---|---|
| `fa-solid fa-mountain-sun` | Լոգո (header, footer) |
| `fa-solid fa-route` | Առավելություն «30+ երթուղի» |
| `fa-solid fa-user-tie` | Առավելություն «Փորձառու գիդեր» |
| `fa-solid fa-bus` | Առավելություն «Նոր ավտոբուսներ» |
| `fa-solid fa-wallet` | Առավելություն «Մատչելի գներ» |
| `fa-regular fa-clock` | Տուրի տևողությունը (6 քարտ) |
| `fa-solid fa-location-dot` | Տուրի մարզը (6 քարտ), հասցեն footer-ում |
| `fa-solid fa-phone` | Հեռախոս (footer) |
| `fa-solid fa-envelope` | Էլ. փոստ (footer) |
| `fa-brands fa-facebook-f` · `fa-instagram` · `fa-youtube` · `fa-telegram` | Սոցցանցերի կոճակները (footer) |

### № 2 «Այգի»

| Class | Որտեղ |
|---|---|
| `fa-solid fa-seedling` | Լոգո (header, footer) |
| `fa-solid fa-arrow-right` | «Պատվիրել» կոճակը (hero) |
| `fa-solid fa-location-dot` | Մրգի մարզը (4 քարտ) |
| `fa-solid fa-cart-plus` | Զամբյուղի կլոր կոճակը (4 քարտ) |
| `fa-solid fa-phone` | Հեռախոս (footer) |
| `fa-solid fa-envelope` | Էլ. փոստ (footer) |
| `fa-brands fa-facebook-f` · `fa-instagram` · `fa-telegram` | Սոցցանցերի կոճակները (footer) |

Գլխավոր `index.html` էջում (կայքի մուտքը) լրացուցիչ՝ `fa-eye`, `fa-file-lines`, `fa-download`, `fa-font`, `fa-link`, `fa-icons`, `fa-arrow-right`, `fa-box-archive`, `fa-brands fa-github`։

Բոլոր իկոնկաները Font Awesome-ի **անվճար** (Free) հավաքածուից են։ Լիցենզիա՝ իկոնկաները CC BY 4.0, ֆայլերը SIL OFL 1.1, կոդը MIT։

## 4. Նկարներ

Բոլոր նկարները **SVG** են և ստեղծված են այս ռեպոզիտորիայի սցենարներով։ Ինտերնետից նկարներ չեն վերցված, ուստի դրանք կարելի է ազատ օգտագործել։

| Աշխատանք | Նկարներ | Սցենար |
|---|---|---|
| № 1 «Ճամփա» | `hero.svg` (Արարատ, հայելային շրջված), `garni.svg`, `sevan.svg`, `dilijan.svg`, `tatev.svg`, `jermuk.svg`, `gyumri.svg`, `gallery-1…5.svg` | [`tools/exam1_images.py`](tools/exam1_images.py) |
| № 2 «Այգի» | `hero.svg` (զամբյուղ մրգերով), `apricot.svg`, `pomegranate.svg`, `grapes.svg`, `peach.svg`, `garden-1…3.svg` | [`tools/exam2_images.py`](tools/exam2_images.py) |

Ընդհանուր գործիքները՝ [`tools/svgkit.py`](tools/svgkit.py)։ Մակետների PNG նկարները (`design/`) ստեղծվում են [`tools/make_design.js`](tools/make_design.js)-ով՝ պատրաստի լուծումից։

---

## Русская версия

### 1. Шрифты

| Версия | Шрифт | Начертания | Источник | Лицензия |
|---|---|---|---|---|
| Армянская (№ 1, № 2) | **Noto Sans Armenian** | 400, 600, 700 | Google Fonts | SIL Open Font License 1.1 |
| Русская (№ 1, № 2) | **Noto Sans** | 400, 600, 700 | Google Fonts | SIL Open Font License 1.1 |

**Почему два шрифта.** В Google Fonts нет шрифта, в котором есть и армянские буквы, и кириллица. В Noto Sans Armenian — армянские и латинские буквы, в Noto Sans — кириллица и латиница, но нет армянских. Оба шрифта из одного семейства Noto, поэтому версии выглядят одинаково.

### 2. Внешние адреса

Из интернета загружаются только шрифты и иконки. JavaScript, аналитики и внешних картинок нет.

| Адрес | Что загружает |
|---|---|
| `https://fonts.googleapis.com/css2?family=Noto+Sans+Armenian:wght@400;600;700&display=swap` | CSS армянского шрифта |
| `https://fonts.googleapis.com/css2?family=Noto+Sans:wght@400;600;700&display=swap` | CSS русского шрифта |
| `https://fonts.gstatic.com/...` | Файлы шрифтов (`.woff2`), подгружаются автоматически из CSS выше |
| `https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.7.2/css/all.min.css` | Font Awesome 6.7.2 Free: CSS и файлы иконок |

Если сеть в классе ограничена, должны быть открыты три домена: **fonts.googleapis.com**, **fonts.gstatic.com**, **cdnjs.cloudflare.com**. Без интернета страницы работают, но шрифт будет системным, а иконки не появятся (в задании разрешено поставить эмодзи).

Сайт в интернете: **https://raw.githack.com/BorL-Yan/Insta/HEAD/index.html** (после включения GitHub Pages — также https://borl-yan.github.io/Insta/). Эти ссылки тоже загружаются с raw.githack.com.

### 3. Иконки (Font Awesome 6 Free)

| Работа | Классы |
|---|---|
| № 1 «Чампа» | `fa-mountain-sun` (логотип), `fa-route`, `fa-user-tie`, `fa-bus`, `fa-wallet` (преимущества), `fa-regular fa-clock` (длительность тура), `fa-location-dot` (область, адрес), `fa-phone`, `fa-envelope`, `fa-brands`: `fa-facebook-f`, `fa-instagram`, `fa-youtube`, `fa-telegram` |
| № 2 «Айги» | `fa-seedling` (логотип), `fa-arrow-right` (кнопка «Заказать»), `fa-location-dot` (область), `fa-cart-plus` (кнопка корзины), `fa-phone`, `fa-envelope`, `fa-brands`: `fa-facebook-f`, `fa-instagram`, `fa-telegram` |

Если не указано иное, класс стиля — `fa-solid`. Все иконки из **бесплатного** набора Font Awesome.

### 4. Картинки

Все картинки — **SVG**, нарисованы скриптами этого репозитория ([`tools/exam1_images.py`](tools/exam1_images.py), [`tools/exam2_images.py`](tools/exam2_images.py)). Картинки из интернета не используются, поэтому их можно свободно использовать.
