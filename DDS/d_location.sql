
CREATE TABLE d_location (
    location_2sk INTEGER PRIMARY KEY,
    location_code VARCHAR(25),
    location_name VARCHAR(255),
    location_type VARCHAR(100),
    address_id INTEGER,
    create_tmstmp TIMESTAMP
);
