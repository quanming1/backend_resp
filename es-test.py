import uuid
import random
from datetime import datetime, timedelta
from elasticsearch import Elasticsearch
from elasticsearch.helpers import bulk

# --- 配置 ---
# 请修改为您的 Elasticsearch 服务器地址
ES_HOST = "https://localhost:9999"
# 您可以自定义索引名称
INDEX_NAME = "session"
# 要生成的文档数量
NUM_DOCS = 999


class ElasticsearchManager:
    def __init__(self, host, index):
        try:
            self.es = Elasticsearch(hosts=[host], basic_auth=("elastic", "123456"), verify_certs=False)
            self.es.info()
        except Exception as e:
            print(f"无法连接到 Elasticsearch: {e}")
            raise

        self._INDEX = index

    def create_index_if_not_exists(self):
        """
        如果索引不存在，则根据指定的映射创建它。
        这段代码直接使用了您提供的结构。
        """
        if not self.es.indices.exists(index=self._INDEX):
            print(f"索引 '{self._INDEX}' 不存在，正在创建...")
            self.es.indices.create(
                index=self._INDEX,
                body={
                    "mappings": {
                        "properties": {
                            "session_id": {"type": "keyword"},
                            "title": {"type": "keyword"},
                            "created_at": {"type": "date"},
                            "updated_at": {"type": "date"},
                            "user_id": {"type": "integer"},
                            "message_list": {
                                "type": "nested",
                                "properties": {
                                    "message_id": {"type": "keyword"},
                                    "role": {"type": "keyword"},
                                    "content": {"type": "text"},
                                    "created_at": {"type": "date"},
                                    "state": {"type": "integer"},
                                },
                            },
                        }
                    }
                },
            )
            print(f"索引 '{self._INDEX}' 创建成功。")
        else:
            print(f"索引 '{self._INDEX}' 已存在。")

    def generate_fake_documents(self, count):
        """
        生成指定数量的模拟文档。
        """
        print(f"正在生成 {count} 条模拟数据...")
        documents = []

        # 一些模拟用的数据
        sample_titles = ["关于Python的讨论", "周末去哪儿玩", "美食推荐", "AI技术的未来", "项目计划会议"]
        sample_user_content = ["你好，我想了解一下", "这个怎么实现？", "有什么好的建议吗？", "明白了，谢谢！", "价格是多少？"]
        sample_assistant_content = ["您好，有什么可以帮您？", "您可以尝试这样做...", "我推荐您考虑以下几点。", "不客气！",
                                    "关于价格，具体取决于您的需求。"]

        for _ in range(count):
            session_start_time = datetime.now() - timedelta(days=random.randint(1, 30))

            # 创建 message_list (嵌套对象)
            messages = []
            num_messages = random.randint(2, 6)  # 每个会话包含2到6条消息
            current_message_time = session_start_time

            for i in range(num_messages):
                role = "user" if i % 2 == 0 else "assistant"
                content = random.choice(sample_user_content) if role == "user" else random.choice(
                    sample_assistant_content)
                current_message_time += timedelta(seconds=random.randint(5, 60))

                messages.append({
                    "message_id": str(uuid.uuid4()),
                    "role": role,
                    "content": content,
                    "created_at": current_message_time.isoformat(),
                    "state": random.choice([0, 1])  # 0: 正常, 1: 已读
                })

            # 创建主文档
            doc = {
                "session_id": str(uuid.uuid4()),
                "title": random.choice(sample_titles),
                "created_at": session_start_time.isoformat(),
                "updated_at": current_message_time.isoformat(),  # 更新时间为最后一条消息的时间
                "user_id": 1,
                "message_list": messages,
            }
            documents.append(doc)

        print("模拟数据生成完毕。")
        return documents

    def insert_documents_bulk(self, documents):
        """
        使用 bulk API 批量插入文档。
        """
        if not documents:
            print("没有要插入的文档。")
            return

        actions = [
            {
                "_index": self._INDEX,
                "_source": doc,
            }
            for doc in documents
        ]

        print(f"正在向 '{self._INDEX}' 批量插入 {len(documents)} 条文档...")
        try:
            success, failed = bulk(self.es, actions)
            print(f"成功插入: {success} 条")
            if failed:
                print(f"插入失败: {len(failed)} 条")
                # for item in failed:
                #     print(item) # 如果需要可以取消注释查看失败详情
        except Exception as e:
            print(f"批量插入时发生错误: {e}")


if __name__ == "__main__":
    try:
        # 1. 初始化管理器
        es_manager = ElasticsearchManager(host=ES_HOST, index=INDEX_NAME)

        # 2. 检查并创建索引
        es_manager.create_index_if_not_exists()

        # 3. 生成模拟数据
        fake_docs = es_manager.generate_fake_documents(NUM_DOCS)

        # 4. 批量插入数据
        es_manager.insert_documents_bulk(fake_docs)

    except Exception as e:
        print(f"程序执行出错: {e}")
