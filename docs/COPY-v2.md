# Domain Radar copy, v2 (site EN and RU, Google Play EN and RU)

Status: live copy; revised 13 Dec 2026 for brand v3 (free with no limits and no purchases, light and night themes). Sources of fact: `tools/build.py` (current site copy), `privacy-policy.html`, `store/listing-en-US.md` and `store/listing-ru-RU.md` in the app repository, and `BRIEF-v2.md` in the studio site.
The EN and RU texts are written separately. They carry the same facts, not the same sentences.
The privacy policy page is legal text and is not reworded here.
The light theme condition of section 7 is closed: the app ships light and night themes (brand v3), so the site says "light and dark" (`APP_HAS_LIGHT = True` in `tools/build.py`).

---

## 0. Page structure

One page per language, same section order, so the build template stays shared.

1. Hero
2. The problem (new, short)
3. Features (six)
4. How it works (three steps, plus a technical note on lookups)
5. Screens
6. Privacy
7. FAQ
8. Final CTA
9. Footer

Navigation: Features · How it works · Privacy · FAQ · language switch. Header button: Google Play.

---

## 1. Site copy, English

### Hero

**Badge:** Android · Free · No account

**H1:** Every domain has an expiry date. Know all of yours.

**Lead:** Domain Radar reads the registry record of each domain you own, counts the days, and sends reminders before the date. No account, no ads, no analytics. Your list is stored only on your device; each domain is looked up in its public registry, which sees the name and your IP address.

**CTAs:** `Install from Google Play` · `See how it works`

**Chips:** No accounts · No ads · No analytics

**Hero image alt:** Domain Radar list screen: tracked domains with days left until expiry, most urgent first

### The problem

**Eyebrow:** Why it exists

**H2:** Domains do not fail loudly. They lapse.

**Body:** The renewal notice goes to an address nobody reads any more. The card on file has expired. The person who registered the domain has left. Nothing breaks until the day the site and the mail stop resolving. Domain Radar puts every expiry date in one list and tells you in time.

### Features

**Eyebrow:** Features

**H2:** One list, one countdown, seven reminders.

**Lead:** Everything a renewal needs, and nothing else.

1. **All your domains, most urgent first.** Registrar, name servers and paid-till date for each domain in one list. The countdown is colour-coded: green, amber, red, expired.
2. **Seven reminders per domain.** Notifications 60, 30, 14, 7, 3 and 1 day before expiry, and on the day itself. They are created on your device.
3. **Lookup for any domain.** Registrar, creation, update and expiry dates, status flags and name servers, read from the public registry. Unregistered names get an "appears available" hint.
4. **RDAP first, WHOIS when needed.** Lookups use RDAP over HTTPS. Zones without RDAP, such as .ru, .by, .kz, .ua or .de, are looked up over WHOIS. Internationalised names (IDN) are supported.
5. **Your own notes and dates.** Set a renewal date by hand, note which account pays and where the domain is hosted, copy name servers in one tap.
6. **Phones, tablets and foldables, light and dark.** An adaptive two-pane layout on large screens. English and Russian.

### How it works

**Eyebrow:** How it works

**H2:** Add a domain once. The app keeps checking.

1. **Add a domain.** Type the name. The app asks the registry responsible for its zone and shows the expiry date, registrar and name servers.
2. **It checks every day.** A daily background check refreshes the record from the registry, so a renewal shows up without you doing anything.
3. **It reminds you in time.** The first reminder comes 60 days out, the last on the day. Renewal becomes a task on a list, not an emergency.

**Technical note (small, monospace or aside):**
Lookup path: IANA bootstrap file → registry RDAP server over HTTPS → registrar RDAP server when the registry refers to it. For zones without RDAP: the WHOIS server is found through IANA and queried over TCP port 43. Every request goes directly from your device.

### Screens

**Eyebrow:** Screens

**H2:** Readable at a glance.

**Captions:** List · Domain detail · Lookup

