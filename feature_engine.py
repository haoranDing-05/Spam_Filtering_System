import pandas as pd
import numpy as np
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import StandardScaler
from scipy.sparse import hstack, csr_matrix


class FeatureEngine:
    def __init__(self):
        self.structural_scaler = None
        self.tfidf_vectorizer = None

    def prepare_features(self, structural_features, texts, is_training=True):
        """准备特征矩阵"""
        # 结构化特征
        feature_df = pd.DataFrame(structural_features)
        structural_array = feature_df.values

        # 文本特征 - 使用TF-IDF
        if is_training:
            self.tfidf_vectorizer = TfidfVectorizer(
                max_features=5000,  # 进一步减少特征数量
                stop_words='english',
                ngram_range=(1, 2),
                min_df=2,
                max_df=0.9
            )
            tfidf_features = self.tfidf_vectorizer.fit_transform(texts)
        else:
            tfidf_features = self.tfidf_vectorizer.transform(texts)

        # 标准化结构化特征
        if is_training:
            self.structural_scaler = StandardScaler()
            structural_scaled = self.structural_scaler.fit_transform(structural_array)
        else:
            structural_scaled = self.structural_scaler.transform(structural_array)

        # 合并特征 - RandomForest可以处理负值
        structural_sparse = csr_matrix(structural_scaled)
        combined_features = hstack([tfidf_features, structural_sparse])

        print(
            f"特征维度: TF-IDF {tfidf_features.shape[1]}, 结构化 {structural_scaled.shape[1]}, 总计 {combined_features.shape[1]}")

        return combined_features

    def get_feature_info(self):
        """获取特征信息"""
        info = {
            'tfidf_features': len(self.tfidf_vectorizer.get_feature_names_out()) if self.tfidf_vectorizer else 0,
            'structural_features': len(self.structural_scaler.scale_) if self.structural_scaler else 0
        }
        return info