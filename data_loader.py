import os
from email_processor import EmailProcessor, read_file_safely


def load_email_dataset(ham_folder, spam_folder):
    """加载邮件数据集"""
    processor = EmailProcessor()
    all_features = []
    all_texts = []
    all_labels = []

    print("加载正常邮件...")
    if os.path.exists(ham_folder):
        for filename in os.listdir(ham_folder):
            file_path = os.path.join(ham_folder, filename)
            content = read_file_safely(file_path)
            if content:
                email_data = processor.parse_email(content)
                features = processor.extract_structural_features(email_data)

                all_features.append(features)
                all_texts.append(email_data['full_text'])
                all_labels.append('ham')

    print("加载垃圾邮件...")
    if os.path.exists(spam_folder):
        for filename in os.listdir(spam_folder):
            file_path = os.path.join(spam_folder, filename)
            content = read_file_safely(file_path)
            if content:
                email_data = processor.parse_email(content)
                features = processor.extract_structural_features(email_data)

                all_features.append(features)
                all_texts.append(email_data['full_text'])
                all_labels.append('spam')

    print(f"加载完成: {len(all_texts)} 封邮件")
    print(f"- 正常邮件: {all_labels.count('ham')} 封")
    print(f"- 垃圾邮件: {all_labels.count('spam')} 封")

    return all_features, all_texts, all_labels


def load_test_dataset(test_folder):
    """加载测试数据集"""
    processor = EmailProcessor()
    test_features = []
    test_texts = []
    test_filenames = []

    if os.path.exists(test_folder):
        for filename in os.listdir(test_folder):
            file_path = os.path.join(test_folder, filename)
            content = read_file_safely(file_path)
            if content:
                email_data = processor.parse_email(content)
                features = processor.extract_structural_features(email_data)

                test_features.append(features)
                test_texts.append(email_data['full_text'])
                test_filenames.append(filename)

    print(f"加载测试集: {len(test_filenames)} 封邮件")
    return test_features, test_texts, test_filenames