**Alt texts:**
- Domain Radar list: four domains with days left, registrar and expiry date
- Domain detail screen: days left, expiry date, registrar and name servers
- Lookup screen: registrar, dates and name servers of a domain, read over RDAP

### Privacy

**Eyebrow:** Privacy

**H2:** The developer never sees your domains.

**Lead:** A list of the domains you own says a lot about your business. Domain Radar has no server of its own, so the developer receives no list. Registries still see the names you look up.

1. **The developer collects nothing.** No accounts, no ads, no analytics, no crash reporting. The developer receives nothing from your device.
2. **One kind of traffic.** The domain name you track or look up is sent to the public registry responsible for its zone, and to the registrar's server when the registry refers the query there. RDAP runs over HTTPS. WHOIS runs on port 43 and is not encrypted by the protocol.
3. **Stored on the device only.** Your domains, notes and lookup history live in the app's private storage. They are excluded from cloud backup and from device-to-device transfer.

**Link:** `Read the full privacy policy`

### FAQ

**Eyebrow:** Honest limits

**H2:** Plain answers.

**Is Domain Radar free?**
Yes. This version is free: no ads, no account, no limit on domains and nothing to buy.

**What exactly leaves my phone?**
The domain name you track or look up, plus standard connection data such as your IP address. It goes directly to the public registry for that zone, or to the registrar when the registry refers the query there. Those servers see your IP address, as with any connection. The developer sees none of it.

**How accurate are the dates?**
They come from public registry records, which can be incomplete, redacted or delayed. Confirm important dates with your registrar, and do not rely on the app alone to renew a domain.

**Why do some domains show less data?**
Some registries redact fields, and some do not offer RDAP. Domain Radar tries RDAP first and falls back to WHOIS, which returns less structured data.

**Do reminders always arrive on time?**
Reminders are created on your device by a once-a-day background check. Phones with aggressive battery savers can delay background work. Exclude the app from battery optimisation to keep reminders punctual.

**Is my list synced or backed up?**
No. The list and the lookup history stay in the app's private storage and are excluded from cloud backup. Removing a domain, clearing the history or uninstalling the app deletes them. A new phone starts with an empty list.

**Can I check a domain I do not own?**
Yes. Lookup works for any domain. The lookup history is stored on your device, and you can remove entries or clear it.

**Does it work with non-Latin domain names?**
Yes. Internationalised domain names are supported.

**Who makes it?**
Roman Blinkov, a software engineer in Georgia. Domain Radar is an independent tool and is not affiliated with any registry or registrar.

### Final CTA

**H2:** Find out what expires next.

**Body:** Free on Google Play. No account needed.

**CTA:** `Install from Google Play`

### Footer and microcopy

- **Footer line:** Domain Radar is made by Roman Blinkov, individual entrepreneur, Georgia. (link to blinkov.com)
- **Trademark line:** Android, Google Play and the Google Play logo are trademarks of Google LLC.
- **Copyright:** © 2026 Roman Blinkov.
- **Links:** Privacy policy · Contact (contact@blinkov.com) · Русский
- **Skip link:** Skip to content
- **Disclaimer (small, above the footer):** Registry data may be incomplete, redacted or delayed, and reminders are best effort, not a guarantee. Always confirm renewal dates with your registrar.
- **404 H1:** Nothing at this address. **Body:** The page moved or never existed. **Button:** Go to Domain Radar

### Indexer fields, EN

- Title: Domain Radar: domain expiry tracker with RDAP and WHOIS
- Description: Free Android app that tracks domain expiry dates and reminds you from 60 days out. RDAP lookups with WHOIS fallback. No accounts, no ads, no analytics.
- llms.txt: Domain Radar is a free Android app that tracks domain expiry dates, creates on-device reminders from 60 days before expiry to the day itself, and looks up registry records over RDAP with WHOIS fallback, with no accounts, ads or analytics.

