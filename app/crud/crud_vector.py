# app/crud/crud_vector.py
from typing import List, Optional
from app.core.vector_store import VectorStore
from app.core.config import settings
from qdrant_client import models

class VectorRepository:
    """
    專門負責與 Qdrant 向量資料庫進行互動的 Repository。
    """
    def __init__(self):
        vector_store = VectorStore()
        self.vector_client = vector_store.client

    async def search_vector_by_user_id(self, user_id: str) -> Optional[List[float]]:
        """
        根據 user_id 搜尋對應的使用者向量。
        """
        try:
            # 使用 scroll API 搜尋具有特定 user_id 的向量
            records, _ = self.vector_client.scroll(
                collection_name=settings.COLLECTION_NAME_USER_HISTORY,
                scroll_filter=models.Filter(
                    must=[
                        models.FieldCondition(
                            key="original_id",
                            match=models.MatchValue(value=user_id)
                        )
                    ]
                ),
                limit=1,
                with_vectors=True
            )

            # 如果找不到記錄，表示使用者沒有向量
            if not records:
                print(f"找不到 user_id '{user_id}' 的向量。")
                return None

            # 回傳第一個找到的向量資料
            user_vector = records[0].vector
            return user_vector

        except Exception as e:
            print(f"搜尋 user_id '{user_id}' 的向量時發生錯誤：{e}")
            raise

    async def search_similar_users(self, query_vector: List[float], limit: int = 5):
        """
        根據輸入的查詢向量 (query_vector) 在向量資料庫中搜尋相似的使用者。
        """
        try:
            # 改用 query_points 來進行向量檢索
            response = self.vector_client.query_points(
                collection_name=settings.COLLECTION_NAME_USER_HISTORY,
                query=query_vector,
                limit=limit,
                with_payload=True
            )
            # query_points 回傳的結果會包在 .points 裡面
            return response.points

        except Exception as e:
            print(f"搜尋相似用戶的向量時發生錯誤：{e}")
            raise

    async def cleanup(self):
        """
        清理資源，關閉向量資料庫連線。
        """
        await self.vector_client.close()
        