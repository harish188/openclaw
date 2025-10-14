from agents.interviewer import run_interview
from agents.analyzer import analyze_responses
from agents.summarizer import generate_summary
from report_generator import generate_pdf_report
from utils.emailer import send_email_report

if __name__ == "__main__":
    coach_name = input("Enter Success Coach Name: ")
    responses = run_interview(coach_name)
    analysis = analyze_responses(responses)
    summary = generate_summary(coach_name, responses, analysis)

    # 👇 FIXED: Pass both responses and summary to the report generator
    report_path = generate_pdf_report(coach_name, responses + [{"question": "Summary", "answer": summary}])

    send_email_report(coach_name, report_path)
    print("✅ 1:1 Voice Interview Completed!")
