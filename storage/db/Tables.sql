-- Tabla de usuarios
CREATE TABLE IF NOT EXISTS users (
	id INTEGER PRIMARY key AUTOINCREMENT,
	username TEXT NOT NULL,
	email TEXT NOT NULL UNIQUE,
	password TEXT NOT NULL,
	role TEXT NOT NULL CHECK(role IN ('admin', 'user')),
	status INTEGER NOT NULL DEFAULT(0),
	failed_attemps INTEGER NOTL NULL DEFAULT(0),
	last_failed_attempt TEXT,
	created TEXT DEFAULT(CURRENT_DATE)
);

-- Tabla de datasets
CREATE TABLE IF NOT EXISTS datasets (
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	path TEXT NOT NULL,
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
	created TEXT DEFAULT(CURRENT_DATE)
);

-- Tabla de historial
CREATE TABLE IF NOT EXISTS history (
	id INTEGER PRIMARY KEY AUTOINCREMENT,
	path TEXT NOT NULL,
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
	created TEXT NOT NULL
);