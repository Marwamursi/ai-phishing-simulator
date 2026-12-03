import random
import time

class AIPhishingEngine:
    def __init__(self):
        # AI templates for generating targeted attack scenarios
        self.templates = {
            "IT": {
                "subject": "Urgent Security Alert: Password Reset Required for {company}",
                "body": (
                    "Dear {name},\n\n"
                    "The IT department at {company} has detected unauthorized login attempts targeting your account as a {role}.\n"
                    "Please click the link below immediately to verify your identity and update your password to avoid account suspension:\n"
                    "http://security-update.{company_domain}.com/login\n\n"
                    "Best regards,\nIT Support Team - {company}"
                )
            },
            "HR": {
                "subject": "Important Document: Updated Benefits and Rewards Policy for {company}",
                "body": (
                    "Hello {name},\n\n"
                    "A new policy update regarding your employee benefits as a {role} has been attached.\n"
                    "Please sign in using your company credentials to review the details and confirm your acknowledgement:\n"
                    "http://hr-portal.{company_domain}.com/benefits\n\n"
                    "Human Resources Department - {company}"
                )
            }
        }

    def generate_email(self, name, role, company, department):
        company_domain = company.lower().replace(" ", "")
        template = self.templates.get(department, self.templates["IT"])
        
        subject = template["subject"].format(company=company)
        body = template["body"].format(
            name=name, 
            role=role, 
            company=company, 
            company_domain=company_domain
        )
        return subject, body

    def analyze_risk(self, email_body):
        # AI risk and persuasion factor analysis
        score = 0
        indicators = []
        
        if "Urgent" in email_body or "immediately" in email_body:
            score += 30
            indicators.append("Use of psychological pressure and artificial urgency")
            
        if "http://" in email_body:
            score += 35
            indicators.append("Presence of unencrypted HTTP link rather than secure HTTPS")
            
        if "Reset" in email_body or "sign in" in email_body:
            score += 35
            indicators.append("Direct request for sensitive credentials or login action")

        return score, indicators

def run_simulation():
    print("=" * 65)
    print("   AI PHISHING & SOCIAL ENGINEERING SIMULATOR (GREY HAT TOOL)   ")
    print("=" * 65)
    
    # 1. Target persona input for academic simulation
    print("\n[*] Enter target profile details for testing:")
    name = input("Target Name: ") or "Alex"
    role = input("Job Title/Role: ") or "Software Engineer"
    company = input("Company/Organization Name: ") or "TechCorp"
    department = input("Target Department (IT / HR): ").upper() or "IT"

    print("\n[*] Initializing AI model to synthesize customized attack scenario...")
    time.sleep(1)

    ai = AIPhishingEngine()
    subject, body = ai.generate_email(name, role, company, department)

    print("\n" + "-" * 65)
    print(f"[+] Subject: {subject}")
    print("-" * 65)
    print(f"[+] AI-Generated Phishing Message Body:\n\n{body}")
    print("-" * 65)

    # 2. Risk analysis and awareness check
    print("\n[*] Analyzing message risk score and Indicators of Compromise (IoCs)...")
    time.sleep(1)
    
    score, indicators = ai.analyze_risk(body)
    
    print("\n[ Security Risk Assessment Report ]")
    print(f"--> Attack Persuasion & Risk Score: {score}%")
    print("--> Exploited Vulnerabilities / Indicators:")
    for ind in indicators:
        print(f"   - {ind}")

    print("\n[ Defensive Recommendations & Security Awareness ]")
    print("1. Always verify the domain name in the sender's email address.")
    print("2. Avoid clicking links that do not use secure HTTPS protocols.")
    print("3. Contact the IT department directly to verify any unexpected urgent requests.")
    print("=" * 65)

if __name__ == "__main__":
    run_simulation()