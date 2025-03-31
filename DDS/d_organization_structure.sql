
CREATE TABLE d_organization_structure (
    org_structure_2sk INTEGER PRIMARY KEY,
    org_unit_id VARCHAR(25),
    org_unit_name VARCHAR(255),
    parent_org_2sk INTEGER,
    create_tmstmp TIMESTAMP
);