**Privacy policy page (fields only, body unchanged):**
- Title: Domain Radar privacy policy: what leaves your device
- Description: Domain Radar has no accounts, ads, analytics or servers of its own. Only the domain name you look up is sent, directly to the public registry for its zone.
- llms.txt: Domain Radar collects nothing; the only data leaving the device is the domain name being looked up, sent directly to the public registry or registrar over RDAP or WHOIS.

---

## 2. Site copy, Russian

### Hero

**Badge:** Android · Бесплатно · Без регистрации

**H1:** У каждого домена есть срок. Держите все свои на виду.

**Lead:** Domain Radar читает запись реестра по каждому вашему домену, считает дни и присылает напоминания до даты. Без учётных записей, рекламы и аналитики. Список хранится только на вашем устройстве; каждый домен проверяется в своём публичном реестре, и реестр видит имя и ваш IP-адрес.

**CTAs:** `Установить из Google Play` · `Как это работает`

**Chips:** Без регистрации · Без рекламы · Без аналитики

**Hero image alt:** Список Domain Radar: домены и число дней до даты «Истекает», самые срочные сверху

### The problem

**Eyebrow:** Зачем это нужно

**H2:** Домен не ломается. Он тихо заканчивается.

**Body:** Письмо о продлении приходит на почту, которую давно никто не читает. Срок привязанной карты истёк. Человек, который регистрировал домен, уже не работает в компании. Ничего не происходит до того дня, когда сайт и почта перестают открываться. Domain Radar собирает все сроки в один список и предупреждает вовремя.

### Features

**Eyebrow:** Возможности

**H2:** Один список, один отсчёт, семь напоминаний.

**Lead:** Всё, что нужно для продления, и ничего сверх этого.

1. **Все домены, самые срочные сверху.** Регистратор, серверы имён и срок «Оплачен до» по каждому домену в одном списке. Отсчёт выделен цветом: зелёный, жёлтый, красный, истёк.
2. **Семь напоминаний на домен.** Уведомления за 60, 30, 14, 7, 3 дня и за 1 день до окончания, а также в сам день. Они создаются на вашем устройстве.
3. **Проверка любого домена.** Регистратор, даты создания, обновления и окончания, статусы и серверы имён из публичного реестра. Для незарегистрированных имён есть подсказка «Похоже, свободен».
4. **Сначала RDAP, при необходимости WHOIS.** Запросы идут по RDAP через HTTPS. Зоны без RDAP, например .ru, .by, .kz, .ua или .de, проверяются по WHOIS. Кириллические домены (IDN) поддерживаются.
5. **Свои заметки и даты.** Можно задать дату продления вручную, записать, кто платит и где размещён сайт, и скопировать серверы имён одним касанием.
6. **Телефоны, планшеты и складные устройства, светлая и тёмная тема.** На больших экранах раскладка в две панели. Русский и английский языки.

### How it works

**Eyebrow:** Как это работает

**H2:** Добавьте домен один раз. Дальше приложение проверяет само.

1. **Добавьте домен.** Введите имя. Приложение спросит реестр, отвечающий за эту зону, и покажет дату окончания, регистратора и серверы имён.
2. **Проверка идёт каждый день.** Ежедневная фоновая проверка обновляет запись из реестра. Продление отразится в списке без вашего участия.
3. **Напоминание придёт заранее.** Первое за 60 дней, последнее в день окончания. Продление остаётся обычным делом из списка, а не авралом.

**Technical note:**
Путь запроса: файл IANA bootstrap → RDAP-сервер реестра по HTTPS → RDAP-сервер регистратора, если реестр на него ссылается. Для зон без RDAP: WHOIS-сервер определяется через IANA, запрос идёт по TCP, порт 43. Каждый запрос уходит напрямую с вашего устройства.

### Screens

**Eyebrow:** Экраны

**H2:** Всё видно с первого взгляда.

**Captions:** Список · Карточка домена · Проверка

**Alt texts:**
- Список Domain Radar: четыре домена, дни до окончания, регистратор и дата
- Карточка домена: дни до окончания, дата, регистратор и серверы имён
- Экран проверки: регистратор, даты и серверы имён домена, полученные по RDAP

