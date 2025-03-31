
CREATE TABLE f_open_positions (
    open_pos_sk BIGINT IDENTITY(1,1),
    position_id VARCHAR(50),
    org_structure_2sk INTEGER,
    location_2sk INTEGER,
    pay_plan_2sk INTEGER,
    pay_grade_2sk INTEGER,
    career_field_2sk INTEGER,
    post_date DATE,
    expected_fill_date DATE,
    status VARCHAR(50),
    create_tmstmp TIMESTAMP,
    PRIMARY KEY(open_pos_sk)
);
