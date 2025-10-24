import os
import joblib
from data_loader import load_email_dataset, load_test_dataset
from feature_engine import FeatureEngine
from model_trainer import ModelTrainer
import numpy as np


class SpamClassificationSystem:
    def __init__(self):
        self.feature_engine = FeatureEngine()
        self.model_trainer = ModelTrainer()

    def train_complete_system(self, ham_folder, spam_folder, save_model=True):
        """训练完整系统"""
        print("=== 垃圾邮件分类系统训练开始 ===")

        # 1. 加载数据
        print("\n步骤1: 加载训练数据...")
        structural_features, texts, labels = load_email_dataset(ham_folder, spam_folder)

        # 2. 特征工程
        print("\n步骤2: 特征工程...")
        X = self.feature_engine.prepare_features(structural_features, texts, is_training=True)
        y = np.array([1 if label == 'spam' else 0 for label in labels])

        # 3. 训练模型
        print("\n步骤3: 训练模型...")
        self.model_trainer.train(X, y)

        # 4. 保存模型
        if save_model:
            self.save_model('spam_classifier_model.pkl')
            print("模型已保存为 'spam_classifier_model.pkl'")

        print("=== 训练完成 ===")
        return self

    def predict_test_set(self, test_folder, output_file='classification_results.txt'):
        """预测测试集"""
        print("\n=== 开始预测测试集 ===")

        # 加载测试数据
        test_features, test_texts, test_filenames = load_test_dataset(test_folder)

        if not test_filenames:
            print("未找到测试文件")
            return []

        # 特征工程
        X_test = self.feature_engine.prepare_features(test_features, test_texts, is_training=False)

        # 预测
        predictions = self.model_trainer.predict(X_test)

        # 保存结果
        results = []
        for filename, pred in zip(test_filenames, predictions):
            results.append(f"{pred} {filename}")

        with open(output_file, "w", encoding="utf-8") as f:
            for line in results:
                f.write(line + "\n")

        print(f"预测完成! 结果已保存到 '{output_file}'")
        print(f"共生成 {len(results)} 条预测")

        # 显示预测分布
        spam_count = sum(1 for pred in predictions if pred == 'spam')
        ham_count = sum(1 for pred in predictions if pred == 'ham')
        print(f"预测分布: 垃圾邮件 {spam_count} 封, 正常邮件 {ham_count} 封")

        return results

    def save_model(self, filepath):
        """保存模型"""
        model_data = {
            'feature_engine': self.feature_engine,
            'model_trainer': self.model_trainer
        }
        joblib.dump(model_data, filepath)

    def load_model(self, filepath):
        """加载模型"""
        model_data = joblib.load(filepath)
        self.feature_engine = model_data['feature_engine']
        self.model_trainer = model_data['model_trainer']
        print("模型加载成功")


def main():
    """主函数"""
    # 路径设置 - 请根据实际情况修改
    TRAIN_HAM_FOLDER = "./trainham"
    TRAIN_SPAM_FOLDER = "./trainspam"
    TEST_FOLDER = "./test"
    MODEL_FILE = "spam_classifier_model.pkl"
    RESULT_FILE = "classification_results.txt"

    # 创建分类系统
    system = SpamClassificationSystem()

    # 检查是否已有训练好的模型
    if os.path.exists(MODEL_FILE):
        print("发现已保存的模型，正在加载...")
        system.load_model(MODEL_FILE)
    else:
        print("未找到已保存的模型，开始训练新模型...")
        system.train_complete_system(TRAIN_HAM_FOLDER, TRAIN_SPAM_FOLDER)

    # 预测测试集
    results = system.predict_test_set(TEST_FOLDER, RESULT_FILE)

    # 显示部分结果
    print("\n前10条预测结果:")
    for i in range(min(10, len(results))):
        print(f"  {results[i]}")


if __name__ == "__main__":
    main()