### Privacy

**Eyebrow:** Приватность

**H2:** Разработчик не видит ваши домены.

**Lead:** Список доменов многое говорит о вашем деле. У Domain Radar нет собственного сервера, поэтому разработчик не получает список. Реестры по-прежнему видят имена, которые вы проверяете.

1. **Разработчик ничего не собирает.** Нет учётных записей, рекламы, аналитики и отчётов о сбоях. Разработчик ничего не получает с вашего устройства.
2. **Один вид сетевого трафика.** Имя домена, который вы отслеживаете или проверяете, уходит публичному реестру, отвечающему за его зону, и серверу регистратора, если реестр на него ссылается. RDAP работает по HTTPS. WHOIS работает через порт 43, и сам протокол не шифруется.
3. **Только на устройстве.** Домены, заметки и история запросов лежат в закрытом хранилище приложения. Они исключены из облачных копий и из переноса данных между устройствами.

**Link:** `Полная политика конфиденциальности`

### FAQ

**Eyebrow:** Честно об ограничениях

**H2:** Прямые ответы.

**Domain Radar бесплатный?**
Да. Эта версия бесплатна: без рекламы, регистрации, ограничения числа доменов и покупок.

**Что именно уходит с телефона?**
Имя домена, который вы отслеживаете или проверяете, и обычные данные соединения, например ваш IP-адрес. Оно уходит напрямую публичному реестру этой зоны или регистратору, если реестр на него ссылается. Эти серверы видят ваш IP-адрес, как при любом соединении. Разработчик не видит ничего.

**Насколько точны даты?**
Даты берутся из публичных записей реестров. Такие записи бывают неполными, скрытыми или запаздывают. Важные сроки сверяйте у регистратора и не полагайтесь при продлении только на приложение.

**Почему по некоторым доменам данных меньше?**
Одни реестры скрывают часть полей, другие не поддерживают RDAP. Domain Radar сначала пробует RDAP, а затем переходит на WHOIS, где данные менее структурированы.

**Напоминания всегда приходят вовремя?**
Напоминания создаёт на устройстве ежедневная фоновая проверка. Телефоны с жёсткой экономией батареи могут откладывать фоновую работу. Чтобы напоминания приходили в срок, отключите для приложения ограничения батареи.

**Список синхронизируется или сохраняется в облаке?**
Нет. Список и история запросов хранятся в закрытом хранилище приложения и исключены из облачных копий. Если удалить домен, очистить историю или удалить приложение, данные стираются. На новом телефоне список будет пустым.

**Можно ли проверить чужой домен?**
Да. Проверка работает для любого домена. История запросов хранится на устройстве, записи можно удалять по одной или все сразу.

**Работают ли кириллические домены?**
Да. Домены на национальных алфавитах (IDN), в том числе в зоне .рф, поддерживаются.

**Кто автор?**
Роман Блинков, инженер-программист из Грузии. Domain Radar независим и не связан ни с одним реестром или регистратором.

### Final CTA

**H2:** Узнайте, какой домен заканчивается первым.

**Body:** Бесплатно в Google Play. Регистрация не нужна.

**CTA:** `Установить из Google Play`

### Footer and microcopy

- **Footer line:** Domain Radar сделал Роман Блинков, индивидуальный предприниматель, Грузия. (ссылка на blinkov.com)
- **Trademark line:** Android, Google Play и логотип Google Play являются товарными знаками Google LLC.
- **Copyright:** © 2026 Роман Блинков.
- **Links:** Политика конфиденциальности · Контакты (contact@blinkov.com) · English
- **Skip link:** К содержанию
- **Disclaimer:** Данные реестров могут быть неполными, скрытыми или запаздывать, а напоминания приходят по возможности и не гарантированы. Сроки продления всегда сверяйте у регистратора.
- **404 H1:** По этому адресу ничего нет. **Body:** Страница переехала или её никогда не было. **Button:** На страницу Domain Radar

