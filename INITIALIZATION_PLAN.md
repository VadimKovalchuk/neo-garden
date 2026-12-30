# neo-garden — план ініціалізації

## 1. Погоджені вихідні умови

- Призначення: автоматизація поливу.
- Платформа: Raspberry Pi + ESP32; Python-сервіс із web UI та API.
- Особистий проєкт. Власник погодив публічний доступ до [репозиторію на GitHub](https://github.com/VadimKovalchuk/neo-garden).
- Локальне середовище: macOS, PyCharm, Air, Codex і JetBrains MCP.
- Аудит Codex від 30 грудня 2026: наявний мінімальний uv scaffold, Python 3.15, src layout, uv_build, порожній README, відсутні Git, проєктні тести та AGENTS.md. Реальне виконання на Raspberry Pi не перевірялося.

## 2. Рекомендовані технічні рішення

- Python 3.13.x для macOS та Raspberry Pi OS Lite 64-bit на основі Debian 13 Trixie. У pyproject.toml: `requires-python = ">=3.13,<3.14"`; у .python-version: `3.13`. Це консервативна початкова сумісність з однією гілкою Python; перегляд після тестування.
- uv, uv_build, src layout, pytest, pytest-cov, Ruff, mypy strict для production Python.
- Один публічний репозиторій, один host service на початку, симуляція до реального керування.
- Прошивка ESP32 — окремий runtime. Web framework, протокол, firmware framework, база даних, deployment та електрична схема не визначаються на етапі bootstrap.
- Раніше обговорювали Raspberry Pi 4 (перехід на 5), Waveshare ESP32-S3-ETH-8DI-8RO та кульові клапани. Це кандидатна конфігурація: підтвердити точну ревізію, кількість зон, схему та безпечні стани перед реалізацією.

## 3. Етапи

### Етап 0 — підготувати локальний Git

- Перевірити фактичний стан каталогу, що це саме neo-garden, та відсутність Git або конфліктних змін.
- Створити кореневий .gitignore: .venv/, __pycache__/, .pytest_cache/, .ruff_cache/, .mypy_cache/, .coverage, htmlcov/, dist/, build/, .DS_Store, локальні .env та секрети, machine-specific .idea/ settings. Не ігнорувати uv.lock, .python-version, pyproject.toml.
- Якщо Git дійсно відсутній, після погодження ініціалізувати локальний репозиторій: git init -b main.
- Перевірити git status, staged files, відсутність секретів і випадково доданих артефактів.
- Зробити локальний checkpoint початкового scaffold після перевірки власником (коміт або аналогічна копія, якщо Git-ідентичність не налаштована).

Критерій: локальний репозиторій зі зрозумілим початковим станом; жодних remote або push.

### Етап 1 — створити інструкції

- Додати погоджений AGENTS.md у корінь neo-garden.
- Не дублювати глобальні інструкції; перевірити нову сесію Codex, щоб вона успадковувала обидва рівні.
- Заповнити мінімальний README: призначення, поточний статус, цільова платформа, спосіб запуску (після перевірки), відсутність фізичних інтеграцій.
- Створити docs/ лише для документів, які реально потрібні; записати перші ADR для версії Python та меж host/controller.

Критерій: правила не видають заплановані компоненти за реалізовані.

### Етап 2 — Python та інженерний baseline

Після погодження встановлення Python і dev-залежностей:
1. Перевірити поточні uv, .python-version, pyproject.toml і .venv. Узгодити версії build backend, не оновлювати його без причини.
2. Встановити 3.13 через uv, якщо відсутній (`uv python install 3.13`).
3. Оновити requires-python в pyproject.toml, виконати `uv python pin 3.13`, синхронізувати .venv та lockfile через uv; попередити, якщо середовище буде замінено.
4. Додати тільки dev-залежності: `uv add --dev pytest pytest-cov ruff mypy`. Залишити runtime-залежності порожніми до вибору архітектури.
5. Налаштувати Ruff (target-version py313, line-length 100 як початковий стандарт), pytest (testpaths = ["tests"]) і mypy (python_version 3.13, strict = true для src).
6. Перевірити та за потреби перепризначити interpreter PyCharm на .venv. Не змінювати системний Python.
7. Прибрати згенерований src/main.py тільки після перевірки, що він не містить потрібних користувачеві змін і видалення погоджено.
8. Додати осмислений smoke test існуючого console entry point; не вигадувати irrigation domain logic. Тести мають перевіряти поточну поведінку, а не лише імпорт.
9. Створити PyCharm Run Configuration для pytest, бажано shared якщо вона переносима (без абсолютних локальних шляхів і секретів). Перетворити MCP run execution на додатковий шлях перевірки.

Критерій: `uv run --locked python --version` показує 3.13.x, smoke test реально виконується, налаштування відтворюються з lockfile.

### Етап 3 — перевірки та локальний checkpoint

Запустити з кореня:

```bash
uv lock --check
uv sync --locked
uv run --locked python --version
uv run --locked neo-garden
uv run --locked ruff check .
uv run --locked ruff format --check .
uv run --locked mypy src
uv run --locked pytest --cov=neo_garden --cov-report=term-missing
uv build
```

Запуск `neo-garden` дозволений тут лише для перевіреного placeholder без hardware I/O. У подальшому використовувати тільки явно визначений simulation/smoke mode. Не змінювати тести лише для отримання PASS. Зафіксувати кількість тестів, результати кожної команди, проблеми MCP і залишкові обмеження. Перевірити git diff перед погодженим локальним комітом. Не стверджувати сумісність з Raspberry Pi до перевірки на Linux/ARM64.

### Етап 4 — публічний репозиторій GitHub і CI

- Перевірити власника VadimKovalchuk і публічну видимість neo-garden. Зберегти початковий коміт GitHub із файлом LICENSE.
- Перед публікацією перевірити файли, усю історію Git і метадані комітів на секрети, персональні дані, приватні мережеві параметри та конфігурацію пристроїв. Для локальних комітів використовувати GitHub noreply.
- Налаштувати й перевірити `origin` для `https://github.com/VadimKovalchuk/neo-garden.git`. Отримати окреме погодження на коміт і на push. Не використовувати force-push.
- Додати [GitHub Actions CI](.github/workflows/ci.yml) для Python 3.13 і uv. Перевірити lockfile, виконати `uv sync --locked`, Ruff lint і format, strict mypy, pytest із coverage та збірку пакета. Закріпити дії за перевіреними повними SHA комітів і надати лише `contents: read`. Не виконувати deployment і не підключати живі пристрої в CI.
- Перевірити принаймні Linux CI; окремо перевірити цільовий Raspberry Pi ARM64 перед релізом. Для залежностей з native extensions, якщо з'являться, потрібна перевірка саме на цільовій архітектурі.
- Після першого успішного CI розглянути захист main (якщо доступний для плану GitHub).

### Етап 5 — requirements та архітектура (не виконувати під час bootstrap)

Погодити:
- кількість зон, типи клапанів/насосів, реальна конфігурація контролерів, допустимі паралельні операції, безпечні стани і ручний override;
- поведінку при розриві зв'язку, перезавантаженні, втраті часу та живлення; локальні обмеження тривалості активації;
- контракти host/controller: transport, command identity, acknowledgement, reported/observed state, timeouts, stale command handling;
- правила планування поливу, збереження налаштувань та журналу, web API/UI, доступ з локальної мережі й віддалений доступ;
- simulation, component, integration, contract та HITL testing; тестові стенди окремо від реальних клапанів;
- обраний deployment і firmware toolchain.

Лише після цих рішень створити docs/REQUIREMENTS.md, docs/ARCHITECTURE.md, docs/TEST_STRATEGY.md та потрібні ADR, оновити AGENTS.md.

### Етап 6 — перший функціональний increment

Один симульований контролер, одна зона, керування через сервіс/API, статус і stop; обмеження часу та відмови перевірені тестами. Реальна прошивка та фізичний запуск — окрема погоджена фаза після simulation/HITL acceptance.

## 4. Промпт для Codex — початкове налаштування

Відкрити neo-garden у PyCharm, додати AGENTS.md у корінь, створити нову сесію (Astra, Medium або High, Workspace access, Standard).

```text
Initialize the neo-garden engineering foundation according to the
project AGENTS.md and the initialization plan.

First inspect the actual repository and compare it with the prior
assessment. Propose a short execution plan and confirm that all changes
will remain inside neo-garden.

Implement only phases 0–3 after my approval:
- create sensible .gitignore rules and initialize local Git only if absent;
- preserve a reviewable checkpoint before changing the scaffold;
- use Python 3.13.x, update the uv metadata and environment consistently;
- add only pytest, pytest-cov, Ruff and mypy as approved development tools;
- configure lint, format, strict production type checking and test discovery;
- add a meaningful smoke test for the existing placeholder behavior;
- update README, and document the approved baseline decisions.

Ask before installing Python or dependencies, replacing an existing
environment, deleting the sample file, or making a commit. Before running
commands, verify that they do not access any physical controller.

Run the relevant validation commands and JetBrains MCP inspections.
Report diffs, real command output summaries, test counts and limitations.
Never claim Raspberry Pi compatibility without target validation.

Do not implement irrigation logic, choose a web or firmware framework,
contact devices, flash firmware, deploy, create a remote or push changes.
Pause for review before phases 4–6.
```

## 5. Джерела для вибору технічного baseline

- Raspberry Pi OS: https://www.raspberrypi.com/software/operating-systems/
- Debian Trixie Python 3: https://packages.debian.org/trixie/python3
- Python lifecycle: https://devguide.python.org/versions/
- uv project settings: https://docs.astral.sh/uv/concepts/projects/config/
- uv locking and syncing: https://docs.astral.sh/uv/concepts/projects/sync/
- Waveshare board documentation (candidate only): https://www.waveshare.com/wiki/ESP32-S3-ETH-8DI-8RO

Це план для локального репозиторію користувача, а не звіт про вже виконані зміни. Наявний Mac, Raspberry Pi, GitHub, firmware і CI не були змінені або перевірені цим документом.
