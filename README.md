# Kemal Baran Dursun

Software engineer in Montreal. B.A. in Computer Science & Economics at McGill University, graduating December 2026.
Open to new grad software engineering, full-stack, and applied ML roles.

[![Portfolio](https://img.shields.io/badge/Portfolio-kemalbarandursun.com-111?style=flat-square&logo=googlechrome&logoColor=white)](https://kemalbarandursun.com)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-111?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/kemalbarandursun/)
[![Resume](https://img.shields.io/badge/Resume-PDF-111?style=flat-square&logo=readdotcv&logoColor=white)](https://kemalbarandursun.com/resume.pdf)
[![Email](https://img.shields.io/badge/Email-111?style=flat-square&logo=gmail&logoColor=white)](mailto:kemalbarandursun@gmail.com)

---

## Activity

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/activity-dark.svg">
  <img alt="My GitHub contributions over the last year, including private repositories" src="assets/activity-light.svg" width="100%">
</picture>

## Projects

### [FragMance](https://apps.apple.com/app/id6775969323) · iOS app on the App Store
An app for identifying, collecting, and discovering fragrances. Sole engineer.

- 21-screen React Native/Expo client, 58-endpoint Express REST API in strict TypeScript, PostgreSQL catalog of 63,751 fragrances
- Barcode lookup with layered fallback: direct match, external product APIs, then typo-tolerant trigram search (`pg_trgm`)
- Replaced a rule-based recommender with learned fragrance embeddings (PyTorch): +0.058 agreement with community scent profiles, 95% CI [+0.053, +0.063]; won or tied 85–90% of blind A/B comparisons
- 600+ tests on GitHub Actions CI; feature-flagged rollout with one-step rollback

`React Native` `TypeScript` `Node.js/Express` `PostgreSQL` `PyTorch` · [App Store](https://apps.apple.com/app/id6775969323) · [Website](https://fragmance.app) · [Showcase repo](https://github.com/kbaran011/fragmance-showcase)

### [Recap Engine](https://recapengine.com) · Live
Episode-aware TV recaps that stop exactly where you are in a show.

- Hono API, React frontend, PostgreSQL, deployed on Railway via Docker; Manifest V3 Chrome extension detects the episode on Netflix, Prime Video, and Disney+
- Spoiler safety enforced in the database query that feeds every prompt
- Shared recap cache keyed by show and episode boundary, so repeat requests cost no model calls

`TypeScript` `Hono` `React 19` `PostgreSQL` `Docker` · [Live app](https://recapengine.com)

### [EconSight](https://github.com/kbaran011/EconSight) · Live
Canadian macroeconomic forecasting platform with a question-answering layer over the data.

- Ingests 9 Statistics Canada and Bank of Canada indicators into PostgreSQL (raw → cleaned → model-ready)
- VAR and XGBoost forecasts with uncertainty ranges served through FastAPI to a React dashboard
- Q&A that retrieves the relevant data and passes it to Llama 3.3; downloadable PDF reports

`Python` `FastAPI` `PostgreSQL` `XGBoost` `React` · [Live demo](https://frontend-production-f45a3.up.railway.app) · [Code](https://github.com/kbaran011/EconSight)

### More

| Project | Description | Stack |
|---|---|---|
| [fix-oms](https://github.com/kbaran011/fix-oms) | FIX 4.4 session engine and order management system with a mock broker over TCP | Python (asyncio), SQLite |
| [personalized-newspaper](https://github.com/kbaran011/personalized-newspaper) | Scheduled pipeline that pulls Finnhub, RSS, and Hacker News, scores articles with an LLM, and renders a daily front page | Next.js, TypeScript, Drizzle, PostgreSQL |
| [Portfolio Optimization & Risk Engine](https://github.com/kbaran011/Quantitative_Portfolio_Optimization_-_Risk-Engine) | Mean-variance optimization, 10,000+ Monte Carlo simulations, VaR and Expected Shortfall | Python, NumPy, Pandas |
| [Global Layoffs Analysis](https://github.com/kbaran011/Global-Layoffs-Data-Cleaning-Exploratory-Analysis) | SQL cleaning and exploratory analysis of a 2020–2023 layoffs dataset | SQL |
| [Expense Tracker](https://github.com/kbaran011/Expense_Tracker_App) | Expense logging, categorization, and budget tracking | Python |

## Experience

**Data and Business Systems Intern**, Duronm Textile Company · Izmir, Turkey · Jun – Aug 2026
Python scripts to clean and merge order data, SQL queries for weekly finance reports, Excel tracking for invoices and payments.

## Skills

| | |
|---|---|
| Languages | TypeScript, Python, SQL, Bash, Java |
| Frameworks & APIs | React, React Native (Expo), Node.js/Express, FastAPI, Hono, REST |
| Data & DevOps | PostgreSQL, Prisma, Redis, Supabase, Docker, Railway, Git, GitHub Actions, Jest |
| ML & Analytics | PyTorch, NumPy, XGBoost, scikit-learn, statsmodels |

Languages spoken: English (fluent), Turkish (native), French (intermediate).