### Indexer fields, RU

- Title: Domain Radar: сроки доменов, напоминания, RDAP и WHOIS
- Description: Бесплатное приложение для Android: следит за сроками доменов и напоминает о продлении за 60 дней. Проверка по RDAP и WHOIS. Без регистрации и рекламы.
- llms.txt: Domain Radar — бесплатное приложение для Android, которое следит за сроками регистрации доменов, создаёт напоминания на устройстве и проверяет записи реестров по RDAP и WHOIS без учётных записей, рекламы и аналитики.

---

## 3. Image moments (both languages share the visuals)

1. **Hero.** A dark circular field with one slow sweep and a small number of points at different distances from the centre, the nearest one bright. Meaning: every domain is a point on a clock, and the closest deadline is the one that glows. The real app screenshot sits in front of it.
2. **The problem.** A row of identical lit points with one of them going out, unnoticed, at the edge of the frame. Meaning: a domain lapses silently.
3. **How it works.** A single thin line leaving a small device, passing through one gate and ending at a distant archive, with nothing branching off. Meaning: one direct query from the phone to the registry, and no third party in the path.
4. **Privacy.** A sealed, softly lit container with the list visible inside and no openings. Meaning: the data stays in the device.

Screens section uses real screenshots only, no generated imagery.

---

## 4. Google Play listing, English (en-US)

**App name (≤30):** Domain Radar

**Short description (≤80):**
Domain expiry tracker with reminders. RDAP and WHOIS lookup. No account.

**Full description (≤4000):**

Domain Radar tracks when your domains expire and reminds you before they do. It is free, with no accounts, no ads and no analytics. Your data stays on your device.

A domain rarely fails loudly. The renewal notice goes to an old mailbox, the card on file expires, and the site stops resolving. Domain Radar keeps every expiry date in one list and tells you in time.

TRACK YOUR DOMAINS
• Add the domains you own and see registrar, name servers (NS) and paid-till date in one list
• Most urgent first, with a colour-coded countdown: green, amber, red, expired
• A daily background check refreshes each record from the public registry
• Set a renewal date by hand and add notes: which account pays, where it is hosted
• Copy name servers in one tap

SEVEN REMINDERS PER DOMAIN
• 60, 30, 14, 7, 3 and 1 day before expiry, and on the day itself
• Reminders are created on your device. No server is involved

LOOK UP ANY DOMAIN
• Registrar, creation, update and expiry dates, status flags and name servers
• RDAP over HTTPS. Zones without RDAP, such as .ru, .by, .kz, .ua or .de, are looked up over WHOIS
• Internationalised domain names (IDN) are supported
• "Appears available" hint for unregistered names
• Lookup history is stored on your device. Remove entries or clear it at any time

PRIVATE BY DESIGN
• No accounts, no ads, no analytics, no crash reporting, no servers of our own
• The only thing that leaves your device is the domain name you ask about. It goes directly to the public registry that serves it, or to the registrar when the registry refers the query there
• Your list, notes and history are kept in the app's private storage and are excluded from cloud backup

EVERY SCREEN
• Phones, tablets and foldables, with an adaptive two-pane layout on large screens
• Light and dark themes
• English and Russian, with per-app language support

GOOD TO KNOW
• Reminders depend on background work. If your phone restricts it to save battery, exclude Domain Radar from battery optimisation
• Registry data may be incomplete, redacted or delayed. Always confirm renewal dates with your registrar

Domain Radar is an independent tool and is not affiliated with any registry or registrar.

---

## 5. Google Play listing, Russian (ru-RU)

**Название (≤30):** Domain Radar

**Краткое описание (≤80):**
Сроки доменов и напоминания. Проверка по RDAP и WHOIS. Без регистрации.

**Полное описание (≤4000):**

Domain Radar следит за сроками ваших доменов и напоминает о продлении заранее. Приложение бесплатное: без учётных записей, рекламы и аналитики. Данные остаются на вашем устройстве.

