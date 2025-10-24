import numpy as np
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import cross_val_score
from sklearn.metrics import accuracy_score, classification_report
import joblib


class ModelTrainer:
    def __init__(self):
        self.model = None

    def train(self, X, y, use_cross_validation=True):
        """训练模型"""
        print("训练模型中...")

        # 使用单一但强大的模型，避免兼容性问题
        self.model = RandomForestClassifier(
            n_estimators=200,
            max_depth=20,
            min_samples_split=5,
            min_samples_leaf=2,
            random_state=42,
            n_jobs=-1
        )

        self.model.fit(X, y)

        # 交叉验证
        if use_cross_validation:
            scores = cross_val_score(self.model, X, y, cv=3, scoring='accuracy')  # 减少cv次数加快速度
            print(f"交叉验证准确率: {scores.mean():.4f} (+/- {scores.std() * 2:.4f})")

        # 训练集准确率
        train_predictions = self.model.predict(X)
        train_accuracy = accuracy_score(y, train_predictions)
        print(f"训练集准确率: {train_accuracy:.4f}")

        return self.model

    def predict(self, X):
        """预测"""
        if self.model is None:
            raise ValueError("模型尚未训练，请先调用train方法")

        predictions = self.model.predict(X)
        return ['spam' if pred == 1 else 'ham' for pred in predictions]

    def predict_proba(self, X):
        """预测概率"""
        if self.model is None:
            raise ValueError("模型尚未训练，请先调用train方法")

        return self.model.predict_proba(X)

    def evaluate(self, X, y_true):
        """评估模型"""
        y_pred = self.model.predict(X)
        accuracy = accuracy_score(y_true, y_pred)
        print(f"测试准确率: {accuracy:.4f}")
        print("\n详细分类报告:")
        print(classification_report(y_true, y_pred, target_names=['ham', 'spam']))

        return accuracy