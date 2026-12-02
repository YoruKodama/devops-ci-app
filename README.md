# DevOps CI app — Елисеев Юрий Сергеевич, ЭФБО-17-24

Подготовка ПР №10–11 и КР №3. Flask `/`, `/health`; GitHub Actions lint → test → image.
Образ: ghcr.io/yorukodama/devops-ci-app:<full-commit-SHA>.
Тесты: `pip install -r requirements-dev.txt && ruff check . && pytest -v`.
Docker слушает 8004 только на loopback VM. Nginx для Host-only IP публикует HTTP 80;
существующие именованные сайты devops.local и stats.devops.local сохраняются.
Секреты и SSH-ключи находятся только на управляющем узле, в Git их нет.
