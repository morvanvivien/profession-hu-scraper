# How to Scrape Profession.hu: Hungarian Job Postings with Salary in HUF (Gross or Net), Home Office, Contract and Apply Link (Profession.hu API)

> **Run it now, no code: [profession-hu-scraper on the Apify Store](https://apify.com/bibian/profession-hu-scraper)** &nbsp;|&nbsp; $0.002 per job posting ($2.00 per 1,000) &nbsp;|&nbsp; no login, no proxy to set up

Profession.hu Scraper: Hungary Jobs & Salaries. Profession.hu scraper: Hungarian job postings with salary (gross or net, HUF), contract, home office, county, company, date, as clean JSON, CSV or Excel. [Profession.hu](https://www.profession.hu/allasok) is one of the largest job boards in Hungary (16,393 live postings on 29 Nov 2026). No login, no proxy to configure: the pre-filled run returns 50 postings in about 5 seconds, and 5 postings with their full text take about 8 seconds.

Searches this page answers: Profession.hu scraper, profession.hu API, Hungarian job postings dataset, jobs in Budapest, Hungarian salaries in HUF gross or net, home office jobs Hungary, IT jobs Hungary, how to scrape Profession.hu, monitor new Hungarian jobs daily.

## What you get from the Profession.hu scraper

- **What you get.** Job postings from Hungary: title, employer and its page, city and county, publication date, contract, working time, home office tag, experience, languages, driving licence, benefits, the main tasks, and the salary when the employer states it (gross or net, forints or euros, per hour, month or year). With full descriptions: the whole text, exact salary, exact publication time, expiry date, postal code and education.
- **Speed.** The result list already carries everything above: 20 postings per request. In the tests below, 50 postings took 5 seconds, 10 postings 3 to 4 seconds. With full descriptions the Actor opens each posting, about one per second: 5 postings took 8 seconds.
- **Try it.** Click **Try for free**: the form is pre-filled with the IT, programming and development category and 50 postings.
- **Filters.** Keyword, county or country abroad, one of 23 categories, home office or telework, full or part time, published today / yesterday / 3 days / week. Or paste any search URL copied from the site, with all the filters of its side panel.
- **Keep it fresh.** Schedule it daily, newest first, with **Only new results**: each run returns only the postings earlier runs did not deliver.

Export the dataset as JSON, CSV or Excel, or read it through the Apify API. A real sample (five postings from a live run on 1 December 2026, long texts shortened to 300 characters, no personal data) is in [`sample-output.json`](sample-output.json).

## Output fields

One record per posting. The unified job fields (the same names as our other job scrapers, following schema.org `JobPosting`) come first; the profession.hu fields come after them.

| Field | Content |
|---|---|
| `id`, `sourceId`, `source` | `profession.hu:<posting number>`, the posting number, `profession.hu`. |
| `url`, `title` | The posting page (without the search parameters the site appends) and its title as published. |
| `companyName`, `confidentialCompany`, `companyUrl` | The employer, `true` when its name is not given, its page on profession.hu. |
| `locationLabel`, `city`, `region`, `postalCode`, `country` | The place as the site shows it (without the home office tag), the city, the county as the site names it (`Bács-Kiskun megye`; Budapest is its own region), the postal code (with descriptions, when the posting has a single place), `HU`, or the country of a posting abroad (`DE`, `AT`...). |
| `remote` | `remote` or `hybrid` when the site tags the posting "Távmunka / Remote" or "Hibrid", or when the title or the text says so in so many words; `onsite` when the text says so; otherwise `unknown`. |
| `employmentType` | `full_time`, `part_time`, `freelance`, `internship`, `temporary` or `unknown`. |
| `salaryMin`, `salaryMax`, `salaryCurrency`, `salaryPeriod` | The published pay as numbers: `HUF` or `EUR`, `hour`, `day`, `month` or `year`. One amount fills both bounds. `null` when the employer states no pay. |
| `datePosted`, `validThrough` | Publication date (a day, or a timestamp with Budapest's offset for postings of the last two days; with descriptions always the exact timestamp), expiry (with descriptions). |
| `experienceLevel`, `industry`, `skills` | The experience the site asks for (`3-5 év tapasztalat`), the category the posting is filed under, the languages and driving licences it asks for. |
| `scrapedAt` | When the row was read. |
| `description` | Plain text, personal contact data removed (with descriptions). |
| `salaryType`, `salaryText`, `salaryRounded` | `gross` or `net`; the pay line as the site shows it (`Nettó 500e - 1,5M Ft havi bér`); `true` when the amounts come from that abbreviated line (rounded by the site), `false` for the exact numbers of a posting page and for lines the site writes in full (`2 500 Ft/óra`). |
| `workingTime`, `contractTypes`, `workSchedule`, `suitableFor` | The site's own words: `Teljes munkaidő` or `Részmunkaidő`; `Alkalmazotti jogviszony`, `Vállalkozói`, `Diákmunka`, `Szakmai gyakorlat`...; `Kötött munkarend`, `Műszakos munkarend`, `2 műszak`...; `Kisgyermekeseknek`, `Nyugdíj mellett végezhető`... |
| `experienceYearsMin`, `experienceYearsMax`, `languages`, `drivingLicences` | The years read from the experience tag (`>10 év` gives 10 and `null`), the languages (`Angol középfok`) and the driving licence categories (`B`). |
| `occupation`, `district`, `locations` | The job function the posting is filed under, the Budapest district (`XI`), every place listed (a posting can name several towns). |
| `benefits`, `mainTasks` | The benefits the employer lists (`Cafeteria`, `Mobiltelefon`...) and the main tasks shown on the list. |
| `requirements`, `education`, `workHours` | With descriptions: the requirement bullets, the education level the site files the posting under, the working hours (`napi 8 óra`). |
| `companyId`, `companyRating`, `applyUrl`, `applicationType`, `isPromoted`, `searchUrl` | The employer's id and its rating on the site (1 to 5), the site's apply page, where the employer wants applications (`website`, `karrierlink` = its career page, `ats`), whether the posting is promoted, and the search URL the posting came from. |

Real rows from runs on 1 Dec 2026:

| Title | Company | Place | Contract | Home office | Pay | Experience | Posted |
|---|---|---|---|---|---|---|---|
| Webfejlesztési részlegvezető | UNIX AUTÓ KFT. | Budapest | full_time | unknown | 1,800,000 - 2,000,000 HUF net / month | 3-5 év tapasztalat | 2026-11-27 |
| Test Automation Engineer – Playwright & JMeter | MindFly Kft. | Budapest | full_time | hybrid | 1,200,000 - 1,500,000 HUF gross / month | 5-10 év tapasztalat | 2026-11-27 |
| Customer Service Mitarbeiter:in (Back Office-100% Remote) | DeutschAkademie GmbH | no place given | full_time | remote | 22,000 - 26,000 EUR gross / year | 1-3 év tapasztalat | 2026-11-06 |
| IT Service Desk Intern - diákmunka | Mind-Diák Szövetkezet | Pest megye | part_time | remote | 2,500 - 3,000 HUF gross / hour | Nem kell tapasztalat | 2026-11-30 |

One record, abridged (a run with full descriptions):

```json
{
  "id": "profession.hu:3060281",
  "url": "https://www.profession.hu/allas/test-automation-engineer-playwright-jmeter-mindfly-kft-budapest-3060281",
  "title": "Test Automation Engineer – Playwright & JMeter",
  "companyName": "MindFly Kft.",
  "confidentialCompany": false,
  "companyUrl": "https://www.profession.hu/allasok/mindfly-kft/1,0,0,0,0,0,0,0,0,0,93465",
  "locationLabel": "Budapest XIII.kerület",
  "city": "Budapest",
  "region": "Budapest",
  "postalCode": null,
  "country": "HU",
  "remote": "hybrid",
  "employmentType": "full_time",
  "salaryMin": 1200000,
  "salaryMax": 1500000,
  "salaryCurrency": "HUF",
  "salaryPeriod": "month",
  "datePosted": "2026-11-27T09:41:24+01:00",
  "validThrough": "2026-12-28T01:43:39+01:00",
  "experienceLevel": "5-10 év tapasztalat",
  "industry": "IT programozás, Fejlesztés",
  "skills": [
    "Angol felsőfok",
    "Német alapfok"
  ],
  "source": "profession.hu",
  "sourceId": "3060281",
  "scrapedAt": "2026-12-01T00:43:35.432Z",
  "salaryType": "gross",
  "salaryText": "Br. 1,2M - 1,5M Ft havi bér",
  "salaryRounded": false,
  "workingTime": "Teljes munkaidő",
  "contractTypes": [
    "Alkalmazotti jogviszony"
  ],
  "workSchedule": [
    "Kötött munkarend"
  ],
  "experienceYearsMin": 5,
  "experienceYearsMax": 10,
  "languages": [
    "Angol felsőfok",
    "Német alapfok"
  ],
  "occupation": "Tesztelő, Tesztmérnök",
  "district": "XIII",
  "locations": [
    "Budapest XIII.kerület"
  ],
  "benefits": [
    "Céges üdülés, üdültetés",
    "Szakmai tréningek"
  ],
  "mainTasks": [
    "Actively shaping and further developing test automation together with the team",
    "Becoming familiar with business processes and translating them into meaningful test scenarios"
  ],
  "companyId": "93465",
  "companyRating": null,
  "applyUrl": "https://www.profession.hu/jelentkezes/3060281",
  "applicationType": "website",
  "isPromoted": false,
  "searchUrl": null,
  "description": "Responsibilities\nYour task is to support our client's delivery team in ensuring the quality of financing applications through\nautomated tests. ...",
  "requirements": [
    "Several years of experience in software testing with a focus on test automation",
    "Practical experience with API and GUI tests, ideally with Playwright and JMeter"
  ],
  "education": "Főiskola"
}
```

How the fields are filled. Most of them are structured fields of the site; nothing is guessed.

- `datePosted` is the day the posting was **first published**, as the list shows it. The structured data of a posting page carries a `datePosted` that is renewed every night; the Actor ignores it and reads the publication time of the page instead (with descriptions).
- The salary on the **list** is the abbreviated line of the card (`500e` is 500,000, `1,5M` is 1,500,000), rounded by the site: `salaryRounded` is `true`. With **Include full descriptions** the exact numbers of the posting page replace it (`salaryRounded: false`). The line does not say gross or net outside of the text: `salaryType` comes from "Br." (gross) or "Nettó" (net). A line the Actor cannot read in full (a weekly rate, "Bónusz") gives no amount; the raw line stays in `salaryText`.
- `employmentType` is `part_time` or `full_time` from the working time, `internship` for "Szakmai gyakorlat", `freelance` for "Vállalkozói" (contractor) or "Ügynöki/MLM", `temporary` for "Alkalmi munka"; student work ("Diákmunka") alone says nothing about hours, so it is `unknown` unless the working time is stated.
- `remote` is only `unknown` when neither the site's tag nor the employer's words say anything: a posting without a tag is not necessarily on site.
- `city`, `region` and `country` come from the site's own place tag. Budapest postings are tagged with the county alone: the city is read from the label, and the region is `Budapest`. A posting tagged with another county has that county in `region` and no `city`. A posting open "nationwide" (`Országos lefedettség`) or without a place has neither.
- `applyUrl` is the site's apply page (`profession.hu/jelentkezes/<id>`). The Actor never opens it; for postings whose employer takes applications on its own career page (`applicationType: karrierlink`) the site redirects there.
- `companyName` is `null` and `confidentialCompany` is `true` when the employer is named like a private person or is a registered sole trader ("e.v."); `companyUrl`, `companyId` and `companyRating` are then `null` too.

## Use cases

- **Benchmark pay in Hungary**: salary range, gross or net (`salaryType`), in forints or euros, per hour, month or year, with the line as the site shows it (`salaryText`). Ordered by salary, the site lists the postings that state a pay first: all 10 rows of the remote test below do.
- **Watch the market**: which employers, roles, counties and Budapest districts are hiring, how many postings accept home office (`remote`), how much experience they ask for (`experienceYearsMin`, `experienceYearsMax`) and which languages (`languages`).
- **Feed a job alert or an aggregator**: a stable `id`, the publication date (`datePosted`), the apply page (`applyUrl`) and the employer's own page on the site (`companyUrl`) on every row.
- **Track staffing agencies, school cooperatives and large employers**: paste the address of a company page (`profession.hu/allasok/<company>/...`) to get all its postings.
- **Paste a search URL**: run a search on profession.hu/allasok (a keyword, a county, a category, home office, a salary filter), copy the address bar into **Search URLs** and get exactly what the page lists.

## Input

| Field | What it does |
|---|---|
| `searchUrls` | Result lists of profession.hu/allasok: `profession.hu/allasok/budapest/1,0,23,sofőr`, a category such as `profession.hu/allasok/it-programozas-fejlesztes/1,10`, a company page. The site applies every filter written in the address; the page number and query parameters are ignored, and a pasted URL keeps its own order. A posting page, the RSS feed or another site is refused with a message. |
| `keywords` | A job title or skill in Hungarian or English, searched by the site in the title and the text. |
| `location` | Budapest, one of the 19 counties (`megye`), or a country abroad (Germany, Austria, the United Kingdom...). The values are written in lower case without accents (`budapest`, `bacs_kiskun`, `germany`); the default is `any`. For one town, paste a search URL. |
| `category` | One of the 23 categories the site files its postings under (`it_development`, `sales`, `logistics`, `healthcare`...). |
| `workFromHome` | `hybrid` (home office possible) or `remote` (telework). |
| `workingTime` | `full_time` or `part_time`. |
| `postedWithin` | `today`, `yesterday`, `last_3_days` or `last_week`. |
| `sortBy` | `date` (newest first, the default), `relevance` (the site's own order) or `salary`. Applies to the search the fields describe. |
| `maxItems` | The run stops once this many postings are saved (default 50). |
| `onlyNew` | For scheduled runs: skips what an earlier run of the same search already delivered. |
| `includeDescriptions` | Opens each posting page to add the text, requirements, exact salary and publication time, expiry date, postal code and education. Off (default), no posting page is opened and a run is much faster. |

The fields make a search of their own when you fill them in, and run after the pasted URLs; leave everything empty to read the whole board, newest first.

Ready-to-copy inputs. The searches below were run on the Apify cloud on 1 December 2026 with `maxItems` at 5 or 10 and nothing else changed. Each costs the start fee of $0.0025 (one start event, 1 GB) plus $0.002 per posting at the free-plan price.

IT postings, best paid first, cut to 5, with the full text switched on (the Actor's pre-filled form leaves it off, for speed). It ran in 8.1 seconds. The 5 test rows come from 4 employers, all 5 state a pay (4 gross, 1 net, all in forints per month, from 1.1 to 2 million) and 3 are `hybrid`; the texts run from 1,483 to 4,826 characters. Cost of the 5 postings: $0.0125.

```json
{
  "category": "it_development",
  "sortBy": "salary",
  "maxItems": 5,
  "includeDescriptions": true
}
```

Postings that mention `könyvelő` (accountant) in Budapest, published in the last week, newest first, without the full text. The 10 test rows came from 9 employers, 2 are `hybrid` and 1 states a pay (1 to 1.9 million HUF gross per month). Only 5 of the 10 titles contain "könyvel": the site's search also returns related finance and office roles (audit, billing, an arbitration clerk). It ran in 4.1 seconds. Cost of the 10 postings: $0.0225.

```json
{
  "keywords": "könyvelő",
  "location": "budapest",
  "postedWithin": "last_week",
  "maxItems": 10
}
```

Remote postings ordered by salary, without the full text. All 10 test rows are `remote` and state a pay: 8 in forints (5 per month, 3 per hour) and 2 in euros (one per month, one per year), 7 of them gross and 3 net. Six of the 10 name no place at all, three are tagged `Pest megye` and one is in Budapest. It ran in 3.5 seconds. Cost of the 10 postings: $0.0225.

```json
{
  "workFromHome": "remote",
  "sortBy": "salary",
  "maxItems": 10
}
```

For a daily watch (not run with `onlyNew` in the tests above, because "only new" keeps a memory in your account; the same search without it, cut to 10 postings, returned 10 in 3 seconds): the postings of the last 3 days in Budapest, delivered and billed once.

```json
{
  "location": "budapest",
  "postedWithin": "last_3_days",
  "sortBy": "date",
  "onlyNew": true,
  "maxItems": 500
}
```

## Three ways to use it

### 1. Apify console, no code

1. Open [the Actor page](https://apify.com/bibian/profession-hu-scraper) and click **Try for free** (a free Apify account is enough). The form is already filled with a working search.
2. Change the keywords, the place, the filters or paste a profession.hu search address, then click **Start**.
3. When the run finishes, open the **Output** tab, then **Export** as CSV, Excel or JSON.
4. For a daily alert, open **Schedules**, create a daily schedule for the Actor with **Only new results** ticked, and optionally add an integration that sends new results to Slack, e-mail or Google Sheets.

### 2. Apify API with JavaScript

```bash
npm install apify-client
export APIFY_TOKEN="your token from Apify console, Settings, Integrations"
node examples/run.js
```

```js
import { ApifyClient } from 'apify-client';

const token = process.env.APIFY_TOKEN;
if (!token) {
    console.error('Set the APIFY_TOKEN environment variable first.');
    process.exit(1);
}

const client = new ApifyClient({ token });

// maxItems is kept at 5 so this test stays quick and cheap: raise it for a real export.
const input = {
    category: 'it_development',
    sortBy: 'salary',
    maxItems: 5,
    includeDescriptions: true
};

// 1024 MB is enough for this Actor and keeps the start fee low (one start event per GB).
const run = await client.actor('bibian/profession-hu-scraper').call(input, { memory: 1024 });
const { items } = await client.dataset(run.defaultDatasetId).listItems({ clean: true });

console.log(`${items.length} job postings`);
for (const job of items) {
    const range = job.salaryMax && job.salaryMax !== job.salaryMin ? `${job.salaryMin}-${job.salaryMax}` : `${job.salaryMin ?? job.salaryMax}`;
    const pay = job.salaryMin || job.salaryMax ? `${range} ${job.salaryCurrency}/${job.salaryPeriod} ${job.salaryType ?? ''}`.trim() : 'salary not stated';
    console.log(`${job.title} | ${job.companyName ?? 'confidential'} | ${job.city ?? job.region ?? job.locationLabel ?? 'no place'} | ${job.remote} | ${pay}`);
}
```

The complete file is [`examples/run.js`](examples/run.js) (ES module, Node 18 or later). It printed this on 1 December 2026:

```text
5 job postings
Webfejlesztési részlegvezető | UNIX AUTÓ KFT. | Budapest | unknown | 1800000-2000000 HUF/month net
Szoftverfejlesztési Részlegvezető - ERP | UNIX AUTÓ KFT. | Budapest | unknown | 1800000-2000000 HUF/month gross
Test Automation Engineer – Playwright & JMeter | MindFly Kft. | Budapest | hybrid | 1200000-1500000 HUF/month gross
Global ICT and SharePoint Specialist | Magyarországi Terre Des Hommes Alapitvány Lausanne | Budapest | hybrid | 1160000 HUF/month gross
BI csoportvezető | ESZFK Nonprofit Kft. | Budapest | hybrid | 1100000-1300000 HUF/month gross
```

### 3. Apify API with Python

```bash
pip install apify-client
export APIFY_TOKEN="your token from Apify console, Settings, Integrations"
python examples/run.py
```

```python
import os
import sys

from apify_client import ApifyClient

token = os.environ.get("APIFY_TOKEN")
if not token:
    sys.exit("Set the APIFY_TOKEN environment variable first.")

# Job titles can hold characters the Windows console code page cannot print: write UTF-8.
sys.stdout.reconfigure(encoding="utf-8")

client = ApifyClient(token)

# maxItems is kept at 5 so this test stays quick and cheap: raise it for a real export.
run_input = {
    "category": "it_development",
    "sortBy": "salary",
    "maxItems": 5,
    "includeDescriptions": True
}

# 1024 MB is enough for this Actor and keeps the start fee low (one start event per GB).
run = client.actor("bibian/profession-hu-scraper").call(run_input=run_input, memory_mbytes=1024)
if run is None:
    sys.exit("The run did not start.")

count = 0
for job in client.dataset(run.default_dataset_id).iterate_items(clean=True):
    count += 1
    low, high = job.get("salaryMin"), job.get("salaryMax")
    if low or high:
        span = f"{low}-{high}" if high and high != low else f"{low or high}"
        pay = f"{span} {job.get('salaryCurrency')}/{job.get('salaryPeriod')} {job.get('salaryType') or ''}".strip()
    else:
        pay = "salary not stated"
    place = job.get("city") or job.get("region") or job.get("locationLabel") or "no place"
    print(f"{job['title']} | {job.get('companyName') or 'confidential'} | {place} | {job.get('remote')} | {pay}")
print(f"{count} job postings")
```

The complete file is [`examples/run.py`](examples/run.py). Never put your token in the code: read it from the `APIFY_TOKEN` environment variable as above. On Windows, the file switches the console output to UTF-8, because the postings hold characters its default code page cannot print.

## Pricing

Pay per result: **$0.002 per job posting** ($2.00 per 1,000 postings), plus a start fee of $0.0025 per GB of run memory, with no monthly subscription. These are the free-plan prices; paid Apify plans get lower ones (down to $0.0016 per posting, $1.60 per 1,000, on the highest tiers). A run that saves 100 postings costs about $0.20 plus the start fee. The Actor's default memory is 4 GB, which counts four start events ($0.01) when you start it from the console without changing it; the API examples above ask for 1 GB, one start event, because the test runs of the inputs above peaked at 75 MB. For an export of several thousand postings in one run, raise `memory`. Apify's free plan includes monthly credits, enough to try it. Prices are those the Apify API returned when this guide was written (1 December 2026); the [Store page](https://apify.com/bibian/profession-hu-scraper) is the reference.

## Limits and honest notes

- **The site's keyword search is wide.** The Actor builds the address the site uses, so a keyword also returns related titles: of the 10 rows of the `könyvelő` test, 5 have "könyvel" in the title and the others are finance or office roles. Paste a search URL if you need the exact page.
- **Few postings state a pay.** On the pre-filled search (the 50 first IT postings, list only), 4 state one; 1 of the 10 accountant rows does. Ordered by salary the site puts the postings with a pay first, which is why every row of the salary-ordered tests has one. The Actor never estimates a pay.
- **List pay is rounded.** Without full descriptions, a monthly line such as `Br. 800e - 3,0M Ft havi bér` becomes 800,000 and 3,000,000 with `salaryRounded: true` (6 of the 10 pay rows of the remote test). Hourly lines (`2 500 Ft/óra`) are written in full and are exact. Turn full descriptions on for the exact numbers of the posting page.
- **The pre-filled address keeps the site's own order.** A pasted search URL is read in the order the site gives it, with promoted postings first: in the pre-filled run, 30 of the 50 rows are promoted (`isPromoted: true`) and the dates run from 4 Nov to 30 Nov. A search built from the fields (keyword, category, location...) is newest first unless you choose another **Sort by**.
- **Home office is only what the site tags.** In the pre-filled run, 20 of 50 postings are `hybrid`, 5 `remote` and 25 `unknown`: a posting without a tag is not necessarily on site.
- **Full text is slower.** The site is read at one request per second at most: 5 postings with the full text took 8 seconds, while 50 postings from the list alone took 5 seconds. The Actor's own estimate for the whole board is about 15 minutes without descriptions (about 820 result pages of 20 postings; 16,393 live postings on 29 Nov 2026), which this guide did not re-measure.
- **Contract types follow the site's tags.** `employmentType` is read from the working time and the contract type: a student job (`Diákmunka`) is `part_time` when the working time says so, a contractor (`Vállalkozói`) is `freelance` and an occasional job (`Alkalmi munka`) is `temporary`, even when the search used a full-time filter.
- Some postings name no place (home office or nationwide): `city` and `region` are then `null`. A posting tagged with a county only has the county in `region` and no `city`.
- A search with no result, or a page past the last one, is empty, not an error. A posting that disappears between the list page and its own page is skipped, with a warning in the log.
- Postings carry the employer's text as written: Hungarian mostly, sometimes English or German. The Actor does not translate it.
- Descriptions and task lists are cleaned of personal contact data: e-mail addresses, phone numbers and named contacts are removed, and the "how to apply" block where recruiters sign is never read. The filter works on patterns and common given names, so a rare name can slip through: check before you republish a text.
- Postings are written by businesses, some of them sole traders who trade under their own name: an employer named like a private person (`Surname Given name`, or ending in "e.v.") is left out (`companyName: null`, `confidentialCompany: true`, no employer page). The test is on the name alone: two to four capitalised words and a common Hungarian given name.
- The dataset contains job postings only. No candidate or recruiter personal data is collected.
- This is an unofficial tool, not affiliated with Profession.hu. Check the rules that apply to your use of the data, for example data protection law.

## FAQ

**Do I need an account, cookies or a proxy for profession.hu?** No. The Actor reads publicly visible pages only, and handles the site's firewall on its own (it asks for result lists the way a browser does, and falls back to a proxy if a page is refused).

**Why is the salary empty on most postings?** Because most employers do not publish one. The Actor reports it when the site shows it, and never estimates it.

**Why is `remote` often `unknown`?** The site only tags the postings that offer home office ("Hibrid") or telework ("Távmunka / Remote"). The others say nothing, and the Actor does not call them on site.

**Why are `postalCode`, `validThrough` or `description` empty?** They are on the posting page, which the Actor opens only with **Include full descriptions**.

**Why is my salary in hundreds of thousands, or rounded?** Forint amounts are large, and the list shows them abbreviated (`1,5M`). Look at `salaryRounded`: `true` means the site's abbreviated line, `false` means the exact figure.

**Do the filters match exactly what I see on the site?** Yes: the keyword search, the county, the category and the other filters are the site's own, so a keyword like "sofőr" also returns related titles such as "gépjárművezető". Check with a pasted search URL if you need the exact page.

**Which formats can I export?** JSON, CSV, Excel, XML, HTML table or RSS, from the dataset page or through the API.

**Is it legal to scrape?** The Actor collects publicly visible postings and keeps to one request per second. How you use the data is your responsibility: check the site's terms and the laws that apply to you, for example the GDPR.

**Need another site, a missing field or a new filter?** Open an issue in the Issues tab of the Actor on Apify and say what you need, with an example URL if you have one.

## Related Actors

- [BestJobs.eu Scraper · Romania Jobs & Salaries](https://apify.com/bibian/bestjobs-jobs-scraper): Romanian job postings.
- [eJobs.ro Scraper · Romania Jobs & Salaries](https://apify.com/bibian/ejobs-jobs-scraper): the other large Romanian board.
- [Prace.cz Scraper · Czech Jobs & Salaries](https://apify.com/bibian/prace-jobs-scraper): Czech job postings.
- [Profesia.sk Scraper · Slovak Jobs & Salaries](https://apify.com/bibian/profesia-jobs-scraper): Slovak job postings.

## Feedback

Need another board, filter or field? Open an issue in the Issues tab of the Actor on Apify and say what you need: requests are read, and the most asked ones are built next.

The code in `examples/` is released under the MIT license (see [LICENSE](LICENSE)). The data belongs to its original publishers.
