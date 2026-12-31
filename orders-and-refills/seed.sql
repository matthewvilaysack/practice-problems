DROP TABLE IF EXISTS backorders, shipments, inventory, patients;

CREATE TABLE inventory (
  sku TEXT PRIMARY KEY,
  in_stock INT NOT NULL
);
CREATE TABLE patients (
  id INT PRIMARY KEY,
  name TEXT NOT NULL,
  active BOOLEAN NOT NULL
);
CREATE TABLE shipments (
  id INT PRIMARY KEY,
  patient_id INT NOT NULL REFERENCES patients(id),
  sku TEXT NOT NULL,
  shipped_on DATE NOT NULL,
  days_supply INT NOT NULL
);
CREATE TABLE backorders (
  order_id TEXT PRIMARY KEY,
  sku TEXT NOT NULL,
  short_by INT NOT NULL
);

INSERT INTO inventory VALUES ('CATH-14', 100), ('FOAM-4', 50), ('GLUC-2', 1);

INSERT INTO patients VALUES
  (1, 'Ana', TRUE), (2, 'Ben', TRUE), (3, 'Chloe', TRUE),
  (4, 'Dev', FALSE), (5, 'Elena', TRUE);

INSERT INTO shipments VALUES
  (1, 1, 'CATH-14', CURRENT_DATE - 60, 30),
  (2, 1, 'CATH-14', CURRENT_DATE - 25, 30),
  (3, 2, 'FOAM-4',  CURRENT_DATE - 40, 30),
  (4, 2, 'FOAM-4',  CURRENT_DATE - 5,  30),
  (5, 3, 'GLUC-2',  CURRENT_DATE - 20, 14),
  (6, 4, 'CATH-14', CURRENT_DATE - 28, 30),
  (7, 5, 'CATH-14', CURRENT_DATE - 23, 30),
  (8, 5, 'FOAM-4',  CURRENT_DATE - 2,  30);
