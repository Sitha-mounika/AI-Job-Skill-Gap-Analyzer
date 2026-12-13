
def create_learning_roadmap(missing_skills):

    """
    Generate a personalized learning roadmap
    for the candidate's missing skills.
    """

    roadmap = []

    # Check whether missing skills exist

    if not missing_skills:

        return roadmap

    # Learning suggestions for each missing skill

    for skill in missing_skills:

        skill_name = skill.strip()

        if not skill_name:
            continue

        # Create learning plan

        learning_plan = {

            "skill": skill_name,

            "why": (
                f"{skill_name} is required for the job "
                "but was not identified in your resume."
            ),

            "topics": [

                f"Learn the fundamentals of {skill_name}",

                f"Understand important concepts in {skill_name}",

                f"Practise real-world problems using {skill_name}",

                f"Learn how {skill_name} is used in projects"

            ],

            "project": (
                f"Build a beginner-friendly project using "
                f"{skill_name} and add it to your portfolio."
            )

        }

        roadmap.append(learning_plan)

    return roadmap
