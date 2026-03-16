-- Tabla de usuarios
CREATE TABLE IF NOT EXISTS users (
	id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT NOT NULL,
    email TEXT NOT NULL UNIQUE,
    password TEXT NOT NULL,
    role TEXT NOT NULL CHECK(role IN ('admin', 'user')),
    status INTEGER NOT NULL DEFAULT(0),
    failed_attempts INTEGER NOT NULL DEFAULT(0),
    last_failed_attempt TEXT,
    created TEXT DEFAULT(CURRENT_DATE)
);

-- Tabla de datasets
CREATE TABLE IF NOT EXISTS datasets (
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	name TEXT UNIQUE,
	size INTEGER,
	accesdate TEXT NOT NULL,
	type TEXT NOT NULL,
	bits INTEGER NOT NULL,
	scale TEXT NOT NULL,
	anchor TEXT NOT NULL,
	datum TEXT NOT NULL,
	projection TEXT NOT NULL,
	utm_zone TEXT NOT NULL,
	srid INTEGER NOT NULL,
	path TEXT NOT NULL,
	created TEXT DEFAULT(CURRENT_DATE)
);

-- Tabla de historial
CREATE TABLE IF NOT EXISTS history (
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	id_datasets INTEGER NOT NULL,
	name TEXT UNIQUE,
	size INTEGER,
	accesdate TEXT NOT NULL,
	type TEXT NOT NULL,
	bits INTEGER NOT NULL,
	scale TEXT NOT NULL,
	anchor TEXT NOT NULL,
	datum TEXT NOT NULL,
	projection TEXT NOT NULL,
	utm_zone TEXT NOT NULL,
	srid INTEGER NOT NULL,
	path TEXT NOT NULL,
	created TEXT NOT NULL
);

CREATE TRIGGER IF NOT EXISTS Audit_datasets_update
BEFORE UPDATE ON datasets
FOR EACH ROW
BEGIN
	INSERT INTO history (
		id_datasets, 
		name, 
		size,
		accesdate, 
		type, 
		bits, 
		scale, 
		anchor, 
		datum, 
		projection, 
		utm_zone, 
		srid,
		path,
		admin_name)
	VALUES(
		OLD.id,
		OLD.name,
		OLD.size,
		OLD.accesdate,
		OLD.type,
		OLD.bits,
		OLD.scale,
		OLD.anchor,
		OLD.datum,
		OLD.projection,
		OLD.utm_zone,
		OLD.srid,
		OLD.path,
	);
END;










