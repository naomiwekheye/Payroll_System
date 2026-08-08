START

INPUT salary

IF salary <= 20,000 THEN
    nhif_levy = 300

ELSE IF salary <= 80,000 THEN
    nhif_levy = 500

ELSE IF salary <= 120,000 THEN
    nhif_levy = 1200

ELSE IF salary <= 200,000 THEN
    nhif_levy = 1800

ELSE IF salary <= 250,000 THEN
    nhif_levy = 2500

ELSE IF salary <= 500,000 THEN
    nhif_levy = 4500

ELSE IF salary <= 1,000,000 THEN
    nhif_levy = 7500

ELSE
    nhif_levy = 9000

END IF

OUTPUT nhif_levy

END
