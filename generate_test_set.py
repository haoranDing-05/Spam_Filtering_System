import os
import random
from datetime import datetime, timedelta


class TestSetGenerator:
    def __init__(self, output_folder="test"):
        self.output_folder = output_folder
        os.makedirs(output_folder, exist_ok=True)

        # 垃圾邮件模板
        self.spam_templates = [
            self._spam_template_adult,
            self._spam_template_phishing,
            self._spam_template_loan,
            self._spam_template_winner,
            self._spam_template_discount
        ]

        # 正常邮件模板
        self.ham_templates = [
            self._ham_template_work,
            self._ham_template_personal,
            self._ham_template_newsletter,
            self._ham_template_social
        ]

    def _generate_email_headers(self, is_spam=True):
        """生成邮件头部"""
        domains = ["gmail.com", "yahoo.com", "hotmail.com", "company.com", "university.edu"]
        spam_domains = ["promo.com", "offer.net", "deal.org", "winning.com", "freeclub.net"]

        if is_spam:
            from_domain = random.choice(spam_domains)
            from_name = random.choice(
                ["Promotions", "Special Offers", "Account Services", "Prize Department", "Customer Support"])
        else:
            from_domain = random.choice(domains)
            from_name = random.choice(["John Smith", "Sarah Johnson", "Mike Brown", "Lisa Wang", "David Chen"])

        date = datetime.now() - timedelta(days=random.randint(1, 30))

        headers = f"""From: {from_name} <{from_name.lower().replace(' ', '.')}@{from_domain}>
To: user@example.com
Subject: {self._generate_subject(is_spam)}
Date: {date.strftime('%a, %d %b %Y %H:%M:%S +0000')}
MIME-Version: 1.0
Content-Type: text/plain; charset="utf-8"

"""
        return headers

    def _generate_subject(self, is_spam=True):
        """生成邮件主题"""
        if is_spam:
            subjects = [
                "URGENT: Your Account Needs Verification",
                "CONGRATULATIONS! You Won $50,000",
                "Limited Time Offer - 80% Discount",
                "Your Password Will Expire Soon",
                "Exclusive Membership Offer Inside",
                "Important Security Alert",
                "You Have Unclaimed Funds",
                "Special Promotion Just For You",
                "Account Suspension Notice",
                "Free Gift Card Waiting For You"
            ]
        else:
            subjects = [
                "Meeting Reminder for Tomorrow",
                "Project Update and Timeline",
                "Lunch Plans This Week?",
                "Family Gathering This Weekend",
                "Quarterly Report Attached",
                "Team Building Event",
                "Homework Assignment",
                "Dinner Reservation Confirmed",
                "Flight Itinerary",
                "Birthday Party Invitation"
            ]
        return random.choice(subjects)

    def _spam_template_adult(self):
        """成人内容垃圾邮件"""
        return f"""
Dear User,

We are excited to offer you FREE lifetime membership to our exclusive adult content network!

>>> INSTANT ACCESS TO 5 PREMIUM SITES
>>> Username: user@example.com  
>>> Password: {random.randint(100000, 999999)}

Features include:
• HD Videos and Live Cams
• Private Chat Rooms
• Daily New Content
• Mobile Friendly

Click here to activate: http://{random.randint(100, 255)}.{random.randint(100, 255)}.{random.randint(100, 255)}.{random.randint(100, 255)}/activate

This is a limited time offer. Don't miss out!

Best regards,
Adult Content Network

To unsubscribe: http://{random.randint(100, 255)}.{random.randint(100, 255)}.{random.randint(100, 255)}.{random.randint(100, 255)}/remove
"""

    def _spam_template_phishing(self):
        """钓鱼邮件"""
        banks = ["Chase", "Bank of America", "Wells Fargo", "Citibank", "HSBC"]
        return f"""
SECURITY ALERT: Unusual Login Detected

Dear {random.choice(banks)} Customer,

We detected a login to your account from a new device in {random.choice(['China', 'Russia', 'Brazil', 'Nigeria'])}.

If this was you, no action is needed.

If this wasn't you, please verify your identity immediately:

VERIFY NOW: http://{random.choice(['secure', 'login', 'verify'])}-{random.choice(banks).lower().replace(' ', '')}.com/secure

Failure to verify within 24 hours will result in account suspension.

Sincerely,
{random.choice(banks)} Security Team

Note: This is an automated message. Please do not reply.
"""

    def _spam_template_loan(self):
        """贷款垃圾邮件"""
        return f"""
APPROVED: You Qualify for ${random.randint(5000, 50000)} Loan!

Dear Borrower,

Congratulations! Based on your profile, you have been PRE-APPROVED for a personal loan.

Loan Amount: ${random.randint(5000, 50000)}
Interest Rate: {random.randint(3, 9)}.{(random.randint(0, 9))}%
Term: {random.randint(12, 84)} months

No credit check required!
No upfront fees!
Fast approval!

Click to claim your offer: http://quickloans{random.randint(100, 999)}.com/apply

This offer expires in 48 hours.

Best regards,
Quick Loans Department

To stop receiving offers: http://quickloans{random.randint(100, 999)}.com/unsubscribe
"""

    def _spam_template_winner(self):
        """中奖诈骗邮件"""
        prizes = ["$50,000 Cash", "New iPhone", "MacBook Pro", "Samsung TV", "Amazon Gift Card"]
        return f"""
*** OFFICIAL WINNING NOTIFICATION ***

CONGRATULATIONS!

You have been selected as the Grand Prize winner of our {random.randint(2020, 2024)} Annual Promotion!

Your Prize: {random.choice(prizes)}

To claim your prize, please respond within 24 hours with:
- Full Name
- Address
- Phone Number

Or call our claims department: 1-800-{random.randint(100, 999)}-{random.randint(1000, 9999)}

Reference Number: WN-{random.randint(100000, 999999)}
Claim Code: CC-{random.randint(1000, 9999)}

This is a limited time offer. Don't miss your chance!

Sincerely,
Prize Distribution Center
"""

    def _spam_template_discount(self):
        """折扣促销邮件"""
        products = ["iPhone", "MacBook", "Nike Shoes", "Samsung TV", "Designer Handbag"]
        return f"""
FLASH SALE: {random.randint(70, 90)}% OFF {random.choice(products).upper()}!

HURRY! This offer ends in {random.randint(2, 12)} hours!

We're offering an exclusive {random.randint(70, 90)}% discount on the latest {random.choice(products)} for our selected customers.

Original Price: ${random.randint(500, 2000)}
Your Price: ${random.randint(50, 200)}

Features:
• {random.choice(['Latest Model', 'Premium Quality', 'Limited Edition'])}
• Free Shipping
• 30-Day Money Back Guarantee

Shop Now: http://deals{random.randint(100, 999)}.store/bestoffer

Use code: SAVE{random.randint(50, 90)}

Limited quantities available!
"""

    def _ham_template_work(self):
        """工作相关正常邮件"""
        return f"""
Hi Team,

Just wanted to provide an update on the {random.choice(['Q3 Project', 'Marketing Campaign', 'Product Launch'])}.

We're currently at {random.randint(60, 95)}% completion and on track to meet our deadline of {random.choice(['Friday', 'next week', 'end of month'])}.

Key accomplishments:
- {random.choice(['Completed user testing', 'Finalized design mockups', 'Implemented core features'])}
- {random.choice(['Resolved performance issues', 'Updated documentation', 'Coordinated with stakeholders'])}

Next steps:
- Please review the attached document
- Provide feedback by {random.choice(['tomorrow', 'EOD', 'Monday'])}

Let me know if you have any questions.

Best regards,
{random.choice(['John', 'Sarah', 'Mike', 'Emily'])}
"""

    def _ham_template_personal(self):
        """个人邮件"""
        return f"""
Hey {random.choice(['Mom', 'Dad', 'Friend', 'Buddy'])}!

Hope you're doing well! Just wanted to check in and see how things are going.

{random.choice([
            "I was thinking we should plan a get-together soon.",
            "How was your trip to the mountains?",
            "Did you see the game last night? What an ending!",
            "I tried that new restaurant you recommended - it was amazing!"
        ])}

{random.choice([
            "Let me know when you're free for a call.",
            "We should catch up over coffee sometime.",
            "Looking forward to hearing from you!",
            "Say hi to the family for me!"
        ])}

Talk soon!

{random.choice(['Love', 'Best', 'Cheers', 'Take care'])},
{random.choice(['Alex', 'Jamie', 'Taylor', 'Jordan'])}
"""

    def _ham_template_newsletter(self):
        """新闻通讯正常邮件"""
        topics = ["Technology", "Science", "Business", "Health", "Education"]
        return f"""
{random.choice(topics)} Weekly Digest - Issue #{random.randint(100, 999)}

Hello Subscriber,

Here are this week's top stories in {random.choice(topics).lower()}:

1. {random.choice([
            "Breakthrough in renewable energy technology",
            "New study reveals benefits of Mediterranean diet",
            "Market trends and investment opportunities",
            "Educational reforms and their impact"
        ])}

2. {random.choice([
            "Expert analysis on current industry developments",
            "Tips for improving productivity and efficiency",
            "Health and wellness recommendations",
            "Career advancement strategies"
        ])}

Featured Article:
"{random.choice([
            "The Future of Artificial Intelligence in Healthcare",
            "Sustainable Business Practices for 2024",
            "Mental Health Awareness in the Workplace",
            "Innovations in Remote Learning"
        ])}"

Read the full article on our website: https://newsletter.example.com/issue-{random.randint(100, 999)}

To manage your subscription preferences, visit your account settings.

Best regards,
The {random.choice(topics)} Digest Team
"""

    def _ham_template_social(self):
        """社交活动邮件"""
        return f"""
You're Invited: {random.choice(['Birthday Party', 'Team Lunch', 'Company Picnic', 'Holiday Gathering'])}

Hi everyone!

You're invited to our {random.choice(['upcoming', 'annual', 'special'])} {random.choice(['birthday celebration', 'team building event', 'holiday party', 'get-together'])}!

Details:
Date: {random.choice(['Friday, November 15', 'Saturday, December 7', 'Thursday, October 25'])}
Time: {random.randint(5, 8)}:00 PM
Location: {random.choice(['Central Park', 'Office Conference Room', 'The Downtown Cafe', 'My House'])}

{random.choice([
            "Please RSVP by next Friday so we can finalize arrangements.",
            "Let me know if you can make it and if you have any dietary restrictions.",
            "Feel free to bring a friend or family member!",
            "We'll provide food and drinks - just bring your good mood!"
        ])}

Looking forward to seeing everyone!

Warm regards,
{random.choice(['The Social Committee', 'Event Organizers', 'Your Colleagues'])}
"""

    def generate_test_files(self, num_files=50, spam_ratio=0.5):
        """生成测试文件"""
        print(f"Generating {num_files} test files in '{self.output_folder}'...")

        spam_count = int(num_files * spam_ratio)
        ham_count = num_files - spam_count

        for i in range(num_files):
            is_spam = i < spam_count
            file_number = str(i + 1).zfill(5)
            file_hash = ''.join(random.choices('0123456789abcdef', k=16))
            filename = f"{file_number}.{file_hash}.txt"
            filepath = os.path.join(self.output_folder, filename)

            # 生成邮件内容
            headers = self._generate_email_headers(is_spam)

            if is_spam:
                template_func = random.choice(self.spam_templates)
            else:
                template_func = random.choice(self.ham_templates)

            body = template_func()

            # 写入文件
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write(headers + body)

            if (i + 1) % 10 == 0:
                print(f"Generated {i + 1}/{num_files} files...")

        print(f"Done! Generated {spam_count} spam and {ham_count} ham emails.")
        return spam_count, ham_count


def main():
    """主函数"""
    generator = TestSetGenerator("test")
    spam_count, ham_count = generator.generate_test_files(num_files=100, spam_ratio=0.1)

    print(f"\n测试集统计:")
    print(f"总邮件数: {spam_count + ham_count}")
    print(f"垃圾邮件: {spam_count}")
    print(f"正常邮件: {ham_count}")
    print(f"测试集已保存到 'test' 文件夹")


if __name__ == "__main__":
    main()