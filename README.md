# Spatial Data Science

[![Python checks](https://github.com/sadeghnejad1/Spatial-Data-Science/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/sadeghnejad1/Spatial-Data-Science/actions/workflows/ci.yml) [![Releases](https://img.shields.io/github/v/release/sadeghnejad1/Spatial-Data-Science)](https://github.com/sadeghnejad1/Spatial-Data-Science/releases)

Transparent implementations of inverse distance weighting (IDW) and global Moran's I on a small synthetic metric grid.

## Example output

![Actual demonstration output from the bundled synthetic sample](docs/demo.svg)


## Example

`python -m src.demo --input data/points.csv` calculates IDW at x=50 m, y=50 m using power 2 and global Moran's I using symmetric binary weights within 150 m.

Fields: sample ID, x and y in meters in a local fictional Cartesian grid, and unitless observations. The grid has no real CRS or known Earth location. Do not apply Euclidean distance directly to longitude/latitude. Duplicate coordinates are rejected, exact interpolation returns the observed value, and zero variance or no neighbor links causes an explicit error.

## Method scope

Moran's I includes all points and counts each symmetric link twice. The example is descriptive, without a significance test. Pairwise weights use O(n²) time; production workflows should use a spatial index. The [PostGIS integration example](examples/postgis.sql) runs in a disposable database, tests WGS84 geography distance in meters, intersection semantics, nearest neighbors, validity, and GiST indexes, and rolls back. CI executes it against PostgreSQL 16/PostGIS 3.4; see the workflow status. Run locally against a disposable PostGIS database with `psql -v ON_ERROR_STOP=1 -f examples/postgis.sql`. GeoPandas/PostGIS are not required by the runnable core.

## Quick start

Python 3.12 is the tested runtime. From this repository directory:

```bash
python -m venv .venv
```

Activate with `.venv\Scripts\activate` (Windows CMD) or `source .venv/bin/activate` (macOS/Linux), then:

```bash
python -m pip install -r requirements.txt
python -m src.demo
python -m unittest discover -s tests -v
```

The demonstration works without accounts, credentials or external data services. The workflow under `.github/workflows/ci.yml` repeats the compile, unit-test and CLI checks on GitHub.

## Data and responsible use

See [DATA.md](DATA.md). Bundled data is synthetic and generated for illustration, not field measurements, and contains no private research files. Do not commit credentials or restricted data. There is no claim of operational hazard prediction, validated scientific performance, or reproduction of the author's published findings.

## About

Mostafa Sadeghnejad, Ph.D. | GeoAI and geospatial data science

[MikeGeoAI](https://mikegeoai.com/) · [Research Lab](https://mikegeoai.com/lab.html) · [GitHub profile](https://github.com/sadeghnejad1)
