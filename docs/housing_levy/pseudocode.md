START

FUNCTION
calculateHousingLevy(salary)
    levy<--salary*0.025
    RETURN levy
END FUNCTION

INPUT salary

levy<-- calculateHousingLevy(salary)

DISPLAY "Housing Levy = ", levy

STOP
