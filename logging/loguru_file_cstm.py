import sys
from loguru import logger

# 1. デフォルトの出力先設定
# filterがない場合、すべてのログがここに出力されます
logger.add("logs/default.log", rotation="10MB", level="INFO")

def setup_specific_logger(file_path: str, task_name: str):
    """
    特定のタスク名が付いたログだけを、指定したファイルに出力する設定を追加する
    """
    logger.add(
        file_path,
        filter=lambda record: record["extra"].get("task") == task_name,
        rotation="10MB",
        level="DEBUG"
    )

# 2. 任意の関数用の出力先を登録
setup_specific_logger("logs/optimization.log", "opt_task")

# --- 関数の定義 ---

def normal_function():
    # 通常のログ（default.log のみに出力される）
    logger.info("これは通常の関数のログです")

def optimization_function():
    # logger.bind を使って、このログに "opt_task" というタグを付ける
    # これにより、optimization.log にも出力されるようになる
    specific_logger = logger.bind(task="opt_task")
    specific_logger.info("--- 最適化計算を開始します ---")
    specific_logger.debug("計算パラメータをチェック中...")
    specific_logger.info("計算が完了しました")

# --- 実行 ---

normal_function()
optimization_function()

# memo: py -3.11 loguru_file_cstm.py
