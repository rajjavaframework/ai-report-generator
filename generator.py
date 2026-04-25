def generate_report(topic, report_type):
    
    if report_type.lower() == "academic":
        return f"""
ABSTRACT
This report discusses {topic} in detail, highlighting key concepts and importance.

INTRODUCTION
{topic} is an important area of study with growing relevance in modern applications.

METHODOLOGY
The study is based on theoretical analysis and existing research in the domain of {topic}.

ANALYSIS
Various aspects of {topic} are analyzed including benefits, challenges, and real-world usage.

CONCLUSION
In conclusion, {topic} plays a vital role and has significant future potential.
"""

    elif report_type.lower() == "business":
        return f"""
EXECUTIVE SUMMARY
This report evaluates the impact of {topic} in business environments.

INTRODUCTION
Businesses are increasingly adopting {topic} to improve efficiency and growth.

KEY ANALYSIS
{topic} helps organizations optimize operations and make data-driven decisions.

CHALLENGES
Implementation of {topic} may involve cost and training challenges.

CONCLUSION
Overall, {topic} offers strong opportunities for business transformation.
"""

    else:
        return "Invalid report type. Please choose academic or business."