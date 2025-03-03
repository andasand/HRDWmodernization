At the core of an organization is employees.  Below is an Entity-Relationship Diagram (ERD) that is optimized for transactional human resources and payroll management.  

From [MS Dataverse](https://learn.microsoft.com/en-us/dynamics365/human-resources/hr-developer-entities)

![hcmcommon-worker-entity-diagram](https://github.com/user-attachments/assets/727dc8af-c57f-4ae6-8a8f-3551258fa6d2)

- The central entity is the Worker table, which is linked to other tables that house more detailed information.  Attributes (columns) include worker id, manager id, employment start date, email address, gender, and nationality.
- Worker Personal Details table houses biographical information, such as name, date of birth, ethnicity, disability status, veteran status, marital status, and telephone number.
- Worker Personal Identification Number table captures information like SSN and work permit number.  This table connects to Worker Person Identification Type (SSN, Passport) table and Person Identification Issuing Agency (relevant government agency).
- Similarly, we have tables for worker address, employment, worker fixed compensation (salary details), worker bank account, ethic origin and language, and fixed compensation event (which tracks changes in salary, bonuses). 

The dimensional data model for employee_salary is [here](https://github.com/andasand/HRDWmodernization/blob/main/DDS/employee_ddm.md).
