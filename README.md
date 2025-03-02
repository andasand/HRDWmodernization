# HRDWmodernization

A database is a storage space for data.  Developers can use database management systems (DBMS) to provide structure for data.  Database designers and data architects work at this stage.    In buidling and running computer applications, developers use databases to write data into, read from, update records, and even delete records in some cases.  A database design that allows redundent data would encounter problems with deletion, udates, and insertion.  As such, it is important to design models that ensure data integrity.

In this repo, I will add few ER diagrams that can be helpful in modernizing HR Data Warehousing environments.

U.S. Office of Personnel Management (OPM) is an excellent source for datasets, where they provide details on employee cubes used in everyday analysis (https://www.fedscope.opm.gov/employment.aspx).  Using this as a starting point, I created a relational data model that is extensible, so as to incorporate new datasets every month.

![extensible employee cube drawio](https://github.com/user-attachments/assets/7cb10a86-8eae-4d1c-a05a-cca1e967cc77)

