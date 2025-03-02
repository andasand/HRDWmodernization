# HRDWmodernization

A database is a storage space for data.  Database designers and data architects work to create structures inside the database that can store data.  In buidling and running computer applications, developers use databases to write data into, read from, update records, and even delete records.  A database design that allows redundent data would encounter problems with deletion, udates, and insertion.  As such, it is important to design models that ensure data integrity.

Within organizations, we can expect 3 types of data stores:
1. Data Origination Systems (Operations Data Stores - ODS, Online Transaction Processing systems - OLTP)
2. Data Warehousing Systems (Normalized Data Stores - NDS, Dimensional Data Stores - DDS, Data Marts)
3. Outputs of a Data Warehouse (Online Analytical Processing - OLAP, Multidimensional Databases - MDB/Cube)

In this [video](https://www.youtube.com/watch?v=bZoO48yPi-Q&list=PLHnfxPFOoKcrVJj_zuD6g01FuPJ2CWYLe) from Software Architecture Academy on youtube is a helpful image.

![data stores](https://github.com/user-attachments/assets/26fd7c91-771f-49ae-893b-3a99d7dea615)


In this repo, I will add few ER diagrams that can be helpful in modernizing HR Data Warehousing environments.

U.S. Office of Personnel Management (OPM) is an excellent source for datasets, where they provide details on employee cubes used in everyday analysis (https://www.fedscope.opm.gov/employment.aspx).  Using this as a starting point, I created a relational data model that is extensible, so as to incorporate new datasets every month.

![extensible employee cube drawio](https://github.com/user-attachments/assets/7cb10a86-8eae-4d1c-a05a-cca1e967cc77)

