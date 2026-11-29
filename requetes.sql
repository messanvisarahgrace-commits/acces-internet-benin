CREATE DATABASE IF NOT EXISTS analyse_data CHARACTER SET utf8mb4;
USE analyse_data;

CREATE TABLE IF NOT EXISTS internet (
  id INT AUTO_INCREMENT PRIMARY KEY,
  pays VARCHAR(100),
  code_pays CHAR(3),
  annee INT,
  valeur DECIMAL(10,4)
);

-- 1. Évolution du Bénin
SELECT annee, valeur FROM internet
WHERE pays = 'Benin' AND annee >= 2010 ORDER BY annee;

-- 2. Top 10 en 2024
SELECT pays, valeur FROM internet
WHERE annee = 2024 ORDER BY valeur DESC LIMIT 10;

-- 3. Plus forte progression 2000-2024
SELECT a.pays, b.valeur - a.valeur AS progression
FROM internet a JOIN internet b ON a.pays = b.pays
WHERE a.annee = 2000 AND b.annee = 2024
ORDER BY progression DESC LIMIT 5;

-- 4. Le Bénin face à ses voisins en 2024
SELECT pays, valeur FROM internet
WHERE annee = 2024
  AND pays IN ('Benin','Nigeria','Togo','Ghana','Burkina Faso')
ORDER BY valeur DESC;

-- 5. Moyenne par année
SELECT annee, ROUND(AVG(valeur), 2) AS moyenne
FROM internet
WHERE annee IN (1990, 2000, 2010, 2015, 2020, 2024)
GROUP BY annee ORDER BY annee;