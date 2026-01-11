import pandas as pd
import glob

# -------- ENROLMENT --------
enrol_files = glob.glob("data/api_data_aadhar_enrolment/api_data_aadhar_enrolment/*.csv")
enrol_df = pd.concat([pd.read_csv(f) for f in enrol_files], ignore_index=True)
enrol_df.to_csv("data/enrolment_full.csv", index=False)

# -------- DEMOGRAPHIC --------
demo_files = glob.glob("data/api_data_aadhar_demographic/*.csv")
demo_df = pd.concat([pd.read_csv(f) for f in demo_files], ignore_index=True)
demo_df.to_csv("data/demographic_full.csv", index=False)

# -------- BIOMETRIC --------
bio_files = glob.glob("data/api_data_aadhar_biometric/api_data_aadhar_biometric/*.csv")
bio_df = pd.concat([pd.read_csv(f) for f in bio_files], ignore_index=True)
bio_df.to_csv("data/biometric_full.csv", index=False)

print("All datasets combined successfully")
