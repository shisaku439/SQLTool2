import os
from dotenv import load_dotenv
from peewee import Model, IntegerField, CharField
from playhouse.db_url import connect

# .envの読み込み
load_dotenv(override=True)

# 実行したSQLをログで出力する設定
# logger = logging.getLogger("peewee")
# logger.addHandler(logging.StreamHandler())
# logger.setLevel(logging.DEBUG)

# データベースへの接続設定
db = connect(os.environ.get("DATABASE"))  # 環境変数に合わせて変更する場合


# ユーザーのモデル
class User(Model):
    """User Model"""

    id = IntegerField(primary_key=True)  #
    name = CharField()
    age = IntegerField()

    class Meta:
        database = db
        table_name = "user"


db.create_tables([User])
