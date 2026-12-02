# DevOps CI app — Елисеев Юрий Сергеевич, ЭФБО-17-24

Подготовка ПР №10–11 и КР №3. Flask `/`, `/health`; GitHub Actions lint → test → image.
Образ: ghcr.io/yorukodama/devops-ci-app:<full-commit-SHA>.
Тесты: `pip install -r requirements-dev.txt && ruff check . && pytest -v`.
Docker слушает 8004 только на loopback VM. Nginx для Host-only IP публикует HTTP 80;
существующие именованные сайты devops.local и stats.devops.local сохраняются.
Секреты и SSH-ключи находятся только на управляющем узле, в Git их нет.

## Deploy
`deploy` runs only on push to main, after image. Runner label: devops-vm.
The immutable image tag is passed as `-e app_tag=$GITHUB_SHA`.
The committed default app_tag stays at the preparation SHA; manual Ansible runs restore that baseline.
Concurrent deploys are serialized; a running deploy is never canceled.
PR workflows use GitHub-hosted runners and never run deploy.
The local controller must already have Ansible and community.docker 5.4.1 installed.
