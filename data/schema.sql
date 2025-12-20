PRAGMA foreign_keys = ON;

CREATE TABLE person (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nombre    TEXT NOT NULL,
    apellido  TEXT NOT NULL,
    dni       TEXT NOT NULL UNIQUE,
    email     TEXT
);

CREATE TABLE citizen (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    person_id INTEGER NOT NULL UNIQUE,
    district  TEXT,
    FOREIGN KEY (person_id) REFERENCES person(id) ON DELETE CASCADE
);

CREATE TABLE police (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    person_id     INTEGER NOT NULL,
    cip           TEXT NOT NULL UNIQUE,
    badge         TEXT,
    unit          TEXT,
    status        TEXT,
    qualifications REAL,
    FOREIGN KEY (person_id) REFERENCES person(id) ON DELETE CASCADE
);

CREATE TABLE interventions (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    citizen_id  INTEGER NOT NULL,
    police_id   INTEGER NOT NULL,
    description TEXT NOT NULL,
    evidence    TEXT,
    puntuacion  INTEGER NOT NULL CHECK (puntuacion BETWEEN 1 AND 5),
    FOREIGN KEY (citizen_id) REFERENCES citizen(id) ON DELETE CASCADE,
    FOREIGN KEY (police_id)  REFERENCES police(id)  ON DELETE CASCADE
);

CREATE TABLE badge_blacklist (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    badge      TEXT NOT NULL UNIQUE,
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE badge_blacklist_reports (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    badge_id   INTEGER NOT NULL,
    citizen_id INTEGER NOT NULL,
    description TEXT NOT NULL,
    puntuacion  INTEGER NOT NULL CHECK (puntuacion BETWEEN 1 AND 5),
    created_at  TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (badge_id)   REFERENCES badge_blacklist(id) ON DELETE CASCADE,
    FOREIGN KEY (citizen_id) REFERENCES citizen(id)        ON DELETE CASCADE
);
