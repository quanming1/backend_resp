from elasticsearch import Elasticsearch

es = Elasticsearch(
    hosts=["https://localhost:9999"],
    basic_auth=("elastic", "123456"),
    verify_certs=False,
)

if es.ping():
    info = es.info()
    print(f"连接的集群名称: {info['cluster_name']}")
    print(f"Elasticsearch 版本: {info['version']['number']}")
else:
    print("❌ ES连接失败。")
