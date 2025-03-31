### Dimensional Model for HR Analytics

An application like PeopleSoft or Workday stores information in a relational normalized data model like in the example: [Employee normalized dimension model](https://github.com/andasand/HRDWmodernization/blob/main/NDS/employee_ndm.md)

Below is the conversation of the normalized data model into a dimensional data model, which makes for fast queries and great for business intelligence.

We have a star schema, with fact tables storing measurable business processes and dimension tables storing descriptive attributes.

![employee_dds drawio](https://github.com/user-attachments/assets/a2f1546e-a1d4-4a04-90e7-90ad6b4ec847)

