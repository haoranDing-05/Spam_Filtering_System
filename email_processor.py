import re
import email
from email import policy
from email.parser import BytesParser
import chardet


class EmailProcessor:
    def __init__(self):
        self.spam_keywords = [
            'free', 'win', 'prize', 'cash', 'urgent', 'click', 'offer', 'limited',
            'guarantee', 'winner', 'selected', 'congratulations', 'discount', 'money',
            'price', 'profit', 'income', 'earn', 'million', 'billion', 'membership',
            'access', 'password', 'username', 'account', 'subscription', 'advertisement'
        ]

    def parse_email(self, content):
        """解析邮件内容，提取头部信息和正文"""
        try:
            msg = BytesParser(policy=policy.default).parsebytes(content.encode('utf-8', errors='ignore'))

            subject = msg.get('subject', '')
            from_header = msg.get('from', '')
            to_header = msg.get('to', '')
            date_header = msg.get('date', '')

            body = self._extract_body(msg)

            return {
                'subject': subject,
                'from': from_header,
                'to': to_header,
                'date': date_header,
                'body': body,
                'full_text': f"{subject} {body}"
            }
        except Exception as e:
            return {
                'subject': '',
                'from': '',
                'to': '',
                'date': '',
                'body': content,
                'full_text': content
            }

    def _extract_body(self, msg):
        """提取邮件正文"""
        if msg.is_multipart():
            for part in msg.walk():
                content_type = part.get_content_type()
                content_disposition = str(part.get("content-disposition"))

                if "attachment" in content_disposition:
                    continue

                if content_type == "text/plain":
                    return part.get_content()
                elif content_type == "text/html":
                    html_content = part.get_content()
                    return self._extract_text_from_html(html_content)
        else:
            content_type = msg.get_content_type()
            if content_type == "text/plain":
                return msg.get_content()
            elif content_type == "text/html":
                return self._extract_text_from_html(msg.get_content())

        return ""

    def _extract_text_from_html(self, html_content):
        """从HTML中提取纯文本"""
        text = re.sub(r'<script.*?</script>', '', html_content, flags=re.DOTALL)
        text = re.sub(r'<style.*?</style>', '', text, flags=re.DOTALL)
        text = re.sub(r'<[^>]+>', ' ', text)
        text = re.sub(r'\s+', ' ', text)
        return text.strip()

    def extract_structural_features(self, email_data):
        """提取结构化特征"""
        subject = email_data['subject']
        body = email_data['body']
        full_text = email_data['full_text'].lower()

        features = {
            # 主题特征
            'subject_length': len(subject),
            'subject_exclamation': subject.count('!'),
            'subject_uppercase_ratio': sum(1 for c in subject if c.isupper()) / max(1, len(subject)),

            # 正文特征
            'body_length': len(body),
            'body_line_count': body.count('\n') + 1,
            'avg_line_length': len(body) / max(1, body.count('\n') + 1),

            # 链接特征
            'num_links': len(re.findall(r'http[s]?://[^\s]+', full_text)),
            'num_suspicious_domains': len(re.findall(r'\.(tk|ml|ga|cf|xyz|top|club)', full_text)),

            # 符号特征
            'num_exclamation': full_text.count('!'),
            'num_dollar': full_text.count('$'),
            'num_percent': full_text.count('%'),

            # 垃圾邮件关键词特征
            'spam_keyword_count': sum(1 for word in self.spam_keywords if word in full_text),
            'spam_keyword_ratio': sum(1 for word in self.spam_keywords if word in full_text) / max(1,
                                                                                                   len(full_text.split())),

            # 大写字母特征
            'uppercase_ratio': sum(1 for c in full_text if c.isupper()) / max(1, len(full_text)),

            # 数字特征
            'has_phone': 1 if re.search(r'\(\d{3}\)\s?\d{3}-\d{4}|\d{3}-\d{3}-\d{4}', full_text) else 0,
            'num_digits': sum(c.isdigit() for c in full_text),

            # HTML特征
            'contains_html': 1 if re.search(r'<[^>]+>', full_text) else 0,
            'contains_javascript': 1 if 'javascript' in full_text else 0,
        }

        return features


def read_file_safely(file_path):
    """安全读取文件"""
    try:
        with open(file_path, 'rb') as f:
            raw_data = f.read()

        encoding = chardet.detect(raw_data)['encoding'] or 'utf-8'

        try:
            return raw_data.decode(encoding, errors='ignore')
        except:
            return raw_data.decode('utf-8', errors='ignore')
    except Exception as e:
        print(f"读取文件失败 {file_path}: {e}")
        return ""


