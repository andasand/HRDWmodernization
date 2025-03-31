
CREATE TABLE d_contact_detail (
    cntct_detail_1sk INTEGER PRIMARY KEY,
    email VARCHAR(100),
    phone_number VARCHAR(25),
    address_line1 VARCHAR(255),
    address_line2 VARCHAR(255),
    city VARCHAR(100),
    state VARCHAR(100),
    postal_code VARCHAR(20),
    country VARCHAR(100),
    create_tmstmp TIMESTAMP
);
