# MDRP La Paz: despacho de entregas de comida sobre la red vial real

Simulador del *Meal Delivery Routing Problem* (MDRP) que compara dos políticas de despacho sobre la red vial de La Paz, Baja California Sur:

- **FCFS:** cada orden se asigna al repartidor libre más cercano.
- **Rolling Horizon (RH):** cada 5 min se agrupan órdenes del mismo restaurante y se asignan en dos etapas (Reyes et al., 2018).

Las rutas se calculan con [OSRM](https://project-osrm.org/) 5.27.1 sobre OpenStreetMap. El repositorio trae el código, la red vial preprocesada, las instancias y las corridas del artículo.

## Requisitos

[Docker](https://docs.docker.com/get-docker/) con Compose v2, unos 2 GB de disco y 2 GB de RAM. No hace falta instalar Python.

## Inicio rápido

```bash
git clone https://github.com/AlanSamaSM/mdrp-lapaz-bcs.git
cd mdrp-lapaz-bcs
docker compose up -d osrm
docker compose run --rm sim bash reproduce.sh prueba-rapida
```

Simula el escenario S1 con la semilla 2025 y compara el resultado con una corrida del artículo. Tarda alrededor de 1 min y debe terminar con:

```
Comparación <fecha>_prueba_rapida vs 20261024_repro_check: 4 idénticos, 0 diferentes
```

Para detener el servidor: `docker compose down`.

## Reproducir el artículo

Cada objetivo se ejecuta con `docker compose run --rm sim bash reproduce.sh <objetivo>`. Las corridas nuevas se guardan en `results/experiments/<fecha>_<objetivo>/` y se comparan con las del artículo, que nunca se modifican.

| Objetivo | Qué hace | Tiempo aprox. |
|---|---|---|
| `prueba-rapida` | S1, semilla 2025, con OSRM | 1 min |
| `prueba-rapida-euclid` | S1, semilla 2025, en línea recta | < 1 min |
| `circuity` | Rodeo de la red vial frente a la línea recta | < 1 min |
| `main` | Campaña principal: 4 escenarios × 10 semillas × 2 políticas | 10 min |
| `euclid` | Control en línea recta a 651.1 m/min | 1 min |
| `kappa` | Control en línea recta a 472.1 m/min | 1 min |
| `updfirst` | Orden inverso de las fases de cada época | 10 min |
| `timing` | Tiempo de cómputo por escenario | 4 min |
| `paper` | Tablas y cifras del artículo en `results/paper/` | segundos |
| `all` | Todo lo anterior | 30 min |

`bash reproduce.sh help` muestra la lista completa

`paper` genera un CSV por tabla (`table1_scenarios.csv` a `table5_efficiency.csv`), uno para la Fig. 2 (`fig2_boxplot.csv`) y otro con las cifras del texto (`text_numbers.csv`). Por defecto usa las corridas del artículo; `python scripts/paper_tables.py --help` explica cómo pasarle corridas nuevas.

## Escenarios y parámetros

| Escenario | ρ (órdenes por repartidor) | Repartidores |
|---|---|---|
| `S1_baja` | 18 | 55–59 |
| `S2_moderada` | 26 | 38–41 |
| `S3_media` | 35 | 29–30 |
| `S4_alta` | 52 | 19–21 |

Los parámetros del modelo están en [src/config.py](src/config.py)

## Datos

- **Instancias** (`data/synthetic_lapaz_orders_seed2025.csv` a `seed2034.csv`): entre 988 y 1 047 órdenes por día, generadas con `scripts/make_synth_orders.py`.
- **Restaurantes** (`data/la_paz_restaurants.geojson`): 25 restaurantes de OpenStreetMap.
- **Red vial** (`osrm_data/`): Baja California Sur, OpenStreetMap a diciembre de 2025, preprocesada para OSRM 5.27.1. No la regenere si quiere rutas idénticas a las del artículo.

## Estructura

```
src/          simulador
scripts/      experimentos, estadística, figuras y tablas del artículo
data/         instancias y restaurantes
osrm_data/    red vial para OSRM
results/      corridas del artículo
reproduce.sh  objetivos de reproducción
```

## Licencia

El código usa la licencia MIT ([LICENSE](LICENSE)). `osrm_data/` y `data/la_paz_restaurants.geojson` derivan de OpenStreetMap y usan la ODbL 1.0, © OpenStreetMap contributors ([DATA_LICENSE.md](DATA_LICENSE.md)).
