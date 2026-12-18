<p align="center"><img src="assets/demo.gif" alt="ARA 1818 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1818 logo" width="120"></p>

# ARA 1818 — Travel Insurance Notebook

**Cada póliza en una carpeta-escudo: cobertura, huecos y valor lado a lado.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1818/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1818 compara pólizas de seguro de viaje que pegas: cobertura médica, equipaje y cancelación, deducible, asistencia 24h, puntuación de cobertura 0–100, valor por prima y avisos de huecos frente a un mínimo médico.

- Panel oscuro premium con metáfora, acento e interacción propios (clic en tarjetas, filtro de precio)
- Interfaz trilingüe EN (por defecto) / PT / ES con preferencia guardada
- CLI + API JSON local, demo offline determinista
- Gráfico de puntuaciones (`assets/grafico.svg`) generado por el propio código

## Interfaz

![ARA 1818](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Ejecutar localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1818 demo
./bin/ara1818 compare exemplo/policies.json
./bin/ara1818 grafico assets/grafico.svg
./bin/ara1818 serve   # http://127.0.0.1:18180
make check
```

## Demo determinista

```text
ARA 1818 — Travel Insurance Notebook (demo, 2026-12-18)
- Aurora Shield Plus       100.0
- Family Voyage            78.5
- Nomad Care Annual        62.0
- Backpacker Lite          29.0
- Budget Trip Basic        18.5
5 options · best: Aurora Shield Plus · average score 57.6
```

## Entrada de ejemplo

Ver [`exemplo/`](exemplo/): datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente offline. Edítalos con tus números.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1818","porta":18180}` |
| GET | `/api/demo` | deterministic demo ranking |
| POST | `/api/compare` | analyze your JSON (same shape as `exemplo/policies.json`) |

## Pruebas

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidad

Funciona solo en `127.0.0.1:18180`, offline, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. Interfaz trilingüe (EN por defecto, PT, ES) con preferencia guardada en `localStorage`.

## Límites honestos

Es un cuaderno de comparación de los números que aportas. **No** vende seguros, no lee la letra pequeña ni sustituye a un corredor/aseguradora con licencia: confirma exclusiones, enfermedades preexistentes y siniestros en la póliza oficial.

## Licencia

MIT © 2026 allyxzs. Ver [LICENSE](LICENSE).
