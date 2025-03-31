
CREATE TABLE f_headcount (
    headcount_sk BIGINT IDENTITY(1,1),
    prsnl_2sk INTEGER,
    org_structure_2sk INTEGER,
    location_2sk INTEGER,
    pay_plan_2sk INTEGER,
    pay_grade_2sk INTEGER,
    date_id DATE,
    is_active BOOLEAN,
    create_tmstmp TIMESTAMP,
    PRIMARY KEY(headcount_sk)
);