Домен редко ломается заметно. Письмо о продлении уходит на старую почту, срок карты истекает, и сайт перестаёт открываться. Domain Radar держит все сроки в одном списке и предупреждает вовремя.

СЛЕДИТЕ ЗА СВОИМИ ДОМЕНАМИ
• Добавьте домены и смотрите регистратора, серверы имён (NS) и срок «Оплачен до» в одном списке
• Самые срочные сверху, отсчёт выделен цветом: зелёный, жёлтый, красный, истёк
• Ежедневная фоновая проверка обновляет запись из публичного реестра
• Можно задать дату продления вручную и добавить заметки: кто платит, где размещён сайт
• Серверы имён копируются одним касанием

СЕМЬ НАПОМИНАНИЙ НА ДОМЕН
• За 60, 30, 14, 7, 3 дня и за 1 день до окончания, а также в сам день
• Напоминания создаются на устройстве, сервер для этого не нужен

ПРОВЕРЬТЕ ЛЮБОЙ ДОМЕН
• Регистратор, даты создания, обновления и окончания, статусы и серверы имён
• RDAP по HTTPS. Зоны без RDAP, например .ru, .by, .kz, .ua или .de, проверяются по WHOIS
• Кириллические домены (IDN) поддерживаются
• Подсказка «Похоже, свободен» для незарегистрированных имён
• История запросов хранится на устройстве. Записи можно удалить по одной или все сразу

ПРИВАТНОСТЬ
• Нет учётных записей, рекламы, аналитики, отчётов о сбоях и собственных серверов
• С устройства уходит только имя домена, о котором вы спрашиваете. Оно отправляется напрямую публичному реестру этой зоны или регистратору, если реестр на него ссылается
• Список, заметки и история лежат в закрытом хранилище приложения и не попадают в облачные копии

ДЛЯ ЛЮБОГО ЭКРАНА
• Телефоны, планшеты и складные устройства, на больших экранах раскладка в две панели
• Светлая и тёмная тема
• Русский и английский, язык можно выбрать отдельно для приложения

ПОЛЕЗНО ЗНАТЬ
• Напоминания зависят от фоновой работы. Если телефон ограничивает её ради экономии батареи, отключите эти ограничения для Domain Radar
• Данные реестров могут быть неполными, скрытыми или запаздывать. Сроки продления всегда сверяйте у регистратора

Domain Radar — независимый инструмент. Он не связан ни с одним реестром или регистратором.

---

## 6. Self-check

- **Banned words.** Checked by script against every word in rule 1 of `BRIEF-v2.md` and against their stems, and against the Russian equivalents. No hits.
- **Hype words.** None of the five words named in the task appear.
- **Names rule.** Only "Georgia" as location. No employer, client or project names. `blinkov.com` and the app's own name are public.
- **Lengths.** Checked by script: titles 50–60 characters, descriptions 140–160, Play short descriptions at most 80, Play full descriptions at most 4000.
- **Consistency with the privacy policy.** The privacy section, the FAQ and the store text all mention the registrar referral and the unencrypted WHOIS port, as the policy does.

---

## 7. Lines to confirm with Roman

One item stays open. Everything else was closed by Roman and the lead.

1. **Closed 13 Dec 2026: the app ships light and night themes (brand v3).** Earlier note: requires app v2 theme; until then say dark. The released build is dark-only. A light theme comes with the app redesign, so the site and Play copy say "light and dark". Do not publish those lines before the v2 theme ships. Until then use "Dark interface" on the site (features item 6, EN and RU) and in both Play listings.

Closed: devices are "phones, tablets and foldables" (Chromebooks are not promised). Russian date terms follow the app's own strings: «Оплачен до» (paid-till), «Истекает» (expires), «Дата окончания по реестру» (registry expiry). The contact address is `contact@blinkov.com`. The Russian policy sentence about purchases is already removed from the live policy.
