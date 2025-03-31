from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy import create_engine, MetaData, text
from sqlalchemy import MetaData, Table, Column, Integer, Float, String, Date, TIMESTAMP, ForeignKey


db_url = "sqlite:///database.db"
#engine = create_engine('redshift+psycopg2://un:pwd@fedscope-emp-cube-sep2023.211125729590.us-east-1.redshift-serverless.amazonaws.com:5439/dev')
engine = create_engine(db_url, echo=True, future=True)
metadata_obj = MetaData()

d_veteran_status = Table(
    "d_veteran_status",
    metadata_obj,
    Column("vet_status_1sk", Integer, primary_key=True),
    Column("vet_status_code", String(25), nullable=False)
)

d_date = Table(
    "d_date",
    metadata_obj,
    Column("date_1sk", Integer, primary_key=True),
    Column("full_date", Date)
)

d_personnel = Table(
    "d_personnel",
    metadata_obj,
    Column("prsnl_2sk", Integer, primary_key=True),
    Column("prsnl_empl_id", String(25)),
    Column("prsnl_record_num", Integer),
    Column("cntct_detail_1sk", Integer, ForeignKey("d_contact_detail.cntct_detail_1sk")),
    Column("citizen_status_1sk", Integer, ForeignKey("d_citizen_status.citizen_status_1sk")),
    Column("gender_2sk", Integer, ForeignKey("d_gender.gender_2sk")),
    Column("empl_type_1sk", Integer, ForeignKey("d_employee_type.empl_type_1sk")),
    Column("empl_subtype_1sk", Integer, ForeignKey("d_employee_subtype.empl_subtype_1sk")),
    Column("supv_prsnl_2sk", Integer),
    Column("2nd_level_supv_prsnl_2sk", Integer),
    Column("con_officer_prsnl_2sk", Integer),
    Column("org_structure_2sk", Integer, ForeignKey("d_org_structure.org_structure_2sk")),
    Column("org_structure_temp_assign_2sk", Integer),
    Column("location_2sk", Integer, ForeignKey("d_location.location_2sk")),
    Column("prsnl_selfid_2sk", Integer, ForeignKey("d_personnel_selfid.prsnl_selfid_1sk")),
    Column("prsnl_disability_status1_1sk", Integer, ForeignKey("d_disability_status.disability_status_1sk")),
    Column("prsnl_disability_status2_1sk", Integer, ForeignKey("d_disability_status.disability_status_1sk")),
    Column("pay_step_1sk", Integer, ForeignKey("d_pay_step.pay_step_2sk")),
    Column("pay_grade_2sk", Integer, ForeignKey("d_pay_grade.pay_grade_2sk")),
    Column("pay_plan_2sk", Integer, ForeignKey("d_pay_plan.pay_plan_2sk")),
    Column("career_field_2sk", Integer, ForeignKey("d_career_field.career_field_2sk")),
    Column("speciality_1sk", Integer, ForeignKey("d_speciality.specialty_1sk")),
    Column("occ_series_1sk", Integer, ForeignKey("d_occ_series.occ_series_2sk")),
    Column("begin_date", Date)
)




d_position = Table(
    "d_position",
    metadata_obj,
    Column("pstn_2sk", Integer, primary_key=True),
    Column("pstn_number", String(25)),
    Column("org_structure", Integer, ForeignKey("d_org_structure.org_structure_2sk")),
    Column("location_2sk", Integer, ForeignKey("d_location.location_2sk")),
    Column("occ_series_2sk", Integer, ForeignKey("d_occ_series.occ_series_2sk")),
    Column("jobcode_2sk", Integer, ForeignKey("d_jobcode.jobcode_2sk")),
    Column("career_field_2sk", Integer, ForeignKey("d_career_field.career_field_2sk")),
    Column("specialty_1sk", Integer, ForeignKey("d_specialty.specialty_1sk")),
    Column("pay_plan_2sk", Integer, ForeignKey("d_pay_plan.pay_plan_2sk")),
    Column("pay_grade_2sk", Integer, ForeignKey("d_pay_grade.pay_grade_2sk")),
    Column("mgr_lvl_2sk", Integer),
    Column("begin_date", Date)
)


