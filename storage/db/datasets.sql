-- seelect
SELECT * FROM datasets;

-- insert
INSERT INTO datasets (name, size, accesdate, type, bits, scale, anchor, datum, projection, utm_zone, srid, path)
VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)

-- update
UPDATE datasets
SET name = ?
WHERE id = ?

-- delete
DELETE FROM datasets
WHERE id = ?
