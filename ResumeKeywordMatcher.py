resume = input("Paste resume text: ").lower()
job_desc = input("Paste job description: ").lower()

resume_words = set(resume.split())
jd_words = set(job_desc.split())

match = resume_words & jd_words
print("Matched Keywords:", match)
print("Match Score:", round(len(match)/len(jd_words)*100, 2), "%")
