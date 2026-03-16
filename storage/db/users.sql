-- ------------------- TABLE USERS -----------------

-- select

SELECT * FROM users

-- insert

INSERT INTO users (username, email, passsword, role, status)
VALUES (?, ?, ?, ?, ?);

-- update 

UPDATE users
SET username = ?
WHERE id = ?;

UPDATE users
SET email = ?
WHERE id = ?;

UPDATE users
SET password = ?
WHERE id = ?;

UPDATE users
SET role = ?
WHERE id = ?;

UPDATE users
SET status = ?
WHERE = ?;

-- delete

DELETE FROM users
WHERE id = ?;