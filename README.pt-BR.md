<p align="center"><img src="assets/demo.gif" alt="ARA 1818 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1818 logo" width="120"></p>

# ARA 1818 — Travel Insurance Notebook

**Cada apólice numa pasta-escudo — cobertura, lacunas e custo-benefício lado a lado.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1818/actions/workflows/ci.yml/badge.svg)

## O que faz

ARA 1818 compara apólices de seguro viagem que você cola: cobertura médica, bagagem e cancelamento, franquia, assistência 24h, pontuação de cobertura 0–100, custo-benefício por prêmio e alertas de lacuna frente a um mínimo médico.

- Dashboard escuro premium com metáfora, acento e interação próprios (clique nos cartões, filtro de preço)
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + API JSON local, demo offline determinística
- Gráfico de pontuações (`assets/grafico.svg`) gerado pelo próprio código

## Interface

![ARA 1818](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1818 demo
./bin/ara1818 compare exemplo/policies.json
./bin/ara1818 grafico assets/grafico.svg
./bin/ara1818 serve   # http://127.0.0.1:18180
make check
```

## Demo determinística

```text
ARA 1818 — Travel Insurance Notebook (demo, 2026-12-18)
- Aurora Shield Plus       100.0
- Family Voyage            78.5
- Nomad Care Annual        62.0
- Backpacker Lite          29.0
- Budget Trip Basic        18.5
5 options · best: Aurora Shield Plus · average score 57.6
```

## Entrada de exemplo

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline. Edite com seus números.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1818","porta":18180}` |
| GET | `/api/demo` | deterministic demo ranking |
| POST | `/api/compare` | analyze your JSON (same shape as `exemplo/policies.json`) |

## Testes

```bash
make test
make check   # tests + chart byte-for-byte diff + demo + example
```

## Privacidade

Roda só em `127.0.0.1:18180`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. Interface trilíngue (EN padrão, PT, ES) com preferência salva em `localStorage`.

## Limites honestos

É um caderno de comparação dos números que você fornece. **Não** vende seguro, não lê as letras miúdas nem substitui corretor/seguradora licenciados — confirme exclusões, regras de doenças preexistentes e sinistros no contrato oficial.

## Licença

MIT © 2026 allyxzs. Veja [LICENSE](LICENSE).
