-- Synthetic fixtures only. Run on a disposable database with ON_ERROR_STOP=1.
BEGIN;
CREATE EXTENSION IF NOT EXISTS postgis;
SELECT version(), PostGIS_Full_Version();
CREATE TEMP TABLE demo_points (
  id integer PRIMARY KEY, geom geometry(Point, 4326) NOT NULL,
  geog geography(Point, 4326) NOT NULL
);
INSERT INTO demo_points VALUES
 (1, ST_SetSRID(ST_MakePoint(10,10),4326), ST_SetSRID(ST_MakePoint(10,10),4326)::geography),
 (2, ST_SetSRID(ST_MakePoint(10.01,10),4326), ST_SetSRID(ST_MakePoint(10.01,10),4326)::geography),
 (3, ST_SetSRID(ST_MakePoint(11,10),4326), ST_SetSRID(ST_MakePoint(11,10),4326)::geography);
CREATE INDEX demo_points_geom_gix ON demo_points USING gist(geom);
CREATE INDEX demo_points_geog_gix ON demo_points USING gist(geog);
ANALYZE demo_points;
DO $$
DECLARE origin geography; d double precision; ids integer[]; nearest integer;
BEGIN
 SELECT geog INTO origin FROM demo_points WHERE id=1;
 SELECT ST_Distance(origin,geog) INTO d FROM demo_points WHERE id=2;
 IF d NOT BETWEEN 1090 AND 1110 THEN RAISE EXCEPTION 'Unexpected meter distance: %', d; END IF;
 SELECT array_agg(id ORDER BY id) INTO ids FROM demo_points WHERE ST_DWithin(geog,origin,2000);
 IF ids IS DISTINCT FROM ARRAY[1,2] THEN RAISE EXCEPTION 'Proximity mismatch: %',ids; END IF;
 IF EXISTS(SELECT 1 FROM demo_points WHERE NOT ST_IsValid(geom) OR ST_SRID(geom)<>4326) THEN
  RAISE EXCEPTION 'Invalid geometry or SRID'; END IF;
 SELECT id INTO nearest FROM demo_points WHERE id<>1 ORDER BY geog <-> origin LIMIT 1;
 IF nearest<>2 THEN RAISE EXCEPTION 'Nearest neighbor mismatch'; END IF;
 IF NOT ST_Intersects(ST_MakeEnvelope(10,10,10.02,10.02,4326),
   ST_SetSRID(ST_MakePoint(10,10),4326)) THEN RAISE EXCEPTION 'Boundary intersection failed'; END IF;
 IF ST_Contains(ST_MakeEnvelope(10,10,10.02,10.02,4326),
   ST_SetSRID(ST_MakePoint(10,10),4326)) THEN RAISE EXCEPTION 'Boundary containment failed'; END IF;
 IF (SELECT count(*) FROM pg_indexes WHERE tablename='demo_points' AND indexname IN ('demo_points_geom_gix','demo_points_geog_gix'))<>2 THEN
  RAISE EXCEPTION 'GiST indexes missing'; END IF;
 RAISE NOTICE 'PostGIS integration assertions passed; distance % meters', d;
END $$;
EXPLAIN (ANALYZE, BUFFERS) SELECT id FROM demo_points
 WHERE ST_DWithin(geog, ST_SetSRID(ST_MakePoint(10,10),4326)::geography, 2000);
ROLLBACK;
