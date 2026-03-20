-- ---------------------- seelect -----------------------

-- Select All
SELECT id, name, size, type, scale, GTCitation, created
FROM datasets;

--Exists tif
SELECT id, name FROM datasets
WHERE name LIKE '%.tif';

-- Select by filename tif
SELECT id, name, size, type FROM datasets
WHERE name LIKE '%.tif%';

-- ---------------------- insert -----------------------
INSERT INTO datasets (name, size, accesdate, type, bits, scale, anchor, datum, projection, utm_zone, srid, path)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

-- ---------------------- update -----------------------
UPDATE datasets
SET name = ?
WHERE id = ?

UPDATE datasets
SET name = ?, size = ?, accesdate = ?, type = ?, bits = ?, scale = ?, anchor = ?, GTCitation = ?, srid = ?, path = ?, created = ?
WHERE id = ?

-- ---------------------- delete -----------------------
DELETE FROM datasets
WHERE id = ?

-- ----------------------Rollback-----------------------

-- Retrieve historical data
SELECT id, name, size, type,created
FROM history

-- Select by name
SELECT id, name, size, type,created
FROM history
WHERE name like ?

-- Rollback to the previous state and Select by filename tif
SELECT name, size, accesdate, type, bits, scale, anchor, GTCitation, srid, path, created, id_datasets
FROM history
WHERE id = ?
