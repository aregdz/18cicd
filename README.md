# Лабораторная работа № 18 — сквозной CI/CD-проект автономного робота

**Выполнил:** Джараян Арег. **Тема:** «Разработка и внедрение CI/CD-пайплайна для автономной системы (робот) с обеспечением безопасности, тестирования в симуляции и развёртывания».

По страницам **292–305** методических указаний реализован многоэтапный конвейер GitHub Actions с проверками качества и безопасности, программной SITL-проверкой робота, Docker/GHCR, развёртыванием в Kubernetes Kind, Rolling Update и подписанием OTA-пакета.

## Подтверждённый итог

[Успешный запуск GitHub Actions](https://github.com/aregdz/18cicd/actions/runs/46869501998)

- **quality:** 10 модульных и HTTP-тестов, покрытие 94% (порог 80%), lint/format, Bandit SAST, pip-audit SCA, SITL
- **package:** Docker-образ собран и опубликован в **GHCR**, OTA-пакет подготовлен, подписан и проверен с Cosign
- **deploy:** тестовый кластер **Kind**, 2 реплики, HTTP smoke test и Rolling Update с версии v1 на v2

Данные SITL: **4 стороны**, длина **1,0 м**, длительность **16,384 с**, ошибка возврата **0 м**.

## Структура

- `robot/app.py`: Python HTTP-сервис (`/` и `/health`)
- `robot/navigation.py`: кинематическая модель движения по квадрату
- `tests/`: 10 модульных и HTTP-тестов
- `scripts/sitl.py`: расчёт и сохранение метрик SITL
- `scripts/firmware.py`, `verify_ota.py`: демонстрационный OTA-пакет, SHA256 и проверка версии
- `Dockerfile`: контейнеризированное приложение
- `k8s/deploy.yaml`: Kubernetes Deployment + Service (rolling update)
- `scripts/smoke.sh`: проверка приложения после развёртывания
- `.github/workflows/final-project.yml`: сквозной CI/CD

## 14 этапов

1. Checkout
2. Build
3. Lint & Format
4. SAST — Bandit
5. Unit Tests — JUnit
6. Coverage ≥80%
7. SCA — pip-audit
8. Docker Build
9. Docker Push — GHCR
10. SITL — программная кинематическая модель
11. Deploy (dev) — Kind
12. Smoke Test
13. Rolling Update
14. OTA Sign — Cosign

Формат GitHub Actions использует три последовательных задания `quality → package → deploy`. Артефакты выполнения: `quality-sitl-reports`, `signed-ota-package`, `deployment-results`.

## Ограничения

- В этом проекте SITL реализован как **самостоятельная кинематическая модель на Python**, а не как запуск Gazebo/Webots. Для полного соответствия пункту о специализированном симуляторе нужен отдельный этап.
- OTA-пакет относится к **программному симулятору робота**, не к плате STM32. Подпись Cosign создана **временным демонстрационным ключом** в CI; надёжного хранения и верификации доверенного публичного ключа на устройстве нет.
- Аудит SCA проверяет производственные зависимости: в приложении используются только стандартные библиотеки Python, сторонних зависимостей нет.
- Black в CI исправляет форматирование во временном рабочем каталоге, затем проверяет его; изменения форматирования обратно в Git не отправляются.
- В этом проекте проверена одна стратегия — Rolling Update. Canary, Blue-Green, Argo CD и аппаратный OTA оставлены для дальнейшего расширения.
- Kind работает на временной машине GitHub Actions. Постоянного публичного адреса приложения нет.

Документация: [GitHub Actions](https://docs.github.com/actions), [Kubernetes](https://kubernetes.io/docs/), [Docker](https://docs.docker.com/), [Cosign](https://docs.sigstore.dev/cosign/overview/).
