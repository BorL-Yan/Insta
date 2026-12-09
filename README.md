# HTML + CSS · Վերջնական աշխատանք · «Այգի»

**«Այգի»**՝ մրգերի խանութի մեկ էջանոց կայք, որը ուսանողները հավաքում են մակետով **2 ժամում**։ Ներառված են առաջադրանքը, տեքստերը, նկարները, մակետները, պատրաստի լուծումը և գնահատման աղյուսակը։

Թեմաները՝ **Flexbox** (`flex-direction`, `justify-content`, `align-items`, `gap`), **Grid** (սյունակներ, տողեր, `span`) և **`:hover`** (`transition`, `transform`)։ `position`-ը և `@media`-ն միայն բոնուսում են։

Կա երկու տարբերակ՝ **հայերեն** և **ռուսերեն** (կայքի անունը՝ «Айги», տառատեսակը՝ Noto Sans, գները՝ «драм»)։ Էջի կառուցվածքը, class-երը, CSS-ը և միավորները նույնն են։

*Итоговая работа по HTML/CSS: одностраничный сайт фруктового магазина «Айги», который студенты верстают по макету за 2 часа. Есть армянская и русская версия.*

![Մակետ](final-exam/design/sections/2-hero.png)

## 🌐 Բացել ինտերնետում · Открыть в интернете

**Գլխավոր էջ · Главная страница → https://raw.githack.com/BorL-Yan/Insta/HEAD/index.html**

Հղումները աշխատում են անմիջապես, առանց կարգավորումների։ Էջերը վերցվում են հենց այս ռեպոզիտորիայից (raw.githack.com ծառայությամբ) և թարմանում են ամեն նոր commit-ից հետո։
*Ссылки работают сразу, без настроек, и обновляются после каждого коммита.*

