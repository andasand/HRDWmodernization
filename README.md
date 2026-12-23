# HRDWmodernization

A database is a storage space for data.  Database designers and data architects work to create structures inside the database that can store data.  In buidling and running computer applications, developers use databases to write data into, read from, update records, and even delete records.  A database design that allows redundent data would encounter problems with deletion, udates, and insertion.  As such, it is important to design models that ensure data integrity.

In this [video](https://www.youtube.com/watch?v=bZoO48yPi-Q&list=PLHnfxPFOoKcrVJj_zuD6g01FuPJ2CWYLe) from Software Architecture Academy on youtube are 2 helpful image.

Within organizations, we can expect 3 types of data stores:
1. Data Origination Systems (ODS, OLTP)
2. Data Warehousing Systems (NDS, DDS, Data Marts)
3. Outputs of a Data Warehouse (OLAP, MDB/Cube)

![data stores](https://github.com/user-attachments/assets/26fd7c91-771f-49ae-893b-3a99d7dea615)

Databases falls into 2 broad categores:
1. Relational
2. Non-relational
   
![data stores 2](https://github.com/user-attachments/assets/a19d9795-4d88-4323-872e-f4e55861409a)

Relational databases organize data into tables with rows and columns.  Predefined relationships in the form of primary and foreign keys act as constraints ensuring data integrity.  They are also ACID compliant.
With in a relational database, we can build either normalized or non-normalized (dimensional) data models.  

The term normalized comes from set theory and relational algebra.  By following a set of rules (Normal Forms: 1NF, 2NF, 3NF, etc), we can organize data into a set of tables that reduces data redundancy and ensures data integrity.

- 1NF: each column has atomic values (no repeating groups)
- 2NF: split tables so that all non-key attributes depend on the entire primary key
- 3NF: move dependent attributes to a new table where they depend directly on a primary key

A normalized model (OLTP) is great for applications needing real-time transaction processing where inserts, updates, and deletes happen frequently.  In the end, we have a lot of small tables connected by foreign keys, which avoids duplication and enforces constraints.  Applications providing enteprise resource planning (ERP), customer resource management (CRM), and other operational solutions (ex: banking transactions) are powered by normalized data models.

On the other hand, dimensional models (OLAP) have few large tables (fact and dimension) that make for faster querying.  They are primarily used in data warehousing and great for business intelligence solutions.

## Capstone-style project documentation

See the [capstone dossier](docs/capstone/README.md) for the project question, evidence, requirements, architecture diagram, ethical and sustainability considerations, illustrative code, evaluation plan and reflection. This is a documentation framework; it does not imply course approval or validated deployment.
