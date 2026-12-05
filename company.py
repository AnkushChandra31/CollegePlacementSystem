class Company:
    def __init__(self, company_name, job_role, min_cgpa, max_backlogs, branch, required_skills):
        self.company_name = company_name
        self.job_role = job_role
        self.min_cgpa = min_cgpa
        self.max_backlogs = max_backlogs
        self.branch = branch
        self.required_skills = required_skills

    def is_eligible(self, student):
        return not self.application_gaps(student)

    def application_gaps(self, student):
        """Return the company requirements this student does not currently meet."""
        gaps = []
        if student.cgpa < self.min_cgpa:
            gaps.append(f"CGPA below {self.min_cgpa:g}")

        if student.backlogs > self.max_backlogs:
            gaps.append(f"Backlogs exceed {self.max_backlogs}")

        if student.branch.strip().casefold() != self.branch.strip().casefold():
            gaps.append(f"Branch must be {self.branch}")

        student_skills = {skill.strip().casefold() for skill in student.skills}
        seen_requirements = set()
        for skill in self.required_skills:
            normalized_skill = skill.strip().casefold()
            if normalized_skill not in seen_requirements and normalized_skill not in student_skills:
                gaps.append(f"Missing skill: {skill.strip()}")
            seen_requirements.add(normalized_skill)

        return gaps

    def check_application(self, student):
        return self.is_eligible(student)
