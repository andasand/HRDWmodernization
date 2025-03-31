
# FedScope Employment Cube - Entity Relationship Diagram

This diagram represents the dimensional model of the **FedScope Employment Cube**, structured in a star schema with the central fact table surrounded by several dimension tables.

## Fact Table

- **f_employment**
  - `agency_2sk` → d_agency
  - `location_2sk` → d_location
  - `occupation_2sk` → d_occupation
  - `grade_2sk` → d_grade
  - `gender_2sk` → d_gender
  - `ethnicity_2sk` → d_ethnicity
  - `date_id` → d_date

## Dimension Tables

- **d_agency**
- **d_location**
- **d_occupation**
- **d_grade**
- **d_gender**
- **d_ethnicity**
- **d_date**

![fedscope employment cube](https://github.com/user-attachments/assets/f381560a-0239-4236-9dbe-4f55bbd1eb78)

Each dimension table is linked to the fact table via a foreign key, allowing for comprehensive analytical reporting across various categories such as agency, location, occupation, and demographics.

---

*Diagram representation available in the accompanying visual output.*

