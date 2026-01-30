#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
シーダー実行スクリプト

使用方法:
    python seeds/run_seed.py          # マスタデータとテストデータを投入
    python seeds/run_seed.py --master # マスタデータのみ投入
    python seeds/run_seed.py --test   # テストデータのみ投入（マスタデータも含む）
"""

# 標準ライブラリ
import sys
import os
import argparse
from pathlib import Path

# サードパーティライブラリ
# （なし）

# プロジェクトルートをパスに追加
project_root = Path(__file__).parent.parent
sys.path.insert(0, str(project_root))

# ローカルモジュール
from models.base import database
from seeds.master_data import seed_all_master_data
from seeds.test_data import seed_all_test_data


def main():
    """
    メイン処理
    """
    parser = argparse.ArgumentParser(description='データベースシーダー実行スクリプト')
    parser.add_argument(
        '--master',
        action='store_true',
        help='マスタデータのみ投入'
    )
    parser.add_argument(
        '--test',
        action='store_true',
        help='テストデータを投入（マスタデータも含む）'
    )
    
    args = parser.parse_args()
    
    # データベース接続
    database.connect()
    
    try:
        if args.master:
            # マスタデータのみ投入
            seed_all_master_data()
        elif args.test:
            # テストデータを投入（マスタデータも含む）
            seed_all_test_data()
        else:
            # デフォルト: マスタデータとテストデータを投入
            seed_all_test_data()
        
        print('')
        print('シーダーの実行が完了しました。')
    
    except Exception as e:
        print(f'エラーが発生しました: {e}')
        import traceback
        traceback.print_exc()
        sys.exit(1)
    
    finally:
        database.close()


if __name__ == '__main__':
    main()

