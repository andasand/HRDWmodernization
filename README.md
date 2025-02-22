# HRmodernization

In this repo, I will add few ER diagrams that can helpful in modernizing HR environments, especially for data warehousing purposes.  

## Relationships Overview
### Personnel are linked to positions and organizational units.
### Positions are linked to location, job codes, and pay grades.
### Career history tracks personnel movement across roles and pay levels.
### Date dimension helps analyze trends over time.
 
  ### EmployeeHeadcount
  ![personeel headcount](https://github.com/user-attachments/assets/e2b53dbe-53de-4bc3-a7e4-5810e5141cb8)
  ### CareerHistory
  ![career history](https://github.com/user-attachments/assets/d65fb656-22b1-4252-b333-a3b7a340159d)
  ### OpenPositions
  ![open positions](https://github.com/user-attachments/assets/15a10f40-6a52-4e18-8fcd-63e57079b268)

## 1. Fact Tables (Core Data)
- f_prsnl_headcount (Personnel Headcount)

 - Tracks the number of personnel, their age, years of service, and work schedule.
 - Connected to d_personnel, d_position, d_date, d_veteran_status.

- f_open_position (Job Openings)
 - Contains details on open positions, their status, and authorization.
 - Connected to d_position, d_location, d_date, d_career_field.

= f_career_history (Employee Career Movements)
 - Logs changes in personnel positions, salary, and roles.
 - Connected to d_personnel, d_position, d_pay_grade, d_date, d_org_structure.

## 2. Dimension Tables (Supporting Information)

- d_personnel (Employee details)
 - Stores personal information, employment type, supervisor, and job history.

- d_position (Job Position)
 - Details about job roles, related department, and organization structure.

-d_org_structure (Organization Hierarchy)
 - Defines department structures, reporting levels, and hierarchies.

- d_location (Work Locations)
 - Captures office addresses, cities, and country codes.

- d_date (Time Dimension)
 - Tracks key date attributes like fiscal years, quarters, and holidays.

- d_career_field & d_career_specialty (Job Categories)
 - Define broad job families and specialized skills.

- d_pay_plan, d_pay_grade, d_pay_step (Compensation Details)
 - Manage employee pay structures.
   
- d_employee_type & d_employee_subtype (Employment Types)
 - Distinguish full-time, part-time, contractor roles.

- d_language_skill (Language Proficiency)
  - Tracks employee language skills and proficiency levels.

- d_manager_level (Management Hierarchy)
  - Defines levels of management positions.