d_occ_series = Table(
    "d_occ_series",
    metadata_obj,
    Column("occ_series_2sk", Integer, primary_key=True, nullable=False),
    Column("occ_series_code", String(25)),
    Column("begin_date", Date)
)


d_jobcode = Table(
    "d_jobcode",
    metadata_obj,
    Column("jobcode_2sk", Integer, primary_key=True, nullable=False),
    Column("jobcode_code", String(25)),
    Column("begin_date", Date)
)


d_org_structure = Table(
    "d_org_structure",
    metadata_obj,
    Column("org_structure_2sk", Integer, primary_key=True, nullable=False),
    Column("org_structure_code", String(25)),
    Column("begin_date", Date)
)


d_career_field = Table(
    "d_career_field",
    metadata_obj,
    Column("career_field_2sk", Integer, primary_key=True, nullable=False),
    Column("career_field_code", String(25)),
    Column("begin_date", Date)
)


d_location = Table(
    "d_location",
    metadata_obj,
    Column("location_2sk", Integer, primary_key=True, nullable=False),
    Column("location_code", String(25)),
    Column("begin_date", Date)
)


d_pay_plan = Table(
    "d_pay_plan",
    metadata_obj,
    Column("pay_plan_2sk", Integer, primary_key=True, nullable=False),
    Column("pay_plan_code", String(25)),
    Column("begin_date", Date)
)


d_pay_grade = Table(
    "d_pay_grade",
    metadata_obj,
    Column("pay_grade_2sk", Integer, primary_key=True, nullable=False),
    Column("pay_grade_code", String(25)),
    Column("begin_date", Date)
)


d_specialty = Table(
    "d_specialty",
    metadata_obj,
    Column("specialty_1sk", Integer, primary_key=True, nullable=False),
    Column("specialty_code", String(25))
)


d_gender = Table(
    "d_gender",
    metadata_obj,
    Column("gender_2sk", Integer, primary_key=True, nullable=False),
    Column("gender_code", String(25)),
    Column("begin_date", Date)
)


d_contact_detail = Table(
    "d_contact_detail",
    metadata_obj,
    Column("cntct_detail_1sk", Integer, primary_key=True, nullable=False),
    Column("cntct_detail_code", String(50))
)


d_pay_step = Table(
    "d_pay_step",
    metadata_obj,
    Column("pay_step_2sk", Integer, primary_key=True, nullable=False),
    Column("pay_step_num", String(25)),
    Column("begin_date", Date)
)


d_employee_subtype = Table(
    "d_employee_subtype",
    metadata_obj,
    Column("empl_subtype_1sk", Integer, primary_key=True, nullable=False),
    Column("empl_subtype_code", String(25))
)


d_employee_type = Table(
    "d_employee_type",
    metadata_obj,
    Column("empl_type_1sk", Integer, primary_key=True, nullable=False),
    Column("empl_type_code", String(25))
)


d_personnel_selfid = Table(
    "d_personnel_selfid",
    metadata_obj,
    Column("prsnl_selfid_1sk", Integer, primary_key=True, nullable=False),
    Column("prsnl_selfid_code", String(25))
)


d_disability_status = Table(
    "d_disability_status",
    metadata_obj,
    Column("disability_status_1sk", Integer, primary_key=True, nullable=False)
)


f_prsnl_headcount = Table(
    "f_prsnl_headcount",
    metadata_obj,
    Column("date_1sk", Integer, ForeignKey("d_date.date_1sk"), primary_key=True, nullable=False),
    Column("prsnl_2sk", Integer, ForeignKey("d_personnel.prsnl_2sk"), primary_key=True, nullable=False),
    Column("pstn_2sk", Integer, ForeignKey("d_position.pstn_2sk"), primary_key=True, nullable=False),
    Column("vet_status_1sk", Integer, ForeignKey("d_veteran_status.vet_status_1sk"), nullable=False),
    Column("head_count_num", Integer, nullable=False),
    Column("months_to_retirement_eligibility", Integer),
    Column("current_age", Integer),
    Column("years_of_service", Integer),
    Column("work_schedule_hours", Float),
    Column("actual_hours", Float),
    Column("create_tmstmp", TIMESTAMP)
)

for item in metadata_obj.tables.items():
    print(item)
    print('')


Base = declarative_base()
Base.metadata.create_all(engine)


