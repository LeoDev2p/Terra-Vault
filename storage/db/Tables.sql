-- Tabla de usuarios
CREATE TABLE users (
	id INTEGER PRIMARY key AUTOINCREMENT,
	username TEXT NOT NULL,
	email TEXT NOT NULL UNIQUE,
	password TEXT NOT NULL,
	role TEXT NOT NULL CHECK(role IN ('Admin', 'User')),
	status INTEGER,
	created TEXT DEFAULT(CURRENT_DATE)
);

-- Tabla de datasets
CREATE TABLE datasets (
	id INTEGER PRIMARY KEY AUTOINCREMENT
	route TEXT NOT NULL
);

-- Tabla de historial
CREATE TABLE history (
	id INTEGER PRIMARY KEY AUTOINCREMENT
)