| | Հայերեն | Русский |
|---|---|---|
| Պատրաստի կայքը · Готовый сайт | [բացել](https://raw.githack.com/BorL-Yan/Insta/HEAD/solution/index.html) | [открыть](https://raw.githack.com/BorL-Yan/Insta/HEAD/solution-ru/index.html) |
| Առաջադրանքը · Задание | [բացել](https://raw.githack.com/BorL-Yan/Insta/HEAD/final-exam/task.html) | [открыть](https://raw.githack.com/BorL-Yan/Insta/HEAD/final-exam-ru/task.html) |

## Ներբեռնել · Скачать

| Արխիվ | Ինչ կա | Ում համար |
|---|---|---|
| [**final-exam-hy.zip**](https://github.com/BorL-Yan/Insta/raw/HEAD/downloads/final-exam-hy.zip) | Ուսանողի փաթեթը՝ հայերեն | Ուսանողներին |
| [**final-exam-ru.zip**](https://github.com/BorL-Yan/Insta/raw/HEAD/downloads/final-exam-ru.zip) | Ուսանողի փաթեթը՝ ռուսերեն | Ուսանողներին |
| [**teacher-full.zip**](https://github.com/BorL-Yan/Insta/raw/HEAD/downloads/teacher-full.zip) | Ամեն ինչ՝ երկու փաթեթը, երկու լուծումը, README-ն և RESOURCES-ը | Միայն դասավանդողին |

## Թղթապանակներ

| Թղթապանակ | Ինչ կա | Ում համար |
|---|---|---|
| [`final-exam/`](final-exam/) · [`final-exam-ru/`](final-exam-ru/) | Առաջադրանքը (`task.html`), տեքստերը (`texts.txt`), 8 նկար, մակետի նկարներ (`design/`) | **Ուսանողներին** |
| [`solution/`](solution/) · [`solution-ru/`](solution-ru/) | Պատրաստի լուծումը՝ `index.html` և `style.css` | Միայն դասավանդողին |
| [`downloads/`](downloads/) | Պատրաստի zip արխիվները | Ներբեռնելու համար |
| [`tools/`](tools/) | Նկարներ, մակետներ և արխիվներ ստեղծող սցենարներ | Միայն եթե փոխում եք առաջադրանքը |
| `index.html` | Գլխավոր էջը՝ բոլոր հղումներով | Կայքի մուտքը |

Տառատեսակների, իկոնկաների և արտաքին հասցեների ցուցակը՝ [RESOURCES.md](RESOURCES.md)։

## Ինչպես անցկացնել

1. **Նախօրոք** բացեք `final-exam/task.html`-ը դասարանի համակարգչում։ Ստուգեք, որ տառատեսակը և իկոնկաները բեռնվում են (պետք է ինտերնետ՝ `fonts.googleapis.com` և `cdnjs.cloudflare.com`)։ Եթե ինտերնետ չկա, առաջադրանքում գրված է, որ իկոնկաների փոխարեն կարելի է դնել էմոջի։
2. Տվեք ուսանողներին միայն `final-exam-hy.zip` կամ `final-exam-ru.zip` արխիվը։ Լուծումը մի՛ տվեք։
3. Ուսանողները բացում են `task.html`-ը բրաուզերում և նույն թղթապանակում ստեղծում են `index.html` և `style.css`։
4. Ժամանակը՝ 2 ժամ։ Ավարտին ուսանողները zip են անում թղթապանակը՝ `Ազգանուն_Անուն.zip`։
5. Ստուգելիս բացեք ուսանողի `index.html`-ը և `solution/index.html`-ը (կամ `solution-ru/index.html`-ը) կողք կողքի, 1280px լայնությամբ պատուհանում, և լրացրեք ստորև աղյուսակը։

**Ուժեղ խմբի համար** կարող եք `task.html`-ից հանել «Հուշում՝ էջի սխեման» բաժինը և `design/scheme.png`-ը, ինչպես նաև յուրաքանչյուր բաժնի պարտադիր հատկությունների ցուցակը (կանաչ `code` պիտակները)։

## Որտեղ է յուրաքանչյուր թեման

| Թեմա | Էջի որ մասում |
|---|---|
| `display: flex` + `justify-content: space-between` + `align-items: center` | Header, hero, մրգի քարտի ներքևի մասը, footer |
| `flex-direction: column` + `align-items: flex-start` + `gap` | Hero-ի տեքստի բլոկը |
| `justify-content: center` + `align-items: center` (կենտրոնացում) | Զամբյուղի և սոցցանցերի կլոր կոճակները |
| `gap` | Մենյու, hero, քարտեր, սոցցանցեր |
| `grid-template-columns: repeat(4, 1fr)` | Մրգերի 4 քարտը |
| `grid-template-columns: 2fr 1fr` + `grid-template-rows` + `grid-row: span 2` | «Մեր այգիները» |
| `:hover` + `transition` (+ `transform: scale`) | 6 տեղ՝ տես [`design/hover.png`](final-exam/design/hover.png) |
| `position: sticky / relative / absolute`, `@media` | Բոնուս |

## Գնահատման աղյուսակ (100 + 10 միավոր)

### 1. HTML-ի կառուցվածք և կանոններ — 10

| Չափանիշ | Միավոր |
|---|---:|
| `<!DOCTYPE>`, `lang`, `meta charset`, `meta viewport`, `title` | 2 |
| Միացված են `style.css`-ը, Font Awesome-ը, տառատեսակը | 2 |
| `header`, `section`, `footer`, մեկ `h1`, բաժիններում `h2` | 3 |
| Ձևավորումը՝ class-երով, չկա `style=""` | 2 |
| Բոլոր նկարներն ունեն `alt` | 1 |

### 2. Header — 12

| Չափանիշ | Միավոր |
|---|---:|
| Լոգո և մենյու մեկ շարքում՝ `flex`, `space-between`, `align-items: center` | 4 |
| Մենյուն՝ `flex` + `gap`, առանց կետերի և ընդգծման | 3 |
| Լոգոն՝ իկոնկա + տեքստ, ճիշտ գույներ | 2 |
| Բարձրություն 80px, սպիտակ ֆոն, ստվեր | 3 |

### 3. Hero — 18

| Չափանիշ | Միավոր |
|---|---:|
| Բաց կանաչ ֆոն, padding 60px | 2 |
| Տեքստը և նկարը մեկ շարքում՝ `flex`, `space-between`, `gap` | 4 |
| Ուղղահայաց կենտրոնացում՝ `align-items: center` | 2 |
| Տեքստի բլոկը՝ `flex-direction: column`, `align-items: flex-start`, `gap`, `max-width` | 4 |
| Պիտակ՝ բաց կանաչ ֆոն, կլոր | 2 |
| h1՝ 56px, երկու տող, կանաչ `span` | 2 |
| Կոճակ՝ կանաչ, կլոր, սլաքով | 2 |

### 4. Մրգեր — 22

| Չափանիշ | Միավոր |
|---|---:|
| Վերնագիր և ենթավերնագիր կենտրոնում | 2 |
| `grid`, `repeat(4, 1fr)`, `gap: 24px` | 6 |
| Քարտ՝ ֆոն, եզրագիծ, `border-radius`, `padding` | 3 |
| Նկարը 200px բարձրությամբ, `object-fit: cover`, կլորացում | 3 |
| Անուն և մարզ՝ իկոնկայով | 2 |
| Ներքևի մասը՝ `flex`, `space-between`, `align-items: center`, գնի ոճը | 4 |
| Կլոր կոճակ 44px, իկոնկան՝ մեջտեղում (`flex` + `50%`) | 2 |

### 5. Մեր այգիները — 16

| Չափանիշ | Միավոր |
|---|---:|
| `grid`, `grid-template-columns: 2fr 1fr` | 5 |
| `grid-template-rows: 200px 200px`, `gap` | 3 |
| Մեծ նկարը՝ `grid-row: span 2` | 5 |
| Նկարները լրացնում են բջիջը (`width/height: 100%`, `object-fit`), կլորացում | 3 |

### 6. Footer — 12

| Չափանիշ | Միավոր |
|---|---:|
| Մուգ ֆոն, padding 40px | 2 |
| Երեք մաս մեկ շարքում՝ `flex`, `space-between`, `align-items: center` | 5 |
| Լոգո + copyright, կոնտակտներ՝ իկոնկաներով | 2 |
| Սոցցանցերի կլոր կոճակներ՝ `flex` + `gap`, կենտրոնացում, `50%` | 3 |

### 7. Hover և transition — 10

| Չափանիշ | Միավոր |
|---|---:|
| 6 hover էֆեկտ՝ մենյուի հղում, կոճակ, մրգի քարտ, զամբյուղի կոճակ, այգու նկար, սոցցանց (1-ական միավոր) | 6 |
| `transform: scale` ճիշտ է օգտագործված (զամբյուղի կոճակ, այգու նկար) | 2 |
| `transition`-ը հիմնական սելեկտորում, բոլոր փոփոխությունները սահուն են | 2 |

### Բոնուս — +10

| Չափանիշ | Միավոր |
|---|---:|
| Header՝ `position: sticky; top: 0` | +3 |
| «Թոփ» պիտակը քարտի անկյունում՝ `relative` + `absolute` | +3 |
| Հեռախոսի տարբերակ՝ `@media` | +4 |

**Գնահատական.** 90–100՝ գերազանց, 75–89՝ լավ, 60–74՝ բավարար, 60-ից պակաս՝ անբավարար։ 10-բալանոց համակարգի համար բաժանեք 10-ի։

## Ինչին ուշադրություն դարձնել ստուգելիս

- Hero-ում պիտակը, h1-ը, տեքստը և կոճակը `div`-ի մեջ չեն → flex-ը դրանք դնում է մեկ շարքում՝ նկարի կողքին։
- Տեքստի բլոկում չկա `align-items: flex-start` → պիտակը և կոճակը ձգվում են ամբողջ լայնությամբ։
- «Մեր այգիները»-ում չկա `grid-template-rows` կամ նկարին չի տրված `height: 100%` → նկարները տարբեր բարձրության են։
- Կլոր կոճակում իկոնկան մեջտեղում չէ → կոճակի վրա չկա `display: flex` + `justify-content` + `align-items`։
- `transition`-ը գրված է միայն `:hover`-ում → մկնիկը հեռացնելիս փոփոխությունը կտրուկ է։
- Նկարի ուղին սխալ է (`Images/`, `image/`, բացարձակ ուղի `C:\...`) → ուրիշ համակարգչում նկարները չեն երևա։
- Պիքսել առ պիքսել ճշտություն պետք չէ. գնահատեք դասավորությունը և ճիշտ հատկությունները։

## Ինչպես փոխել առաջադրանքը

Փոխեք `solution/`-ը (կամ `solution-ru/`-ը), այնուհետև ռեպոզիտորիայի արմատից.

```bash
python3 tools/generate_images.py   # նկարները → բոլոր images/ թղթապանակները
node tools/make_design.js hy       # մակետները → final-exam/design (պետք է Node.js + Playwright)
node tools/make_design.js ru       # մակետները → final-exam-ru/design
python3 tools/make_zips.py         # արխիվները → downloads/
```

Եթե փոխել եք տեքստերը, թարմացրեք նաև `texts.txt`-ը, իսկ եթե փոխել եք չափերը կամ գույները՝ `task.html`-ի «Ոճի ուղեցույց» բաժինը։

Բոլոր նկարները ստեղծված են `tools/generate_images.py` սցենարով (SVG), ուստի կարելի է ազատ օգտագործել։

## Կարճ հասցե՝ GitHub Pages · Короткий адрес: GitHub Pages

Ոչ պարտադիր. եթե ուզում եք **https://borl-yan.github.io/Insta/** հասցեն, միացրեք GitHub Pages-ը (մեկ անգամ, ռեպոզիտորիայի տերը).
*Необязательно: чтобы сайт открывался по этому адресу, включите GitHub Pages (один раз, владелец репозитория):*

**Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: `claude/html-css-final-exam-bee8wd`, folder `/ (root)` → Save.**
