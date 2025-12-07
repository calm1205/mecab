import MeCab
import os


def main():
    """mecab-python3を使った簡単な形態素解析"""
    # MeCabの設定ファイルのパスを設定
    # macOS (Homebrew) の場合のパスを優先
    mecabrc_path = "/opt/homebrew/etc/mecabrc"
    if os.path.exists(mecabrc_path):
        tagger = MeCab.Tagger(f"-r {mecabrc_path}")
    else:
        # Linux (apt) の場合のパスを試す
        linux_mecabrc = "/etc/mecabrc"
        if os.path.exists(linux_mecabrc):
            tagger = MeCab.Tagger(f"-r {linux_mecabrc}")
        else:
            # フォールバック: 辞書のパスを直接指定
            dic_path = "/opt/homebrew/lib/mecab/dic/ipadic"
            if os.path.exists(dic_path):
                tagger = MeCab.Tagger(f"-d {dic_path}")
            else:
                # Linux環境の辞書パスを試す
                linux_dic_path = "/usr/lib/mecab/dic/mecab-ipadic-utf8"
                if os.path.exists(linux_dic_path):
                    tagger = MeCab.Tagger(f"-d {linux_dic_path}")
                else:
                    # デフォルトで試す
                    tagger = MeCab.Tagger()
    
    # 解析するテキスト
    text = "すもももももももものうち"
    
    print("=" * 60)
    print("形態素解析の結果")
    print("=" * 60)
    print(f"\n解析対象: {text}\n")
    
    # 方法1: parse()メソッドで文字列形式の結果を取得
    print("【方法1】parse()メソッドの結果:")
    print("-" * 60)
    result = tagger.parse(text)
    print(result)
    
    # 方法2: parseToNode()メソッドで詳細な情報を取得
    print("\n【方法2】parseToNode()メソッドの結果:")
    print("-" * 60)
    node = tagger.parseToNode(text)
    
    while node:
        # 空でないノードのみ表示
        if node.surface:
            # featureをカンマで分割して品詞情報を取得
            features = node.feature.split(',')
            print(f"表層形: {node.surface:10} | "
                  f"品詞: {features[0]:10} | "
                  f"読み: {features[7] if len(features) > 7 else 'N/A':10} | "
                  f"原形: {features[6] if len(features) > 6 else 'N/A'}")
        node = node.next


if __name__ == "__main__":
    main()

