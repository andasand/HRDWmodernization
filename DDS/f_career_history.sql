
CREATE TABLE f_career_history (
    career_hist_sk BIGINT IDENTITY(1,1),
    prsnl_2sk INTEGER,
    start_date DATE,
    end_date DATE,
    org_structure_2sk INTEGER,
    position_title VARCHAR(255),
    pay_plan_2sk INTEGER,
    pay_grade_2sk INTEGER,
    career_field_2sk INTEGER,
    occ_series_1sk INTEGER,
    create_tmstmp TIMESTAMP,
    PRIMARY KEY(career_hist_sk)
);
