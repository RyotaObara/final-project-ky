# 標準ライブラリ
from datetime import datetime

# サードパーティライブラリ
from peewee import Model, SqliteDatabase

# データベース接続
database = SqliteDatabase('ky_boost.db')


class BaseModel(Model):
    """
    すべてのモデルの基底クラス
    
    Attributes:
        database: SQLiteデータベース接続
    """
    
    class Meta:
        database = database

